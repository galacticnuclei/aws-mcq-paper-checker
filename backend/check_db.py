from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///results.db")

with engine.connect() as conn:

    rows = conn.execute(
        text("SELECT * FROM results")
    )

    for row in rows:
        print(row)