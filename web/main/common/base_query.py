from typing import Any

from django.db.models import Model, QuerySet


class BaseQuery[ModelT: Model]:
    model: type[ModelT]

    def get_queryset(self) -> QuerySet[ModelT]:
        return self.model._default_manager.all()

    def get_by_id(self, pk: int) -> ModelT | None:
        return self.get_queryset().filter(pk=pk).first()

    def exists(self, **filters: Any) -> bool:
        return self.get_queryset().filter(**filters).exists()
