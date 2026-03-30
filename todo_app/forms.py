from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from todo_app.models import Task


class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username","email","password1","password2"]

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title","description","category","status","priority","due_date"]