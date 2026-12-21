"""Формы веб-приложения «КиноКомпас»."""

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

User = get_user_model()


class RegisterForm(forms.Form):
    email = forms.EmailField(label="Электронная почта", widget=forms.EmailInput(attrs={"autofocus": True}))
    password1 = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput,
        help_text="Не менее 8 символов. Не только цифры, не слишком простой "
                  "(например, qwerty или 12345678) и не похожий на адрес почты.",
    )
    password2 = forms.CharField(label="Подтверждение пароля", widget=forms.PasswordInput)

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(username=email).exists() or User.objects.filter(email=email).exists():
            raise forms.ValidationError("Пользователь с таким адресом уже зарегистрирован.")
        return email

    def clean(self):
        data = super().clean()
        p1, p2 = data.get("password1"), data.get("password2")
        if p1 and p2 and p1 != p2:
            self.add_error("password2", "Пароли не совпадают.")
        if p1:
            try:
                validate_password(p1, User(username=data.get("email", "")))
            except ValidationError as exc:
                self.add_error("password1", exc)
        return data


class LoginForm(forms.Form):
    email = forms.EmailField(label="Электронная почта", widget=forms.EmailInput(attrs={"autofocus": True}))
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)

    def clean_email(self):
        return self.cleaned_data["email"].strip().lower()


class PasswordResetForm(forms.Form):
    email = forms.EmailField(label="Электронная почта", widget=forms.EmailInput(attrs={"autofocus": True}))


class ProfileForm(forms.Form):
    email = forms.EmailField(label="Электронная почта")
    new_password = forms.CharField(
        label="Новый пароль",
        widget=forms.PasswordInput,
        required=False,
        help_text="Оставьте пустым, если менять пароль не нужно. Требования: не менее 8 символов, "
                  "не только цифры, не простой пароль и не похожий на адрес почты.",
    )
    new_password2 = forms.CharField(label="Повтор нового пароля", widget=forms.PasswordInput, required=False)

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        qs = User.objects.filter(username=email).exclude(pk=self.user.pk)
        if qs.exists():
            raise forms.ValidationError("Этот адрес уже занят другим пользователем.")
        return email

    def clean(self):
        data = super().clean()
        p1, p2 = data.get("new_password"), data.get("new_password2")
        if p1 or p2:
            if p1 != p2:
                self.add_error("new_password2", "Пароли не совпадают.")
            elif p1:
                try:
                    validate_password(p1, self.user)
                except ValidationError as exc:
                    self.add_error("new_password", exc)
        return data

    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields["email"].initial = user.email or user.username


class ReviewForm(forms.Form):
    score = forms.IntegerField(label="Оценка", min_value=1, max_value=10)
    text = forms.CharField(label="Отзыв", widget=forms.Textarea(attrs={"rows": 3}), required=False)
    spoiler_free = forms.BooleanField(label="Без спойлеров", required=False)
