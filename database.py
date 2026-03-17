

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-de06f141df734b439f7435e55c18b125-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM3MzQzMTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNmYWNkLWFmMDEtN2RkNC1iYTA1LWExODkyNjhlYWIwNiJdfSwicnciOnsibnMiOlsiMDE5Y2ZhY2QtYWYwMS03ZGQ0LWJhMDUtYTE4OTI2OGVhYjA2Il19fSwicmlkIjoiMGQzOGYyNTAtMjcxZS00YzVkLWFlMDgtNDMwZDc5YWNiMjZjIn0.TBc6S4sxpmE1WZPhCdtT_HkmFLgvC819NO-ZJbMtJk3AwOcll0zv6QNStKqfSWEfQ4OzGZQfQQ3axtCDEMfOAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

