from sqlalchemy import create_engine, text

DATABASE_URL = "postgresql+psycopg2://mcquser:mcq14258@localhost:5432/mcqdb"

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS results (
            id SERIAL PRIMARY KEY,
            filename TEXT,
            score INTEGER,
            total INTEGER
        )
    """))

    conn.commit()

print("Database ready!")