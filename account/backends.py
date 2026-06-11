from django.contrib.auth.backends import ModelBackend

from .models import CustomUser


class RoleAuthenticationBackend(ModelBackend):
    """Authenticate with username + password + role (site login)."""

    def authenticate(self, request, username=None, password=None, role=None, **kwargs):
        if username is None or password is None:
            return None

        if role is not None:
            try:
                user = CustomUser.objects.get(username=username, role=role)
            except CustomUser.DoesNotExist:
                return None
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
            return None

        # Admin login: no role field — match staff/superuser by username.
        for user in CustomUser.objects.filter(username=username):
            if not (user.is_staff or user.is_superuser):
                continue
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
        return None

    def get_user(self, user_id):
        try:
            return CustomUser.objects.get(pk=user_id)
        except CustomUser.DoesNotExist:
            return None
