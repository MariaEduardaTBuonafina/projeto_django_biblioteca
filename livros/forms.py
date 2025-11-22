from django import forms
from .models import Livro

class LivroForm(forms.ModelForm):
    """Formulário para a criação e edição de Livros."""
    class Meta:
        model = Livro
        fields = ['titulo', 'autor', 'ano_publicacao', 'emprestado']
        labels = {
            'titulo': 'Título do Livro',
            'autor': 'Autor',
            'ano_publicacao': 'Ano de Publicação',
            'emprestado': 'Está Emprestado?',
        }