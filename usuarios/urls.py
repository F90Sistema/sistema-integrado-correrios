from django.urls import path
from .views import (
    dashboard,
    marcar_certificado_concluido,
    marcar_concluido,
    painel_solicitacoes,
    registrar_usuario,
    login_usuario,
    logout_usuario,
    solicitar_certificado,
    solicitar_outras,
    
    
)
from usuarios import views

urlpatterns = [
    path("registro/", registrar_usuario, name="registro"),
    path("login/", login_usuario, name="login"),
    path("logout/", logout_usuario, name="logout"),
    path("dashboard/", dashboard, name="dashboard"),
    path("solicitacoes/", painel_solicitacoes, name="painel_solicitacoes"),
    path("solicitar_outras", solicitar_outras, name="solicitar_outras"),
    path('enviar_comprovante/<int:id>/', views.enviar_comprovante, name='enviar_comprovante'),
    path("solicitar-certificado/", solicitar_certificado, name="solicitar_certificado"),
    path("marcar_concluido/<int:certificado_id>/", marcar_certificado_concluido, name="marcar_certificado_concluido"),
    path('admin/marcar_concluido/<int:solicitacao_id>/', marcar_concluido, name='marcar_concluido'),
    
    path("agendamento/", views.pagina_agendamento, name="pagina_agendamento"),
    path("acompanhamento/", views.acompanhamento_agendamento, name="acompanhamento_agendamento"),
    
]
