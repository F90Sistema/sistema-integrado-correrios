from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import OutrasSolicitacao, Usuario, SolicitacaoCertificado

# Formulário de registro de usuário
class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    curso = forms.ChoiceField(
        choices=Usuario.CURSO_CHOICES,
        label="Curso",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    telefone = forms.CharField(
        max_length=15,
        label="Telefone",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = Usuario  # Modelo de usuário personalizado
        fields = ['username', 'email', 'curso', 'telefone', 'password1', 'password2']

# Formulário para solicitação
class OutrasSolicitacaoForm(forms.ModelForm):
    class Meta:
        model = OutrasSolicitacao
        fields = ['tipo']
        widgets = {
            'tipo': forms.Select(attrs={'class': 'form-control'}),
        }

# Formulário para solicitação de certificado
class SolicitacaoCertificadoForm(forms.ModelForm):
    class Meta:
        model = SolicitacaoCertificado
        fields = ['nome', 'cpf', 'tipo_envio', 'comprovante_pagamento', 'cep']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'cpf': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo_envio': forms.Select(attrs={'class': 'form-control'}),
            'comprovante_pagamento': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'cep': forms.TextInput(attrs={'class': 'form-control'})
        }

    def clean(self):
        cleaned_data = super().clean()
        if 'nome' in cleaned_data and cleaned_data['nome']:
            cleaned_data['nome'] = cleaned_data['nome'].upper()
        if 'cpf' in cleaned_data and cleaned_data['cpf']:
            cleaned_data['cpf'] = cleaned_data['cpf'].upper()
        if 'cep' in cleaned_data and cleaned_data['cep']:
            cleaned_data['cep'] = cleaned_data['cep'].upper()
        return cleaned_data

# Formulário para envio de comprovante
class ComprovanteForm(forms.ModelForm):
    class Meta:
        model = SolicitacaoCertificado
        fields = ['comprovante_pagamento']
