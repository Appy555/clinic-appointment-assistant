from database import Base, engine

from models import Doctor

def main():
    print("Creating tables...")

    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully.")

if __name__ == "__main__":
    main()