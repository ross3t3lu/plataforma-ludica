import pytest

from app.db import normalizar_url_database


@pytest.mark.parametrize(
    ("url", "esperada"),
    [
        ("postgres://usuario:clave@servidor/bd", "postgresql+psycopg://usuario:clave@servidor/bd"),
        (
            "postgresql://usuario:clave@servidor/bd",
            "postgresql+psycopg://usuario:clave@servidor/bd",
        ),
        ("sqlite:///./plataforma.db", "sqlite:///./plataforma.db"),
    ],
)
def test_normaliza_url_de_base_de_datos(url: str, esperada: str) -> None:
    assert normalizar_url_database(url) == esperada
