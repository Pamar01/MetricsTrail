from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate

from app.core.security import (
    verify_password,
    create_access_token,
)
class AuthService:

    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)

    def register(self, user_data: UserCreate) -> User:

        existing = self.user_repo.get_by_email(user_data.email)

        if existing:
            raise ValueError("Email already exists")

        user = User(
            email=user_data.email,
            hashed_password=hash_password(user_data.password),
            full_name=user_data.full_name,
        )

        return self.user_repo.create(user)
    def login(self, email: str, password: str):
        user = self.user_repo.get_by_email(email)

        if not user:
            raise ValueError("Invalid email or password")

        if not verify_password(
            password,
            user.hashed_password,
        ):
            raise ValueError("Invalid email or password")
        token = create_access_token(
            {"sub": user.email}
        )

        return {
            "access_token": token,
            "token_type": "bearer",
        }
    