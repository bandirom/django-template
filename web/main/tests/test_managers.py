from django.contrib.auth import get_user_model
from django.test import TestCase

User = get_user_model()
TEST_PASSWORD = 'password1234'


class UserManagerTest(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(
            email='tom.cruize@test.com', password=TEST_PASSWORD, first_name='Tom', last_name='Cruise'
        )
        assert user.is_active
        assert str(user) == 'tom.cruize@test.com'
        assert user.full_name == 'Tom Cruise'

    def test_create_super_user(self):
        user = User.objects.create_superuser(email='super_tester@test.com', password=TEST_PASSWORD)
        assert user.is_active
        assert user.is_staff
        assert user.is_superuser
