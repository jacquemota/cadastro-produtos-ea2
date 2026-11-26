from django import forms
from .models import Produto


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'descricao', 'preco', 'validade']

        labels = {
            'nome': 'Nome do produto',
            'descricao': 'Descrição',
            'preco': 'Preço (R$)',
            'validade': 'Data de validade',
        }

        widgets = {
            'validade': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }