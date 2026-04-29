from django.shortcuts import render
from accounts.forms import SignUpForm
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import CreateView, TemplateView
from django.contrib.auth import get_user_model




User = get_user_model()


class HomeView(TemplateView):

    template_name = 'home.html'


class SignUpView(CreateView):
    model = User
    form_class = SignUpForm
    template_name = 'accounts/signup.html'
    success_url = '/'