# Sistema de Gestão Acadêmica

Projeto desenvolvido para a 1ª Experiência de Aprendizagem (EA), utilizando o framework Django.

## Objetivo

Desenvolver um sistema web para gerenciamento de alunos, cursos e matrículas.

## Funcionalidades

- Cadastro de alunos com nome, sobrenome e e-mail.
- Cadastro de cursos com título e descrição.
- Relacionamento muitos para muitos entre alunos e cursos.
- Gerenciamento pelo Django Admin.
- Listagem de alunos e cursos utilizando URLs, views e templates.
- Dashboard com indicadores acadêmicos.
- Sete testes automatizados aprovados.

## Tecnologias

- Python 3.13
- Django 5.2
- SQLite
- HTML e CSS
- Git e GitHub

## Instalação no Windows (PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

$env:DJANGO_SECRET_KEY = (python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")

python manage.py migrate
python manage.py loaddata dados_demo
python manage.py createsuperuser
python manage.py runserver
```

## Endereços do sistema

- Início: http://127.0.0.1:8000/
- Alunos: http://127.0.0.1:8000/alunos/
- Cursos: http://127.0.0.1:8000/cursos/
- Administração: http://127.0.0.1:8000/admin/

## Testes automatizados

```powershell
python manage.py test academico
```

## Resultados

O sistema foi validado com cinco alunos, cinco cursos,
doze matrículas e sete testes automatizados aprovados.

Projeto acadêmico desenvolvido para fins educacionais.
