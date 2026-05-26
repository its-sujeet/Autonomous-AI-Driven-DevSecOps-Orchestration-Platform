from app.db.session import SessionLocal, engine
from app.models.user import User
from app.db.base import Base
from app.core.security import get_password_hash

def seed_user():
    # Ensure tables exist
    print("Initializing Database...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == "admin@sentinel.io").first()
        if not user:
            print("Seeding admin user...")
            new_user = User(
                email="admin@sentinel.io",
                hashed_password=get_password_hash("password123"),
                full_name="Sentinel Admin",
                is_superuser=True
            )
            db.add(new_user)
            db.commit()
            print("Admin user created successfully.")
        else:
            print("Admin user already exists.")
    finally:
        db.close()

if __name__ == "__main__":
    seed_user()
