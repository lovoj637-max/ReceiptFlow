from collections.abc import Generator
import os

from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import Session, declarative_base, sessionmaker

DEFAULT_DATABASE_URL = "sqlite:///./tracker.db"


def _normalize_database_url(database_url: str) -> str:
    normalized_url = database_url.strip()
    if not normalized_url:
        raise RuntimeError("DATABASE_URL must not be empty")

    if normalized_url.startswith("postgres://"):
        return normalized_url.replace(
            "postgres://",
            "postgresql://",
            1,
        )
    return normalized_url


SQLALCHEMY_DATABASE_URL = _normalize_database_url(
    os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
)

if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        pool_pre_ping=True,
        connect_args={"check_same_thread": False},
    )
else:
    engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def ensure_database_schema() -> None:
    inspector = inspect(engine)
    existing_tables = set(inspector.get_table_names())
    if not existing_tables:
        return

    with engine.begin() as connection:
        connection_inspector = inspect(connection)
        if "users" in existing_tables:
            existing_user_columns = {
                column["name"]
                for column in connection_inspector.get_columns("users")
            }
            user_migrations = {
                "stripe_customer_id": "VARCHAR(255)",
                "is_pro": "BOOLEAN DEFAULT FALSE",
                "email_verified": "BOOLEAN NOT NULL DEFAULT TRUE",
                "email_verification_token_hash": "VARCHAR(64)",
                "email_verification_token_expires_at": "TIMESTAMP",
            }
            for column, definition in user_migrations.items():
                if column not in existing_user_columns:
                    connection.execute(
                        text(f"ALTER TABLE users ADD COLUMN {column} {definition}")
                    )

        if "documents" in existing_tables:
            existing_document_columns = {
                column["name"]
                for column in connection_inspector.get_columns("documents")
            }
            document_migrations = {
                "file_sha256": "VARCHAR(64)",
                "merchant": "VARCHAR(255)",
                "expense_category": (
                    "VARCHAR(64) NOT NULL DEFAULT 'Uncategorized'"
                ),
                "business_purpose": "TEXT",
            }
            for column, definition in document_migrations.items():
                if column not in existing_document_columns:
                    connection.execute(
                        text(
                            f"ALTER TABLE documents ADD COLUMN "
                            f"{column} {definition}"
                        )
                    )
            connection.execute(
                text(
                    "CREATE UNIQUE INDEX IF NOT EXISTS "
                    "uq_documents_user_file_sha256 "
                    "ON documents (user_id, file_sha256)"
                )
            )


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()