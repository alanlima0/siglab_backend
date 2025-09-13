from rest_framework import serializers
from django.contrib.auth.hashers import make_password, check_password
from .models import Professor, Coordenador, Laboratorio, HorarioFuncionamento, HorarioFixo, Reserva

# ---------------- Usuários ----------------
class ProfessorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Professor
        fields = ['id', 'nome', 'telefone', 'email', 'matricula', 'senha', 'aprovado']
        extra_kwargs = {'senha': {'write_only': True}}

    def validate_senha(self, value):
        if len(value) < 8:
            raise serializers.ValidationError("A senha deve ter pelo menos 8 caracteres.")
        return value

    def create(self, validated_data):
        validated_data['senha'] = make_password(validated_data['senha'])
        return super().create(validated_data)

    def update(self, instance, validated_data):
        if 'senha' in validated_data:
            validated_data['senha'] = make_password(validated_data['senha'])
        return super().update(instance, validated_data)

class CoordenadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coordenador
        fields = ['id', 'nome', 'telefone', 'email', 'matricula', 'senha', 'aprovado']
        extra_kwargs = {'senha': {'write_only': True}}

    def validate_senha(self, value):
        if len(value) < 8:
            raise serializers.ValidationError("A senha deve ter pelo menos 8 caracteres.")
        return value

    def create(self, validated_data):
        validated_data['senha'] = make_password(validated_data['senha'])
        return super().create(validated_data)

    def update(self, instance, validated_data):
        if 'senha' in validated_data:
            validated_data['senha'] = make_password(validated_data['senha'])
        return super().update(instance, validated_data)

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    senha = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        senha = data.get('senha')

        usuario = None
        try:
            usuario = Professor.objects.get(email=email)
            tipo = 'professor'
        except Professor.DoesNotExist:
            try:
                usuario = Coordenador.objects.get(email=email)
                tipo = 'coordenador'
            except Coordenador.DoesNotExist:
                raise serializers.ValidationError("Usuário não encontrado.")

        if not check_password(senha, usuario.senha):
            raise serializers.ValidationError("Senha incorreta.")

        if not usuario.aprovado:
            raise serializers.ValidationError("Usuário ainda não foi aprovado pelo administrador.")

        data['usuario'] = {
            'id': usuario.id,
            'nome': usuario.nome,
            'email': usuario.email,
            'tipo': tipo
        }
        return data


# ---------------- Laboratório ----------------
class LaboratorioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laboratorio
        fields = '__all__'


# ---------------- Horário de Funcionamento ----------------
class HorarioFuncionamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = HorarioFuncionamento
        fields = '__all__'


# ---------------- Horário Fixo ----------------
class HorarioFixoSerializer(serializers.ModelSerializer):
    class Meta:
        model = HorarioFixo
        fields = '__all__'

    def validate(self, data):
        laboratorio = data.get('laboratorio')
        funcionamento = data.get('funcionamento')
        dia_semana = data.get('dia_semana')

        # Verifica se já existe outro horário fixo no mesmo laboratório e dia/horário
        conflitos = HorarioFixo.objects.filter(
            laboratorio=laboratorio,
            dia_semana=dia_semana,
            funcionamento=funcionamento
        )
        if self.instance:
            conflitos = conflitos.exclude(pk=self.instance.pk)

        if conflitos.exists():
            raise serializers.ValidationError("Conflito de horário fixo para esse laboratório e dia.")

        return data


# ---------------- Reserva ----------------
class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'

    def validate(self, data):
        laboratorio = data.get('laboratorio')
        horario = data.get('horario')
        data_reserva = data.get('data')

        # Verifica conflito com outros horários fixos
        conflitos_fixo = HorarioFixo.objects.filter(
            laboratorio=laboratorio,
            funcionamento=horario
        )
        if conflitos_fixo.exists():
            raise serializers.ValidationError("Este horário conflita com um horário fixo do laboratório.")

        # Verifica conflito com outras reservas
        conflitos_reserva = Reserva.objects.filter(
            laboratorio=laboratorio,
            horario=horario,
            data=data_reserva
        )
        if self.instance:
            conflitos_reserva = conflitos_reserva.exclude(pk=self.instance.pk)

        if conflitos_reserva.exists():
            raise serializers.ValidationError("Este horário já está reservado.")

        return data
