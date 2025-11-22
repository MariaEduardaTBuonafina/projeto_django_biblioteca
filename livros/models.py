from django.db import models

class Livro(models.Model):
    """Representa um livro na biblioteca."""
    
    titulo = models.CharField(
        max_length=200, 
        verbose_name="Título"
    )
    autor = models.CharField(
        max_length=100, 
        verbose_name="Autor"
    )
    ano_publicacao = models.IntegerField(
        verbose_name="Ano de Publicação"
    )
    emprestado = models.BooleanField(
        default=False, 
        verbose_name="Emprestado"
    )

    class Meta:
        verbose_name = "Livro"
        verbose_name_plural = "Livros"
        
    def __str__(self):
        """Retorna a representação em string do objeto Livro."""
        return f"{self.titulo} por {self.autor}"