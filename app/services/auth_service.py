from fastapi import HTTPException, status

from app.schemas.user import UserLogin, UserCreate
from app.repositories import user_repo
from app.core.security import verify_password, create_access_token


async def register_user(db, user_data: UserCreate):
    existing_user = await user_repo.get_user_by_email(db, user_data.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return await user_repo.create_user(db, user_data)


async def login_user(db, user_data: UserLogin):
    print("[auth_service] login_user: incoming", user_data.email)

    user = await user_repo.get_user_by_email(db, user_data.email)
    print("[auth_service] user_repo.get_user_by_email returned:", bool(user))

    # repo returns normalized dict
    hashed = user.get("hashed_password") if isinstance(user, dict) else getattr(user, "hashed_password", None)
    if not user or not hashed or not verify_password(user_data.password, hashed):
        print("[auth_service] password verification failed")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    role = user.get("role") if isinstance(user, dict) else getattr(user, "role", None)
    user_id = user.get("id") if isinstance(user, dict) else getattr(user, "id", None)
    print("[auth_service] generating token for", user_id, "role", role)

    access_token = create_access_token(subject=user_id, role=role or "DEVELOPER")
    response = {"token": access_token}
    print("[auth_service] login_user returning token")
    return response


