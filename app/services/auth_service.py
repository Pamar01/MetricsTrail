from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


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