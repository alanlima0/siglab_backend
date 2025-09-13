from django.db import models
from django.core.exceptions import ValidationError


# classes de usuarios (Professor e Coordenador)
class UsuarioBase(models.Model):
    nome = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=128)
    telefone = models.CharField(max_length=20)
    matricula = models.CharField(max_length=50, unique=True)
    aprovado = models.BooleanField(default=False)

    class Meta:
        abstract = True

    def clean(self):
        if len(self.senha) < 8 and not self.senha.startswith('pbkdf2_'):
            raise ValidationError("Senha muito curta")
    
    def __str__(self):
        return self.nome


class Professor(UsuarioBase):
    pass


class Coordenador(UsuarioBase):
    pass


# Classe para laboratórios
class Laboratorio(models.Model):
    TIPO_CHOICES = [
        ('INF','Informática'),
        ('QUI','Química'),
        ('FIS','Física'),
        ('ANA','Anatomia'),
        ('OUT','Outro'),
    ]
    nome = models.CharField(max_length=100)
    bloco = models.CharField(max_length=50)
    capacidade = models.PositiveIntegerField()
    tipo = models.CharField(max_length=30, choices=TIPO_CHOICES)
    responsavel = models.ForeignKey(
        Coordenador,
        on_delete=models.SET_NULL,
        null=True,
        related_name='laboratorios',
    )

    def __str__(self):
        return f'{self.nome} - Bloco {self.bloco}'


# classe para horários de funcionamentos
class HorarioFuncionamento(models.Model):
    TURNO_CHOICES = [
        ('manha','Manhã'),
        ('tarde','Tarde'),
        ('noite','Noite'),
    ]
    HORARIO_CHOICES = [
        ('AB','AB'),
        ('CD','CD'),
    ]

    turno = models.CharField(max_length=10, choices=TURNO_CHOICES)
    periodo = models.CharField(max_length=2, choices=HORARIO_CHOICES)
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()

    def __str__(self):
        return f'{self.turno.upper()} {self.periodo} ({self.hora_inicio} - {self.hora_fim})'


# Classe para os horários fixos
class HorarioFixo(models.Model):
    DIAS_CHOICES = [
        (0,'Segunda-feira'),
        (1,'Terça-feira'),
        (2,'Quarta-feira'),
        (3,'Quinta-feira'),
        (4,'Sexta-feira'),
        (5,'Sábado'),
        (6,'Domingo'),
    ]

    laboratorio = models.ForeignKey(
        Laboratorio,
        on_delete=models.CASCADE,
        related_name='horarios_fixos',
    )
    dia_semana = models.IntegerField(choices=DIAS_CHOICES)
    funcionamento = models.ForeignKey(
        HorarioFuncionamento,
        on_delete=models.CASCADE,
        related_name='horarios_fixos'
    )
    disciplina = models.CharField(max_length=100, blank=True, null=True)
    turma = models.CharField(max_length=100, blank=True, null=True)


# Classe para Reserva de horários
class Reserva(models.Model):
    STATUS_CHOICES = [
        ('pendente','Pendente'),
        ('aprovada','Aprovada'),
        ('rejeitada','Rejeitada')
    ]

    laboratorio = models.ForeignKey(
        Laboratorio,
        on_delete=models.CASCADE,
        related_name='reservas'
    )
    professor = models.ForeignKey(
        Professor,
        on_delete=models.CASCADE,
        related_name='reservas'
    )
    data = models.DateField()
    horario = models.ForeignKey(
        HorarioFuncionamento,
        on_delete=models.CASCADE,
        related_name='reservas'
    )
    disciplina = models.CharField(max_length=100, blank=True, null=True)
    turma = models.CharField(max_length=100, blank=True, null=True)
    observacao = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pendente')
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
