from io import StringIO

import pytest
from django.core.management import call_command

pytestmark = [pytest.mark.django_db]


def test_wait_for_db():
    out = StringIO()
    call_command('wait_for_db', stdout=out)
    assert 'Database available!' in out.getvalue()
