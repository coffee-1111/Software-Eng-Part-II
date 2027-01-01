from django import forms
from django.conf import settings
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class StudentRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, label="University Email")
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Enable role selection during development only
        if settings.DEBUG and settings.ALLOW_TEST_ROLE_REGISTRATION:
            self.fields['role'] = forms.ChoiceField(
                choices=UserProfile.ROLE_CHOICES,
                required=True,
                initial='STUDENT',
                label='Account Role'
            )

            self.fields['email'].label = 'Email Address'

        # Apply Bootstrap styling
        for field in self.fields.values():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({
                    'class': 'form-select'
                })
            else:
                field.widget.attrs.update({
                    'class': 'form-control'
                })

    def clean_email(self):
        email = self.cleaned_data['email'].lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email