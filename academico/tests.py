from django.test import TestCase
from django.urls import reverse
from .models import Aluno, Curso


class AcademicoTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.curso1 = Curso.objects.create(
            titulo='Programação Python',
            descricao='Introdução à programação.'
        )

        cls.curso2 = Curso.objects.create(
            titulo='Framework Django',
            descricao='Desenvolvimento web com Django.'
        )

        cls.aluno = Aluno.objects.create(
            nome='Maria',
            sobrenome='Silva',
            email='maria@example.com'
        )

        cls.aluno.cursos.add(cls.curso1, cls.curso2)

    # Teste 1 - Cadastro de aluno
    def test_cadastro_aluno(self):
        self.assertEqual(Aluno.objects.count(), 1)
        self.assertEqual(self.aluno.nome, 'Maria')
        self.assertEqual(str(self.aluno), 'Maria Silva')

    # Teste 2 - Cadastro de curso
    def test_cadastro_curso(self):
        self.assertEqual(Curso.objects.count(), 2)
        self.assertEqual(str(self.curso1), 'Programação Python')

    # Teste 3 - Relacionamento muitos para muitos
    def test_relacionamento_aluno_cursos(self):
        self.assertEqual(self.aluno.cursos.count(), 2)
        self.assertIn(self.curso1, self.aluno.cursos.all())
        self.assertIn(self.aluno, self.curso1.alunos.all())

    # Teste 4 - Página inicial
    def test_pagina_inicial(self):
        resposta = self.client.get(reverse('inicio'))

        self.assertEqual(resposta.status_code, 200)
        self.assertTemplateUsed(resposta, 'academico/inicio.html')
        self.assertEqual(resposta.context['total_alunos'], 1)
        self.assertEqual(resposta.context['total_cursos'], 2)
        self.assertEqual(resposta.context['total_matriculas'], 2)

    # Teste 5 - Página de alunos
    def test_pagina_alunos(self):
        resposta = self.client.get(reverse('lista_alunos'))

        self.assertEqual(resposta.status_code, 200)
        self.assertTemplateUsed(resposta, 'academico/alunos.html')
        self.assertContains(resposta, 'Maria')
        self.assertContains(resposta, 'maria@example.com')
        self.assertContains(resposta, 'Programação Python')

    # Teste 6 - Página de cursos
    def test_pagina_cursos(self):
        resposta = self.client.get(reverse('lista_cursos'))

        self.assertEqual(resposta.status_code, 200)
        self.assertTemplateUsed(resposta, 'academico/cursos.html')
        self.assertContains(resposta, 'Framework Django')
        self.assertContains(resposta, 'Maria')

    # Teste 7 - Proteção do painel administrativo
    def test_acesso_admin_sem_login(self):
        resposta = self.client.get(reverse('admin:index'))

        self.assertRedirects(
            resposta,
            reverse('admin:login') + '?next=/admin/'
        )
