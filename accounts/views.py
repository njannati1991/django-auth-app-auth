from django.shortcuts import redirect, render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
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
    success_url = 'home'



class SignInView(LoginView):
    template_name = 'accounts/signin.html'

    def get_success_url(self):
        return reverse_lazy('home')
    

class SignOutView(LoginRequiredMixin, LogoutView):
    next_page = 'home'




