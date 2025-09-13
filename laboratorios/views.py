from rest_framework import viewsets, generics, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework.views import APIView
from django.contrib.auth.hashers import check_password
from rest_framework.decorators import action

from .models import (
    Professor, Coordenador,
    Laboratorio, HorarioFuncionamento,
    HorarioFixo, Reserva
)
from .serializers import (
    ProfessorSerializer, CoordenadorSerializer,
    LoginSerializer, LaboratorioSerializer,
    HorarioFuncionamentoSerializer, HorarioFixoSerializer,
    ReservaSerializer
)

# ---------------- Usuários ----------------
class SolicitarCadastroProfessorView(generics.CreateAPIView):
    """
    Endpoint que recebe a solicitação de cadastro de usuários do tipo professor.
    Todos os novos usuários começam com aprovado=False
    """
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer

class ProfessorListView(generics.ListAPIView):
    queryset = Professor.objects.filter(aprovado=True)  # só retorna aprovados
    serializer_class = ProfessorSerializer

class SolicitarCadastroCoordenadorView(generics.CreateAPIView):
    """
    Endpoint que recebe a solicitação de cadastro de usuários do tipo coordenador.
    Todos os novos usuários começam com aprovado=False
    """
    queryset = Coordenador.objects.all()
    serializer_class = CoordenadorSerializer

class CoordenadorListView(generics.ListAPIView):
    queryset = Coordenador.objects.filter(aprovado=True)  # só retorna aprovados
    serializer_class = CoordenadorSerializer

class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        usuario = serializer.validated_data['usuario']

        return Response({
            'id': usuario['id'],
            'nome': usuario['nome'],
            'email': usuario['email'],
            'tipo': usuario['tipo']
        }, status=status.HTTP_200_OK)


# ---------------- Laboratório ----------------
class LaboratorioViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Laboratorio.objects.all().order_by('nome')
    serializer_class = LaboratorioSerializer


# ---------------- Horário de Funcionamento ----------------
class HorarioFuncionamentoViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = HorarioFuncionamento.objects.all().order_by('turno')
    serializer_class = HorarioFuncionamentoSerializer


# ---------------- Horário Fixo ----------------
class HorarioFixoViewSet(viewsets.ModelViewSet):
    queryset = HorarioFixo.objects.all().order_by('laboratorio')
    serializer_class = HorarioFixoSerializer

    def perform_create(self, serializer):
        # Salva diretamente, sem checagem de usuário
        serializer.save()

    def perform_update(self, serializer):
        serializer.save()

    @action(detail=False, methods=['get'], url_path='por-laboratorio/(?P<laboratorio_id>[^/.]+)')
    def find_by_laboratorio(self, request, laboratorio_id=None):
        horarios = HorarioFixo.objects.filter(laboratorio=laboratorio_id)
        if not horarios.exists():
            return Response({"message": "Horários não encontrados"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(horarios, many=True)
        return Response(serializer.data)


# ---------------- Reserva ----------------
class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all().order_by('data', 'horario')
    serializer_class = ReservaSerializer

    def perform_create(self, serializer):
        # Salva diretamente, sem checagem de usuário
        serializer.save()

    def perform_update(self, serializer):
        serializer.save()

    @action(detail=False, methods=['get'], url_path='por-laboratorio/(?P<laboratorio_id>[^/.]+)')
    def find_by_laboratorio(self, request, laboratorio_id=None):
        reservas = Reserva.objects.filter(laboratorio=laboratorio_id)
        if not reservas.exists():
            return Response({"message": "Reservas não encontradas"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(reservas, many=True)
        return Response(serializer.data)