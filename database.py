

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-71608f97bae7458ba661a8f64ad82be4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU1NTcwMDEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2NzcxLWFhMDEtN2M4MS05ODg3LTFjYmQ4OWNkZTJiZCJdfSwicnciOnsibnMiOlsiMDE5ZDY3NzEtYWEwMS03YzgxLTk4ODctMWNiZDg5Y2RlMmJkIl19fSwicmlkIjoiODEwYzE1ODYtNDZjOC00MmIxLWI3NGYtMzBlY2ZmNzg5YTk5In0.C6NdhItBFYfnlpUtpqBTkJ6Fo4WCXyG7jVjZBteUxA7r4r5KQOBgobTcHHmAt0jxHF5TAgZPGmH8-tdRTZv-CA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

