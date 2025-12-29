from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password
from app.db.session import SessionLocal

INITIAL_ADMIN_EMAIL = "admin@gmail.com"

def create_initial_admin():

    db: Session = SessionLocal()
    try:
        user_exists = db.query(User).first()
        
        if not user_exists:
            print("🔧 No se encontraron usuarios. Creando administrador inicial...")
            
            admin = User(
                email=INITIAL_ADMIN_EMAIL,
                full_name="Administrador",
                hashed_password=hash_password("admin123"),
                role="admin"
            )
            
            db.add(admin)
            db.commit()
            db.refresh(admin)
        else:
            print("Ya existen usuarios en la base de datos. No se creó el admin inicial.")
            
    except Exception as e:
        print(f"Error al crear usuario administrador: {e}")
        db.rollback()
    finally:
        db.close()

def delete_initial_admin_if_exists(db: Session):

    try:
        initial_admin = db.query(User).filter(
            User.email == INITIAL_ADMIN_EMAIL,
            User.role == "admin"
        ).first()
        
        if initial_admin:
            other_admins = db.query(User).filter(
                User.role == "admin",
                User.email != INITIAL_ADMIN_EMAIL
            ).count()
            
            if other_admins > 0:
                db.delete(initial_admin)
                db.commit()
                print(f"Usuario administrador inicial ({INITIAL_ADMIN_EMAIL}) eliminado automáticamente.")
                return True
        
        return False
    except Exception as e:
        print(f"Error al intentar eliminar admin inicial: {e}")
        db.rollback()
        return False

if __name__ == "__main__":
    create_initial_admin()

