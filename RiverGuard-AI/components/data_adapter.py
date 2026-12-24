"""Loads actual RiverGuard-AI artifacts: CPCB MP CSVs, SQLite DB, reports, and ec_anomaly.joblib."""

import json
import sqlite3
from pathlib import Path
from typing import Dict, Optional, Tuple
import joblib
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
CLEANED_CSV = BASE_DIR / "data" / "processed" / "cleaned_dataset.csv"
RAW_CSV = BASE_DIR / "data" / "raw" / "swq_physical_parameter_manual_cpcb_mp_2021_2025.csv"
REPORTS_DIR = BASE_DIR / "data" / "reports"
MODEL_PATH = BASE_DIR / "models" / "ec_anomaly.joblib"
DB_PATH = BASE_DIR / "database.db"


def get_system_health() -> Dict[str, bool]:
    return {
        "Database (SQLite)": DB_PATH.exists(),
        "ML Artifact (joblib)": MODEL_PATH.exists(),
        "Cleaned Dataset": CLEANED_CSV.exists(),
        "Reports Bundle": REPORTS_DIR.exists(),
    }


def _detect_col(df: pd.DataFrame, candidates: Tuple[str, ...]) -> Optional[str]:
    lower_map = {c.lower(): c for c in df.columns}
    for cand in candidates:
        for col_low, col_orig in lower_map.items():
            if cand in col_low:
                return col_orig
    return None


@st.cache_data(show_spinner=False)
def load_dataset(use_raw: bool = False) -> pd.DataFrame:
    path = RAW_CSV if use_raw and RAW_CSV.exists() else CLEANED_CSV
    if path.exists():
        return pd.read_csv(path)
    if RAW_CSV.exists():
        return pd.read_csv(RAW_CSV)
    return pd.DataFrame()


def infer_schema(df: pd.DataFrame) -> Dict[str, Optional[str]]:
    if df.empty:
        return {}
    return {
        "station": _detect_col(df, ("station", "site", "location_name")),
        "district": _detect_col(df, ("district", "city")),
        "date": _detect_col(df, ("date", "timestamp", "time", "sample")),
        "lat": _detect_col(df, ("lat", "latitude")),
        "lon": _detect_col(df, ("lon", "lng", "longitude")),
        "conductivity": _detect_col(df, ("conductivity", "ec")),
        "turbidity": _detect_col(df, ("turbidity", "ntu")),
        "anomaly": _detect_col(df, ("anomaly", "is_anomaly", "flag", "outlier")),
        "score": _detect_col(df, ("anomaly_score", "score", "isolation_score")),
    }


def compute_kpis(df: pd.DataFrame, schema: Dict[str, Optional[str]]) -> Dict[str, str]:
    if df.empty:
        return {k: "N/A" for k in (
            "observations", "stations", "districts", "parameters",
            "conductivity", "turbidity", "anomalies", "coverage"
        )}
    s_col, d_col, dt_col = schema.get("station"), schema.get("district"), schema.get("date")
    c_col, t_col, a_col = schema.get("conductivity"), schema.get("turbidity"), schema.get("anomaly")

    stations = f"{df[s_col].nunique():,}" if s_col else "N/A"
    districts = f"{df[d_col].nunique():,}" if d_col else "N/A"
    parameters = f"{len(df.select_dtypes(include='number').columns):,}"
    cond_valid = f"{df[c_col].notna().sum():,}" if c_col else "N/A"
    turb_valid = f"{df[t_col].notna().sum():,}" if t_col else "N/A"

    if a_col:
        vals = df[a_col]
        if vals.dtype == bool:
            anom_count = int(vals.sum())
        else:
            anom_count = int((vals == -1).sum() + (vals == 1).sum()) if set(vals.dropna().unique()).issubset({-1, 0, 1}) else int(vals.notna().sum())
        anomalies = f"{anom_count:,}"
    else:
        anomalies = "0 (Unscreened)"

    coverage = "N/A"
    if dt_col:
        parsed = pd.to_datetime(df[dt_col], errors="coerce").dropna()
        if not parsed.empty:
            coverage = f"{parsed.min().strftime('%b %Y')} - {parsed.max().strftime('%b %Y')}"

    return {
        "observations": f"{len(df):,}",
        "stations": stations,
        "districts": districts,
        "parameters": parameters,
        "conductivity": cond_valid,
        "turbidity": turb_valid,
        "anomalies": anomalies,
        "coverage": coverage,
    }


@st.cache_data(show_spinner=False)
def load_reports() -> dict:
    out = {}
    for name in (
        "model_evaluation.json",
        "dataset_summary.json",
        "data_quality_report.csv",
        "invalid_values.csv",
        "duplicate_report.csv",
        "outlier_report.csv",
    ):
        p = REPORTS_DIR / name
        if p.exists():
            if p.suffix == ".json":
                out[name] = json.loads(p.read_text(encoding="utf-8"))
            else:
                out[name] = pd.read_csv(p)
    return out


@st.cache_resource(show_spinner=False)
def load_ec_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    return None


@st.cache_data(show_spinner=False)
def load_db_tables() -> list:
    if not DB_PATH.exists():
        return []
    conn = sqlite3.connect(str(DB_PATH))
    try:
        rows = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        return [r[0] for r in rows]
    finally:
        conn.close()
