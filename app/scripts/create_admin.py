from app.db.init_db import create_initial_admin

if __name__ == "__main__":
    print("=" * 60)
    print("CREACIÓN DE USUARIO ADMINISTRADOR INICIAL")
    print("=" * 60)
    create_initial_admin()
    print("=" * 60)
