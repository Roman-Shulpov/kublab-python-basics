from sqlalchemy import create_engine, text
engine = create_engine("sqlite:///:memory:")
with engine.connect() as conn:
    print(conn.execute(text("SELECT 2 + 3")).scalar())
