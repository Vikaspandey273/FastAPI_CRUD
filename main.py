from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import User
from schemas import UserCreate, UserUpdate, UserPatch

# create table
User.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- CREATE ----------------
@app.post("/users/")
def create_user(user: UserCreate, db: Session = next(get_db())):
    new_user = User(name=user.name, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# ---------------- READ ALL ----------------
@app.get("/users/")
def get_users(db: Session = next(get_db())):
    return db.query(User).all()

# ---------------- READ ONE ----------------
@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = next(get_db())):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# ---------------- UPDATE (PUT) ----------------
@app.put("/users/{user_id}")
def update_user(user_id: int, user: UserUpdate, db: Session = next(get_db())):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    db_user.name = user.name
    db_user.email = user.email
    db.commit()
    db.refresh(db_user)
    return db_user

# ---------------- PARTIAL UPDATE (PATCH) ----------------
@app.patch("/users/{user_id}")
def patch_user(user_id: int, user: UserPatch, db: Session = next(get_db())):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.name is not None:
        db_user.name = user.name
    if user.email is not None:
        db_user.email = user.email

    db.commit()
    db.refresh(db_user)
    return db_user

# ---------------- DELETE ----------------
@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = next(get_db())):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"message": "User deleted"}