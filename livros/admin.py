from django.contrib import admin
from .models import Livro

# Registra o modelo Livro no painel de administração do Django
admin.site.register(Livro)