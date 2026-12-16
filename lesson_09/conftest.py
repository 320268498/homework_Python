import os

import pytest

from subject_table import SubjectTable

# Строка подключения: postgresql://логин:пароль@хост:порт/имя_БД
DB_URL = os.getenv(
    "DB_URL", "postgresql://postgres:postgres@localhost:5432/postgres"
)


@pytest.fixture
def db():
    return SubjectTable(DB_URL)


@pytest.fixture
def subject_id(db):
    """Свободный id для теста; после теста запись удаляется."""
    new_id = db.next_id()
    yield new_id
    db.delete(new_id)
