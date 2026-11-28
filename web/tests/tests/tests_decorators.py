import pytest
from django.contrib.auth import get_user_model
from django.test import override_settings

from main.common import decorators

User = get_user_model()
TEST_PASSWORD = 'test_test_test'

CACHES = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}

locmem_cache = override_settings(CACHES=CACHES)

pytestmark = [pytest.mark.django_db]

def test_except_decorator():
    user = User.objects.create_user(email='test111@test.com', password=TEST_PASSWORD)

    @decorators.except_shell((User.DoesNotExist,))
    def get_user(email):
        return User.objects.get(email=email)

    test_user = get_user(email='test111@test.com')
    assert test_user == user
    assert test_user.email == user.email
    non_exist = get_user(email='non_exist_user@test.com')
    assert non_exist is None
