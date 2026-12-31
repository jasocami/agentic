import pytest

from collections.abc import Iterator

from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session

# [imports]
from config.main import app
from config.settings import settings
from core.database import Base, get_db

# [constants]


@pytest.fixture(scope="session")
def engine() -> Iterator[Engine]:
    # Refuse to run against the development database. drop_all below would erase it.
    if not settings.test_database_url or settings.test_database_url == settings.database_url:
        pytest.exit("Set TEST_DATABASE_URL to a database other than DATABASE_URL.", returncode=1)

    test_engine = create_engine(settings.test_database_url)
    Base.metadata.create_all(test_engine)
    yield test_engine
    Base.metadata.drop_all(test_engine)
    test_engine.dispose()


@pytest.fixture
def db(engine: Engine) -> Iterator[Session]:
    # Each test runs inside an outer transaction that is rolled back at the end.
    # create_savepoint lets the app's db.commit() calls work inside that transaction.
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection, join_transaction_mode="create_savepoint", expire_on_commit=False)
    yield session
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def client(db: Session) -> Iterator[TestClient]:
    # Route the app's get_db dependency to the test session.
    def override_get_db() -> Iterator[Session]:
        yield db

    app.dependency_overrides[get_db] = override_get_db
    # No "with" block: that would run the lifespan and could write to the development database.
    yield TestClient(app)
    app.dependency_overrides.clear()


# [fixtures]
