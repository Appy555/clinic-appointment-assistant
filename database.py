import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import URL, create_engine, text

load_dotenv(Path(__file__).with_name(".env"))

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=int(os.environ["DB_PORT"]),
    database=os.environ["DB_NAME"],
    
)

engine = create_engine(database_url, pool_pre_ping=True)

sessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
)

def get_db():
    with sessionLocal() as db:
        yield db

# Sirf file directly run karne par connection test karo.
class Base(DeclarativeBase):
    pass
if __name__ == "__main__":
    # Database connection kholo; block ke baad release ho jayega.
    with engine.connect() as connection:
        # Connected database ka naam fetch karo.
        result = connection.execute(text("SELECT current_database()"))

        # Result ki single value print karo.
        print("Connected to:", result.scalar_one())
