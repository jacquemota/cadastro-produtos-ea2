from django.contrib import admin
from .models import Aluno, Curso


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'sobrenome', 'email')
    search_fields = ('nome', 'sobrenome', 'email')
    ordering = ('nome', 'sobrenome')
    filter_horizontal = ('cursos',)


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'descricao')
    search_fields = ('titulo', 'descricao')
    ordering = ('titulo',)
