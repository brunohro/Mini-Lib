
from django.urls import path
from .views import (
    CadastroUsuarioView,
    LoginUsuarioView,
    LogoutUsuarioView
)

urlpatterns = [
    path('cadastro/', CadastroUsuarioView.as_view(), name='cadastro'),
    path('login/', LoginUsuarioView.as_view(), name='login'),
    path('logout/', LogoutUsuarioView.as_view(), name='logout'),
]
