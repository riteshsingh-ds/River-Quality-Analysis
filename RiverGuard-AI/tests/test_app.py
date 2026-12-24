import pandas as pd, core
from sqlalchemy import text
from streamlit.testing.v1 import AppTest
def test_pipeline_db_report():
    d,bad,x,info,al,q,s=core.run()
    assert len(d)==len(pd.read_csv(core.RAW)) and len(bad)>=1 and d.ec.max()<=core.EC_MAX and x.iso.any()
    e=core.build_db(d,x,info,al,'sqlite://')
    with e.connect() as c: assert c.execute(text('select count(*) from sampling_events')).scalar()==len(d)
    assert core.pdf('t',al.head()).startswith(b'%PDF')
def test_every_page():
    at=AppTest.from_file(str(core.ROOT/'app.py'),default_timeout=90).run()
    for p in at.sidebar.radio[0].options:
        at.sidebar.radio[0].set_value(p).run(); assert not at.exception,p
