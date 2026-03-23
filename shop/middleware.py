"""
Language middleware — stores the current language in thread-local storage
so that model display properties can pick the right translation.
"""
import threading

_thread_locals = threading.local()


def get_current_language() -> str:
    """Return the active language code for the current request thread."""
    return getattr(_thread_locals, 'lang', 'en')


class LanguageMiddleware:
    """Reads request.session['lang'] and stores it in thread-local storage."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        _thread_locals.lang = request.session.get('lang', 'en')
        response = self.get_response(request)
        return response
