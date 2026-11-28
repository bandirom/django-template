import pytest
from django.core import mail
from django.test import override_settings

from main import tasks

locmem_email_backend = override_settings(
    EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
    CELERY_TASK_ALWAYS_EAGER=True,
)
pytestmark = [pytest.mark.django_db]


@pytest.mark.skip(reason='Template does not exist')
@locmem_email_backend
def test_send_information_email():
    data = {
        'subject': 'Test',
        'context': {
            'test123': '456',
        },
        'template_name': 'user_timezone.html',
        'to_email': 'test@test.com',
    }
    tasks.send_information_email.delay(**data)
    assert len(mail.outbox) == 1
