from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SolicitarCadastroProfessorView,
    ProfessorListView,
    SolicitarCadastroCoordenadorView,
    CoordenadorListView,
    LoginView,
    LaboratorioViewSet,
    HorarioFuncionamentoViewSet,
    HorarioFixoViewSet,
    ReservaViewSet
)

router = DefaultRouter()
router.register(r'laboratorios', LaboratorioViewSet, basename='laboratorio')
router.register(r'horarios-funcionamento', HorarioFuncionamentoViewSet, basename='horario-funcionamento')
router.register(r'horarios-fixos', HorarioFixoViewSet, basename='horario-fixo')
router.register(r'reservas', ReservaViewSet, basename='reserva')

urlpatterns = [
    # Rotas antigas de cadastro/login
    path('professor/cadastro/', SolicitarCadastroProfessorView.as_view(), name='professor-cadastro'),
    path('professor/lista/', ProfessorListView.as_view(), name='professor-lista'),
    path('coordenador/cadastro/', SolicitarCadastroCoordenadorView.as_view(), name='coordenador-cadastro'),
    path('coordenador/lista/', CoordenadorListView.as_view(), name='coordenador-lista'),
    path('login/', LoginView.as_view(), name='login'),

    # Rotas de CRUD via ViewSet
    path('', include(router.urls)),

    # Rotas customizadas (para buscas específicas)
    path('horarios-fixos/laboratorio/<int:laboratorio_id>/', HorarioFixoViewSet.as_view({'get': 'find_by_laboratorio'}), name='horario-fixo-laboratorio'),
    path('reservas/professor/<int:professor_id>/', ReservaViewSet.as_view({'get': 'find_by_professor'}), name='reserva-professor'),
]
