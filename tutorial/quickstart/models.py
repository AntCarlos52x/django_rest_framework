from django.db import models

# Create your models here.

class Autor(models.Model):
    nome = models.CharField(max_length=200)
    biografia = models.TextField(blank=True)

    def __str__(self):
        return self.nome

class Editora(models.Model):
    nome = models.CharField(max_length=100)
    site = models.URLField(blank=True)

    def __str__(self):
        return self.nome

class Livro(models.Model):
    titulo = models.CharField(max_length=255)
    isbn = models.CharField(max_length=13, unique=True)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='livros')
    editora = models.ForeignKey(Editora, on_delete=models.CASCADE, related_name='livros')
    data_publicacao = models.DateField()

    def __str__(self):
        return self.titulo