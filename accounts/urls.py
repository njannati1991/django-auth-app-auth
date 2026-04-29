from django.urls import path
from .views import (
    HomeView,
    SignOutView, 
    SignUpView, 
    SignInView, 
    DashboardView,
    EditProfiledView,
    EditPasswordView,
)


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('signin/', SignInView.as_view(), name='signin'),
    path('signout/', SignOutView.as_view(), name='signout'),

    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('dashboard/edit/profile', EditProfiledView.as_view(), name='edit-profile'),
    path('dashboard/edit/password', EditPasswordView.as_view(), name='edit-password'),

]