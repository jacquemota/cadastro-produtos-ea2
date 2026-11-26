from django.shortcuts import render
from .models import Aluno, Curso


def inicio(request):
    total_alunos = Aluno.objects.count()
    total_cursos = Curso.objects.count()
    total_matriculas = Aluno.cursos.through.objects.count()

    return render(request, 'academico/inicio.html', {
        'total_alunos': total_alunos,
        'total_cursos': total_cursos,
        'total_matriculas': total_matriculas,
    })


def lista_alunos(request):
    alunos = Aluno.objects.prefetch_related(
        'cursos'
    ).order_by('nome', 'sobrenome')

    return render(request, 'academico/alunos.html', {
        'alunos': alunos
    })


def lista_cursos(request):
    cursos = Curso.objects.prefetch_related(
        'alunos'
    ).order_by('titulo')

    return render(request, 'academico/cursos.html', {
        'cursos': cursos
    })
from django.shortcuts import redirect
from .forms import ProdutoForm


def produto_new(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/produtos/novo/?sucesso=1')
    else:
        form = ProdutoForm()

    return render(request, 'academico/produto_form.html', {
        'form': form
    })