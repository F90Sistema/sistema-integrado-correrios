from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils import timezone

class Usuario(AbstractUser):
    """Modelo personalizado de usuário com informações adicionais como curso, telefone e endereço."""

    CURSO_CHOICES = [
        ("administracao", "Administração"),
        ("tecnologia", "Tecnologia"),
        ("saude", "Saúde"),
        ("educacao", "Educação"),
    ]

    curso = models.CharField(
        max_length=20,
        choices=CURSO_CHOICES,
        verbose_name="Curso"
    )
    telefone = models.CharField(max_length=15, verbose_name="Telefone")
    endereco = models.TextField(verbose_name="Endereço", blank=True, null=True)
    liberado_certificado = models.BooleanField(
        default=False,
        verbose_name="Liberação Manual de Certificado"
    )

    def __str__(self):
        return f"{self.username} ({self.get_curso_display()})"


class SolicitacaoCertificado(models.Model):
    """Modelo para solicitação de certificados, incluindo informações de envio e status."""

    STATUS_CHOICES = [
        ("pendente", "Pendente"),
        ("em_andamento", "Em Andamento"),
        ("concluido", "Concluído"),
    ]

    TIPO_ENVIO_CHOICES = [
        ("sedex", "Sedex"),
        ("carta_registrada", "Carta Registrada"),
    ]

    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="certificados",
        verbose_name="Aluno"
    )
    nome = models.CharField(max_length=255, verbose_name="Nome Completo")
    cpf = models.CharField(max_length=14, verbose_name="CPF")
    telefone = models.CharField(max_length=15, verbose_name="Telefone", blank=True, null=True)
    endereco = models.TextField(verbose_name="Endereço", blank=True, null=True)
    cep = models.CharField(max_length=8, blank=True, null=True)
    tipo_envio = models.CharField(max_length=50, choices=TIPO_ENVIO_CHOICES, verbose_name="Tipo de Envio")
    valor_sedex = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True, default=0.00, verbose_name="Valor do Sedex")
    prazo_entrega = models.CharField(max_length=50, blank=True, null=True, verbose_name="Prazo de Entrega")
    codigo_rastreio = models.CharField(max_length=50, blank=True, null=True, verbose_name="Código de Rastreamento")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pendente", verbose_name="Status")
    data_solicitacao = models.DateTimeField(auto_now_add=True, verbose_name="Data da Solicitação")
    comprovante_pagamento = models.FileField(upload_to="comprovantes/", null=True, blank=True, verbose_name="Comprovante de Pagamento")
    mensagem_admin = models.TextField(blank=True, null=True, verbose_name="Mensagem do Administrador")
    documento_admin = models.FileField(upload_to="documentos_admin/", null=True, blank=True, verbose_name="Documento do Administrador")
    tempo_entrega = models.CharField(max_length=100, blank=True, null=True, verbose_name="Tempo de Entrega")
    valor_envio = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)


    
    def __str__(self):
        return f"{self.nome} - {self.get_status_display()} ({self.tipo_envio})"



class OutrasSolicitacao(models.Model):
    """Modelo para solicitações gerais como declarações e Requerimento."""

    TIPOS_SOLICITACAO = [
        ("declaracao", "Declaração"),
        ("Requerimento", "Requerimento"),
    ]

    STATUS_SOLICITACAO = [
        ("pendente", "Pendente"),
        ("em_andamento", "Em andamento"),
        ("concluido", "Concluído"),
    ]

    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="Outrassolicitacoes",
        verbose_name="Aluno"
    )
    tipo = models.CharField(max_length=20, choices=TIPOS_SOLICITACAO, verbose_name="Tipo de Solicitação")
    data_solicitacao = models.DateTimeField(auto_now_add=True, verbose_name="Data da Solicitação")
    status = models.CharField(max_length=20, choices=STATUS_SOLICITACAO, default="pendente", verbose_name="Status")

    def __str__(self):
        return f"{self.aluno.username} - {self.get_tipo_display()} - {self.get_status_display()}"


class Agendamento(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('aprovado', 'Aprovado'),
        ('recusado', 'Recusado'),
    ]

    nome = models.CharField(max_length=100)
    sobrenome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=15)
    email = models.EmailField()
    curso = models.CharField(max_length=100)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pendente')
    justificativa = models.TextField(blank=True, null=True)  # Usado para indeferimentos
    data_solicitacao = models.DateTimeField(auto_now_add=True)
    data_prova = models.DateField(default=timezone.now)

    def clean(self):
        # Validação do telefone
       
        # Validação da data de prova
        if self.data_prova < timezone.now().date():
            raise ValidationError("A data da prova não pode ser no passado.")

        # Outras validações adicionais podem ser feitas aqui
        return super().clean()

    def __str__(self):
        return f"{self.nome} {self.sobrenome} - {self.status}"
    
    
from django.db import models

class DataBloqueada(models.Model):
    data = models.DateField(unique=True)
    motivo = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.data} - {self.motivo}"

