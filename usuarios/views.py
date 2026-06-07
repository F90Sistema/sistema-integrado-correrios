from django.contrib import messages  
from django.contrib.auth import login, logout, authenticate  
from django.contrib.auth.decorators import login_required  
from django.shortcuts import render, redirect, get_object_or_404  
from .forms import RegistroUsuarioForm, OutrasSolicitacaoForm, SolicitacaoCertificadoForm  
from .models import OutrasSolicitacao, SolicitacaoCertificado  
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from .models import SolicitacaoCertificado
from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Agendamento


# Cadastro de usuário
def registrar_usuario(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, "Cadastro realizado com sucesso! Bem-vindo!")
            return redirect('dashboard')
        else:
            messages.error(request, "Erro no cadastro. Verifique os dados e tente novamente.")
    else:
        form = RegistroUsuarioForm()
    
    return render(request, 'usuarios/registro.html', {'form': form})

# Login de usuário
def login_usuario(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.GET.get("next", "dashboard")  # Redireciona para a URL original ou dashboard
            messages.success(request, "Login realizado com sucesso!")
            return redirect(next_url)
        else:
            messages.error(request, "Usuário ou senha inválidos.")

    return render(request, "usuarios/login.html")

# Logout de usuário
@login_required
def logout_usuario(request):
    logout(request)
    messages.info(request, "Você saiu da sua conta.")
    return redirect("login")

# Dashboard do usuário
@login_required
def dashboard(request):
    return render(request, "usuarios/dashboard.html")

# Painel de solicitações de certificado ou declaração
@login_required
def painel_solicitacoes(request):
    if request.method == "POST":
        form = OutrasSolicitacaoForm(request.POST)
        if form.is_valid():
            solicitacao = form.save(commit=False)
            solicitacao.aluno = request.user
            solicitacao.save()
            messages.success(request, "Solicitação enviada com sucesso!")
            return redirect("painel_solicitacoes")
        else:
            messages.error(request, "Erro ao enviar a solicitação. Verifique os dados e tente novamente.")
    else:
        form = OutrasSolicitacaoForm()

    # Buscar solicitações do usuário
    solicitacoes = OutrasSolicitacao.objects.filter(aluno=request.user)
    certificados = SolicitacaoCertificado.objects.filter(aluno=request.user)

    return render(request, "usuarios/painel_solicitacoes.html", {
        "form": form,
        "solicitacoes": solicitacoes,
        "certificados": certificados
    })


# Solicitação de certificado
from .models import SolicitacaoCertificado, Agendamento, Usuario  # Certifique-se de importar o Usuario

@login_required
def solicitar_certificado(request):
    # Verifica se o aluno tem agendamento aprovado
    agendamento_aprovado = Agendamento.objects.filter(
        email__iexact=request.user.email,  # ignora maiúsculas/minúsculas
        status='aprovado'
    ).exists()

    # Verifica se o admin liberou manualmente
    liberado_manual = request.user.liberado_certificado

    # Bloqueia caso não tenha agendamento nem liberação manual
    if not agendamento_aprovado and not liberado_manual:
        messages.error(request, "Você só pode solicitar o certificado após ter um agendamento aprovado ou ter sido liberado manualmente pela secretaria.")
        return redirect("painel_solicitacoes")

    if request.method == "POST":
        form = SolicitacaoCertificadoForm(request.POST, request.FILES)
        
        if form.is_valid():
            certificado = form.save(commit=False)
            certificado.aluno = request.user
            certificado.save()
            messages.success(request, "Solicitação de certificado enviada com sucesso!")
            return redirect("painel_solicitacoes")
        else:
            print(form.errors)
            messages.error(request, "Erro ao solicitar certificado. Verifique os dados e tente novamente.")
    else:
        form = SolicitacaoCertificadoForm()

    return render(request, "usuarios/solicitar_certificado.html", {"form": form})


# Marcar certificado como concluído no Django Admin
@login_required
def marcar_certificado_concluido(request, certificado_id):
    certificado = get_object_or_404(SolicitacaoCertificado, id=certificado_id)
    certificado.status = "Concluído"
    certificado.save()
    messages.success(request, "Certificado marcado como concluído!")
    return redirect('/admin/usuarios/solicitacaocertificado/')



# Marcar solicitação como concluída
@login_required
def marcar_concluido(request, solicitacao_id):
    solicitacao = get_object_or_404(OutrasSolicitacao, id=solicitacao_id)
    solicitacao.status = "concluido"
    solicitacao.save()
    messages.success(request, "Solicitação marcada como concluída com sucesso!")
    return redirect("/admin/usuarios/solicitacao/")  # Redireciona de volta ao admin

def enviar_comprovante(request, id):
    solicitacao = get_object_or_404(SolicitacaoCertificado, id=id)
    
    if request.method == 'POST' and request.FILES.get('comprovante'):
        comprovante = request.FILES['comprovante']
        solicitacao.comprovante_pagamento = comprovante
        solicitacao.save()
        
        messages.success(request, 'Comprovante enviado com sucesso!')
        return redirect('painel_solicitacoes')  # Redireciona para o painel de solicitações
    
    return redirect('painel_solicitacoes')  # Caso não haja envio de arquivo, redireciona para o painel


# Painel de solicitações de certificado ou declaração
@login_required
def solicitar_outras(request):
    if request.method == "POST":
        form = OutrasSolicitacaoForm(request.POST)
        if form.is_valid():
            solicitacao = form.save(commit=False)
            solicitacao.aluno = request.user
            solicitacao.save()
            messages.success(request, "Solicitação enviada com sucesso!")
            return redirect("solicitar_outras")
        else:
            messages.error(request, "Erro ao enviar a solicitação. Verifique os dados e tente novamente.")
    else:
        form = OutrasSolicitacaoForm()

    # Buscar solicitações do usuário
    solicitacoes = OutrasSolicitacao.objects.filter(aluno=request.user)
    certificados = SolicitacaoCertificado.objects.filter(aluno=request.user)

    return render(request, "usuarios/solicitar_outras.html", {
        "form": form,
        "solicitacoes": solicitacoes,
        "certificados": certificados
    })


from django.shortcuts import render, redirect
from .models import Agendamento, DataBloqueada  # Certifique-se de importar aqui
from django.utils import timezone
from django.core.exceptions import ValidationError
import json

def pagina_agendamento(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        sobrenome = request.POST.get("sobrenome")
        telefone = request.POST.get("telefone")
        email = request.POST.get("email")
        curso = request.POST.get("curso")
        data_prova = request.POST.get("data_prova")

        # Cria o agendamento
        Agendamento.objects.create(
            nome=nome,
            sobrenome=sobrenome,
            telefone=telefone,
            email=email,
            curso=curso,
            data_prova=data_prova
        )
        return redirect("acompanhamento_agendamento")

    # Pegando todas as datas bloqueadas com motivo
    datas = DataBloqueada.objects.all()
    datas_bloqueadas = {
        data.data.strftime("%Y-%m-%d"): data.motivo
        for data in datas
    }

    return render(request, "usuarios/agendamento.html", {
        "datas_bloqueadas": json.dumps(datas_bloqueadas)  # Envia como JSON pro JS
    })


def acompanhamento_agendamento(request):
    if request.method == "POST":
        email = request.POST.get("email")
        agendamentos = Agendamento.objects.filter(email=email)

        if not agendamentos.exists():
            return HttpResponse("Nenhum agendamento encontrado para este email.")

        return render(request, "usuarios/lista_agendamentos.html", {"agendamentos": agendamentos})

    return render(request, "usuarios/acompanhamento.html")