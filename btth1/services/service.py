from models.model import UserModel
from schemas.schema import RegisterCreate
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
import jwt
from jwt.exceptions import InvalidTokenError
from auth import SECRET_KEY, ALGORITHM, hash_password, verify_password, create_acccess_token, decode_acccess_token

def register_user(user: RegisterCreate, db: Session):
    try:
        exist = db.query(UserModel).filter(UserModel.username == user.username).first()
        if exist:
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "Username đã tồn tại")

        new_user = UserModel(
            username = user.username,
            password_hash = hash_password(user.password)
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))


def login_user(username: str, password: str, db: Session):
    try:
        user = db.query(UserModel).filter(UserModel.username == username).first()
        if not user:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid username or password")
        if not verify_password(password, user.password_hash):
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid username or password")
        
        token = create_acccess_token(username)
        return token
    except HTTPException:
            db.rollback()
            raise
    except ValueError as e:
        db.rollback()
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, str(e))
    except Exception as error:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))


def get_user(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not username:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Token không hợp lệ")
        return username
    except InvalidTokenError:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Token hết hạn hoặc không hợp lệ")
