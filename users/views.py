from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, CreateView
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm
from .models import CustomUser

class RegisterView(CreateView):
    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('login')


class UserLoginView(LoginView):
    template_name = 'users/login.html'

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'users/profile.html'


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('login')
    