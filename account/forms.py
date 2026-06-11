from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.forms import UserCreationForm

from .models import CustomUser


class SignUpForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'role', 'password1', 'password2']

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        role = cleaned_data.get('role')
        if username and role and CustomUser.objects.filter(
            username=username, role=role
        ).exists():
            self.add_error(
                'username',
                f'This username is already registered as a {role}.',
            )
        return cleaned_data


class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=CustomUser.Role.choices)

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user_cache = None
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        if self.request is None:
            return cleaned_data

        self.user_cache = authenticate(
            self.request,
            username=cleaned_data.get('username'),
            password=cleaned_data.get('password'),
            role=cleaned_data.get('role'),
        )
        if self.user_cache is None:
            raise forms.ValidationError(
                'Invalid username, password, or role.',
                code='invalid_login',
            )
        return cleaned_data
