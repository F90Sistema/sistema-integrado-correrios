from django.contrib import admin
from django.utils.html import format_html, mark_safe
from django.urls import path, reverse
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.http import HttpResponseRedirect
from .models import Usuario, OutrasSolicitacao, SolicitacaoCertificado
from django.contrib.auth.admin import UserAdmin
from .models import Agendamento
from .models import DataBloqueada

from django.contrib import admin
from .models import DataBloqueada

@admin.register(DataBloqueada)
class DataBloqueadaAdmin(admin.ModelAdmin):
    list_display = ('data', 'motivo')

  
    
@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):  
    list_display = ('username', 'email', 'curso', 'telefone', 'endereco', 'liberado_certificado', 'redefinir_senha')
    search_fields = ('username', 'email', 'curso')
    list_filter = ('liberado_certificado',)

    fieldsets = UserAdmin.fieldsets + (
        ("Permissões Especiais", {
            "fields": ("liberado_certificado",)
        }),
    )

    def redefinir_senha(self, obj):
        url = reverse('admin:auth_user_password_change', args=[obj.pk])
        return format_html('<a href="{}" class="btn btn-warning btn-sm">Redefinir Senha</a>', url)

    redefinir_senha.short_description = "Redefinir Senha"



@admin.register(OutrasSolicitacao)
class SolicitacaoAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'tipo', 'status', 'data_solicitacao', 'marcar_como_concluido')
    list_filter = ('status', 'tipo')
    search_fields = ('aluno__username', 'aluno__email')

    def marcar_como_concluido(self, obj):
        if obj.status != "concluido":
            url = reverse("admin:marcar_concluido_solicitacao", args=[obj.id])
            return format_html('<a class="btn btn-success btn-sm" href="{}">Concluir</a>', url)
        return "Concluído"

    marcar_como_concluido.short_description = "Ações"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('marcar_concluido_solicitacao/<int:solicitacao_id>/', self.admin_site.admin_view(self.marcar_concluido), name="marcar_concluido_solicitacao"),
        ]
        return custom_urls + urls

    def marcar_concluido(self, request, solicitacao_id):
        solicitacao = get_object_or_404(OutrasSolicitacao, id=solicitacao_id)
        solicitacao.status = "concluido"
        solicitacao.save()
        messages.success(request, "Solicitação marcada como concluída.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/admin/'))

@admin.register(SolicitacaoCertificado)
class SolicitacaoCertificadoAdmin(admin.ModelAdmin):
    list_display = (
        'aluno', 'nome', 'cpf', 'telefone', 'endereco', 'cep', 'tipo_envio', 
        'mostrar_valor_envio', 'tempo_entrega', 'codigo_rastreio', 'status', 
        'comprovante_link', 'marcar_como_concluido', 
    )
    search_fields = ('nome', 'cpf', 'aluno__username')
    list_filter = ('status', 'tipo_envio')

    # Adicionamos `valor_envio` aos campos editáveis
    fields = ('aluno', 'nome', 'cpf', 'telefone', 'endereco', 'cep', 'tipo_envio', 
              'valor_envio', 'tempo_entrega', 'codigo_rastreio', 'status', 
              'mensagem_admin', 'comprovante_pagamento', 'documento_admin','simulacao_frete',)
    readonly_fields = ('data_solicitacao', 'simulacao_frete',)

    def mostrar_valor_envio(self, obj):
        """ Mostra o valor correto no Admin """
        if obj.valor_envio is not None:
            return f"R$ {obj.valor_envio:.2f}"
        return "Valor não informado"

    mostrar_valor_envio.short_description = "Valor do Envio"

    def comprovante_link(self, obj):
        """ Exibe um link para download do comprovante de pagamento se houver um arquivo anexado """
        if obj.comprovante_pagamento:
            return format_html('<a href="{}" target="_blank" class="btn btn-outline-primary btn-sm">Baixar</a>', obj.comprovante_pagamento.url)
        return "NenhumM"

    comprovante_link.short_description = "Comprovante"

    def marcar_como_concluido(self, obj):
        if obj.status != "concluido":
            url = reverse("admin:marcar_concluido_certificado", args=[obj.id])
            return format_html('<a class="btn btn-success btn-sm" href="{}">Concluir</a>', url)
        return "Concluído"

    marcar_como_concluido.short_description = "Ações"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('marcar_concluido_certificado/<int:solicitacao_id>/', self.admin_site.admin_view(self.marcar_concluido), name="marcar_concluido_certificado"),
        ]
        return custom_urls + urls

    def marcar_concluido(self, request, solicitacao_id):
        solicitacao = get_object_or_404(SolicitacaoCertificado, id=solicitacao_id)
        solicitacao.status = "concluido"
        solicitacao.save()
        messages.success(request, "Solicitação de certificado marcada como concluída.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/admin/'))
    
    def simulacao_frete(self, obj):
        if obj.cep:
            url_frete = "https://www2.correios.com.br/sistemas/precosPrazos/"

            return mark_safe(f'''
                <style>
                    .modal-frete-backdrop {{
                        display: none;
                        position: fixed;
                        top: 0;
                        left: 0;
                        width: 100%;
                        height: 100%;
                        background: rgba(0, 0, 0, 0.5);
                        justify-content: center;
                        align-items: center;
                        z-index: 1000;
                    }}

                    .modal-frete {{
                        background: white;
                        width: 90%;
                        height: 80%;
                        padding: 20px;
                        border-radius: 10px;
                        box-shadow: 0px 0px 10px rgba(0,0,0,0.3);
                        position: relative;
                    }}

                    .modal-frete-close {{
                        position: absolute;
                        top: 10px;
                        right: 15px;
                        cursor: pointer;
                        font-size: 20px;
                        color: red;
                    }}

                    .btn-abrir-modal {{
                        padding: 10px 15px;
                        background: #007bff;
                        color: white;
                        font-weight: bold;
                        text-decoration: none;
                        border-radius: 5px;
                        text-align: center;
                        cursor: pointer;
                        border: none;
                        outline: none;
                    }}

                    .btn-abrir-modal:hover {{
                        background: #0056b3;
                    }}

                    @media (max-width: 768px) {{
                        .modal-frete {{
                            width: 95%;
                            height: 90%;
                        }}
                    }}
                </style>

                <script>
                    document.addEventListener("DOMContentLoaded", function() {{
                        var modal = document.getElementById("modal-frete-{obj.id}");
                        var backdrop = document.getElementById("modal-frete-backdrop-{obj.id}");
                        var btnAbrir = document.getElementById("btn-abrir-modal-{obj.id}");
                        var btnFechar = document.getElementById("modal-frete-close-{obj.id}");

                        if (btnAbrir && modal && backdrop && btnFechar) {{
                            btnAbrir.addEventListener("click", function(event) {{
                                event.preventDefault();
                                modal.style.display = "block";
                                backdrop.style.display = "flex";
                            }});

                            btnFechar.addEventListener("click", function() {{
                                modal.style.display = "none";
                                backdrop.style.display = "none";
                            }});

                            backdrop.addEventListener("click", function(event) {{
                                if (event.target === backdrop) {{
                                    modal.style.display = "none";
                                    backdrop.style.display = "none";
                                }}
                            }});
                        }}
                    }});
                </script>

                <button id="btn-abrir-modal-{obj.id}" class="btn-abrir-modal">Simular Frete</button>

                <div id="modal-frete-backdrop-{obj.id}" class="modal-frete-backdrop">
                    <div id="modal-frete-{obj.id}" class="modal-frete">
                        <span id="modal-frete-close-{obj.id}" class="modal-frete-close">&times;</span>
                        <iframe src="{url_frete}" width="100%" height="100%"></iframe>
                    </div>
                </div>
            ''')

        return "Informe um CEP para simular o frete."

    simulacao_frete.short_description = "Simulação de Frete"
    
    
@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'sobrenome', 'email', 'curso', 'status', 'data_solicitacao', 'data_prova')
    list_filter = ('status', 'curso', 'data_solicitacao')
    search_fields = ('nome', 'sobrenome', 'email', 'curso')
    ordering = ('-data_solicitacao',)
    readonly_fields = ('data_solicitacao',)

    # Personaliza o formulário de edição no admin
    fieldsets = (
        ("Informações do Aluno", {
            'fields': ('nome', 'sobrenome', 'telefone', 'email', 'curso')
        }),
        ("Status do Agendamento", {
            'fields': ('status', 'justificativa')
        }),
        ("Data da Solicitação", {
            'fields': ('data_solicitacao',)
        }),
        ("Data da Prova", {
            'fields': ('data_prova',)  # Adicionando data_prova no form de admin
        }),
    )