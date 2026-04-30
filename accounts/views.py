from django.shortcuts import redirect, render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from accounts.forms import SignUpForm
from django.contrib.auth.views import (
    LoginView, 
    LogoutView, 
    PasswordChangeView, 
    PasswordResetView,
    PasswordResetConfirmView,
    PasswordResetDoneView,
    PasswordResetCompleteView,

)
from django.views.generic import CreateView, TemplateView, UpdateView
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
        return reverse_lazy('dashboard')
    

class SignOutView(LoginRequiredMixin, LogoutView):
    next_page = 'home'


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/dashboard.html'


class EditProfiledView(LoginRequiredMixin, UpdateView):
    model = User
    fields = [
        'username', 
        'first_name',
        'last_name',
        'national_code',
        'email',
        'mobile',
        'birth_date',
        'address',   
    ]
    template_name = 'accounts/edit_profile.html'
    success_url = reverse_lazy('dashboard')

    def get_object(self):
        return self.request.user
    

class EditPasswordView(LoginRequiredMixin, PasswordChangeView):
    template_name = 'accounts/edit_password.html'
    success_url = reverse_lazy('dashboard')



class PasswordResetdByEmailView(PasswordResetView):
    template_name = 'accounts/password_reset_by_email.html'
    email_template_name = 'accounts/password_reset_email.html'
    success_url = reverse_lazy('password_reset_done_by_email')

class PasswordResetDoneByEmailView(PasswordResetDoneView):
    template_name = 'accounts/password_reset_done_by_email.html'


class PasswordResetConfirmByEmailView(PasswordResetConfirmView):

    template_name = 'accounts/password_reset_confirm_by_email.html'
    success_url = reverse_lazy('password_reset_complete_by_email')


class PasswordResetCompletByEmailView(PasswordResetCompleteView):
    template_name = 'accounts/password_reset_complet_by_email.html'

