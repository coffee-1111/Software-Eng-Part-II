from functools import wraps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from accounts.models import UserProfile


def coordinator_required(view_func):

    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        try:
            role = request.user.profile.role
        except UserProfile.DoesNotExist:
            raise PermissionDenied

        if role != 'COORDINATOR':
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper