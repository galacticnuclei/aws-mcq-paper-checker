from sqlalchemy import create_engine, text

DATABASE_URL = "sqlite:///results.db"

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:

    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            score INTEGER,
            total INTEGER
        )
    """))

    conn.commit()

print("Database ready!")