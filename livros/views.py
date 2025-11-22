from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Livro
from .forms import LivroForm

def lista_livros(request):
    """Exibe a lista de todos os livros."""
    livros = Livro.objects.all().order_by('titulo')
    contexto = {'livros': livros}
    return render(request, 'livros/lista_livros.html', contexto)

def adicionar_livro(request):
    """Permite adicionar um novo livro."""
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_livros')
    else:
        form = LivroForm()
    
    contexto = {'form': form}
    return render(request, 'livros/adicionar_livro.html', contexto)

@require_POST
def alternar_status(request, livro_id):
    """Alterna o status 'emprestado' de um livro (Disponível <-> Emprestado)."""
    livro = get_object_or_404(Livro, pk=livro_id) 
    livro.emprestado = not livro.emprestado
    livro.save()
    return redirect('lista_livros')