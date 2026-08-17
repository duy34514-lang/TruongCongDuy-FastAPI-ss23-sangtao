from app.core.security import hash_password
from app.database.database import SessionLocal
from app.models.models import User

db = SessionLocal()

try:
    existing = db.query(User).filter(User.email == "admin@gmail.com").first()

    if existing:
        print("Admin đã tồn tại.")
    else:
        admin = User(
            email="admin@gmail.com",
            password_hash=hash_password("Admin123456"),
            full_name="System Administrator",
            role="admin",
            status="active",
        )

        db.add(admin)
        db.commit()

        print("Tạo Admin thành công.")
        print("Email: admin@gmail.com")
        print("Password: Admin123456")
finally:
    db.close()
