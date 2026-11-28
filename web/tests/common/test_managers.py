import pytest

from main.models import User

TEST_PASSWORD = 'password1234'

pytestmark = [pytest.mark.django_db]


def test_create_user():
    user = User.objects.create_user(
        email='tom.cruize@test.com', password=TEST_PASSWORD, first_name='Tom', last_name='Cruise'
    )
    assert user.is_active
    assert str(user) == 'tom.cruize@test.com'
    assert user.full_name == 'Tom Cruise'
    assert user.check_password(TEST_PASSWORD)


def test_create_super_user():
    user = User.objects.create_superuser(email='super_tester@test.com', password=TEST_PASSWORD)
    assert user.is_active
    assert user.is_staff
    assert user.is_superuser
