import pytest

from main.models import User

TEST_PASSWORD = 'some_p@ssword'


@pytest.fixture()
def create_user():
    def _create_user(**kwargs) -> User:
        user = User.objects.create_user(
            email='harley.quinn@email.com',
            password=TEST_PASSWORD,
            first_name='Margot',
            last_name='Robbie',
            **kwargs,
        )
        user._raw_password = TEST_PASSWORD
        return user

    return _create_user
