from sqlalchemy import create_engine, text
with create_engine("sqlite:///:memory:").connect() as conn:
    print(conn.execute(text("SELECT 1")).scalar())
