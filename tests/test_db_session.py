from types import SimpleNamespace
from app.db import session as db_session

def test_get_db_closes_session(monkeypatch):
    # Objeto fake para testear cierre de sesión
    fake = SimpleNamespace(closed=False)

    def fake_close():
        fake.closed = True

    fake.close = fake_close

    # Monkeypatch de SessionLocal para que devuelva nuestro objeto falso
    monkeypatch.setattr(db_session, "SessionLocal", lambda: fake)

    gen = db_session.get_db()
    db = next(gen)
    assert db is fake

    # Al cerrar el generador, se debe llamar a fake.close()
    gen.close()
    assert fake.closed is True
