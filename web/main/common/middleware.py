from typing import TYPE_CHECKING
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from django.conf import settings
from django.http import HttpRequest, HttpResponse
from django.utils import timezone

if TYPE_CHECKING:
    from collections.abc import Callable


class HealthCheckMiddleware:
    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        self.get_response = get_response
        self.health_url = settings.HEALTH_CHECK_URL

    def __call__(self, request: HttpRequest) -> HttpResponse:
        if request.path_info == self.health_url:
            return HttpResponse('pong')
        return self.get_response(request)


class TimezoneMiddleware:
    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        self.get_response = get_response
        self.cookie_name = getattr(settings, 'TIMEZONE_COOKIE_NAME', 'timezone')

    def __call__(self, request: HttpRequest) -> HttpResponse:
        tzname = request.COOKIES.get(self.cookie_name)
        try:
            if tzname:
                timezone.activate(ZoneInfo(tzname))
            else:
                timezone.deactivate()
        except ZoneInfoNotFoundError, ValueError:
            timezone.deactivate()
        return self.get_response(request)
