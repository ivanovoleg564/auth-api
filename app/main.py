from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.models import User
from app.auth import router as auth_router
from app.schemas import UserResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth API", version="1.0.0")

app.include_router(auth_router)


@app.get("/")
def root():
    return {"message": "API работает. Открой /docs для документации"}


@app.get("/profile", response_model=UserResponse)
def profile(
    username: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    return user