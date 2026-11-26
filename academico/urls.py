from django.urls import path
from . import views


urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('alunos/', views.lista_alunos, name='lista_alunos'),
    path('cursos/', views.lista_cursos, name='lista_cursos'),
    path('produtos/novo/', views.produto_new, name='produto_new'),
]
