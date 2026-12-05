
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy

from .forms import CadastroUsuarioForm


class CadastroUsuarioView(CreateView):
    form_class = CadastroUsuarioForm
    template_name = 'users/cadastro.html'
    success_url = reverse_lazy('login')


class LoginUsuarioView(LoginView):
    template_name = 'users/login.html'


class LogoutUsuarioView(LogoutView):
    next_page = reverse_lazy('login')
