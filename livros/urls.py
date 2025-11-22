from django.urls import path
from . import views

urlpatterns = [
    # Rota para listar e mostrar o status dos livros
    path('', views.lista_livros, name='lista_livros'),
    
    # Rota para o formulário de adicionar novo livro
    path('adicionar/', views.adicionar_livro, name='adicionar_livro'),
    
    # Rota para alternar o status do livro (emprestar/devolver)
    path('alternar/<int:livro_id>/', views.alternar_status, name='alternar_status'),
]