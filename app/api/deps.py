from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

from app.core.config import settings
from app.database.session import get_db
from app.schemas.token import TokenData
from app.repositories import user_repo
from app.models.user import User

security = HTTPBearer()

async def get_current_user(db=Depends(get_db), credentials: HTTPAuthorizationCredentials = Depends(security)) -> User:

    token = credentials.credentials
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        user_id: str = payload.get("id")
        if user_id is None:
            raise credentials_exception
        token_data = TokenData(id=user_id, role=payload.get("role", ""))
    except JWTError:
        raise credentials_exception
    user = await user_repo.get_user_by_id(db, user_id=token_data.id)

    if user is None:
        raise credentials_exception
    return user
