from typing import TYPE_CHECKING, Any

from main.models import User

if TYPE_CHECKING:
    from django.db.models import QuerySet


class UserQuery(BaseQuery[User]):
    model = User

    def get_by_email(self, email: str) -> User | None:
        return self.get_queryset().filter(email=email).first()
