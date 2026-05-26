from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from models.database import get_db, User, init_db

router = APIRouter()
pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2  = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

SECRET  = os.getenv("SECRET_KEY", "customify-dev-secret")
ALGO    = "HS256"
EXP_H   = 24 * 7   # 7 days

init_db()

# ── Schemas ────────────────────────────────────────────────────────────────────
class RegisterIn(BaseModel):
    name: str
    email: str
    password: str

class UserOut(BaseModel):
    id: int
    name: str
    email: str
    is_premium: bool
    created_at: datetime

    # Fix: support both Pydantic v1 (from_orm) and v2 (model_validate)
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserOut

# ── Helpers ────────────────────────────────────────────────────────────────────
def hash_pw(pw: str) -> str:
    return pwd_ctx.hash(pw)

def verify_pw(plain: str, hashed: str) -> bool:
    return pwd_ctx.verify(plain, hashed)

def make_token(email: str) -> str:
    return jwt.encode(
        {"sub": email, "exp": datetime.utcnow() + timedelta(hours=EXP_H)},
        SECRET, algorithm=ALGO
    )

def _user_out(user: User) -> UserOut:
    """Compatible with both Pydantic v1 and v2."""
    try:
        return UserOut.model_validate(user)   # Pydantic v2
    except AttributeError:
        return UserOut.from_orm(user)         # Pydantic v1

def get_current_user(token: str = Depends(oauth2), db: Session = Depends(get_db)) -> User:
    try:
        payload = jwt.decode(token, SECRET, algorithms=[ALGO])
        email: str = payload.get("sub")
        if not email:
            raise JWTError("No subject")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

# ── Endpoints ──────────────────────────────────────────────────────────────────
@router.post("/register", response_model=Token)
def register(data: RegisterIn, db: Session = Depends(get_db)):
    if len(data.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters")
    if db.query(User).filter(User.email == data.email.lower()).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(name=data.name.strip(),
                email=data.email.lower().strip(),
                hashed_password=hash_pw(data.password))
    db.add(user); db.commit(); db.refresh(user)
    return Token(access_token=make_token(user.email),
                 token_type="bearer", user=_user_out(user))

@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form.username.lower()).first()
    if not user or not verify_pw(form.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid email or password")
    return Token(access_token=make_token(user.email),
                 token_type="bearer", user=_user_out(user))

@router.get("/me", response_model=UserOut)
def me(current: User = Depends(get_current_user)):
    return current
