from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings

from main.common import decorators

User = get_user_model()
TEST_PASSWORD = 'test_test_test'

CACHES = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}

locmem_cache = override_settings(CACHES=CACHES)


class DecoratorTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(email='test111@test.com', password=TEST_PASSWORD)

    @decorators.except_shell((User.DoesNotExist,))
    def get_user(self, email):
        return User.objects.get(email=email)

    def test_except_decorator(self):
        test_user = self.get_user(email='test111@test.com')
        assert test_user == self.user
        assert test_user.email == self.user.email
        non_exist = self.get_user(email='non_exist_user@test.com')
        assert non_exist is None
