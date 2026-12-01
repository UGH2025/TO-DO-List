from django import forms
from django.contrib.auth.models import User
from .models import UserProfile, Task

# Registration Form (Matches Registration sketch)
class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

# Login Form (Matches Login sketch)
class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

# Profile Edit Form (Matches User Profile sketch)
class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['about', 'profile_picture']

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']

# Task Creation & Edit Form
class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'completed']