from model import User, Base
from database import SessionLocal, engine

Base.metadata.create_all(bind=engine)
db = SessionLocal()
try:
    user = User(email='test@example.com', hashed_password='x')
    db.add(user)
    db.commit()
    print('inserted', user.id)
finally:
    db.close()
