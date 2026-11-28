from main.common.base_query import BaseQuery
from main.models import User


class UserQuery(BaseQuery[User]):
    model = User

    def get_by_email(self, email: str) -> User | None:
        return self.get_queryset().filter(email=email).first()
