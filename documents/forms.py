from django import forms
from django.contrib.auth.forms import UserCreationForm

from core.models import User

from .models import Document

CATEGORY_CHOICES = [
    ("aadhar card", "Aadhar Card"),
    ("pan card", "PAN Card"),
    ("birth certificate", "Birth Certificate"),
    ("10th passing certificate", "10th Passing Certificate"),
    ("10th marksheet", "10th Marksheet"),
    ("12th passing certificate", "12th Passing Certificate"),
    ("12th marksheet", "12th Marksheet"),
    ("others", "Others"),
]


class SignUpForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(
            attrs={"class": "form-input", "placeholder": "First Name"}
        ),
    )
    last_name = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(
            attrs={"class": "form-input", "placeholder": "Last Name"}
        ),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={"class": "form-input", "placeholder": "Email Address"}
        ),
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": "form-input", "placeholder": "Password"}
        )
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": "form-input", "placeholder": "Confirm Password"}
        )
    )

    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "password1", "password2")


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={"class": "form-input", "placeholder": "Email Address"}
        )
    )
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": "form-input", "placeholder": "Password"}
        )
    )


class DocumentUploadForm(forms.ModelForm):
    category = forms.ChoiceField(
        choices=CATEGORY_CHOICES,
        widget=forms.Select(attrs={"class": "form-select", "id": "category-select"}),
    )
    custom_category = forms.CharField(
        required=False,
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-input",
                "id": "custom-category-input",
                "placeholder": "Enter custom category",
                "style": "display: none;",
            }
        ),
    )
    file = forms.FileField(
        widget=forms.FileInput(attrs={"class": "form-input", "accept": "*/*"})
    )

    class Meta:
        model = Document
        fields = ("file", "category", "custom_category")

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get("category")
        custom_category = cleaned_data.get("custom_category")

        if category == "others" and not custom_category:
            raise forms.ValidationError(
                "Please enter a custom category when 'Others' is selected."
            )

        if category == "others":
            cleaned_data["category"] = custom_category

        return cleaned_data
