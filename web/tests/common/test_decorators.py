import pytest
from django.test import override_settings

from main.common import decorators
from main.models import User

CACHES = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}

locmem_cache = override_settings(CACHES=CACHES)

pytestmark = [pytest.mark.django_db]


def test_except_decorator(create_user):

    @decorators.except_shell((User.DoesNotExist,))
    def get_user(email):
        return User.objects.get(email=email)

    non_exist = get_user(email='non_exist_user@test.com')
    assert non_exist is None
