"""
A context processor is a small function that adds extra variables to *every*
template, so we do not have to pass the same thing from every single view.
"""

from .models import Contact


def sidebar_badges(request):
    """Makes {{ unread_message_count }} available on every page for staff users."""
    user = getattr(request, 'user', None)
    if user is not None and user.is_authenticated and user.is_staff:
        return {'unread_message_count': Contact.objects.filter(is_read=False).count()}
    return {}
