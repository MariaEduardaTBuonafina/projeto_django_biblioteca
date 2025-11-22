"""
Definições de URL para o projeto projeto_biblioteca.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Rota para o painel de administração
    path('admin/', admin.site.urls),
    # Inclui todas as rotas definidas no app livros em '/livros/'
    path('livros/', include('livros.urls')), 
]