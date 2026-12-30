import pytest
from fastapi.testclient import TestClient

from fast_zero.app import app


@pytest.fixture  # DRY (Don't Repeat Yourself) applied
def client():
    return TestClient(app)  # Arrange (Organizar) - ambiente/contexto
