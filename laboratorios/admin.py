from django.contrib import admin
from django.contrib.auth.hashers import make_password
from .models import Professor, Coordenador, Laboratorio, HorarioFuncionamento, HorarioFixo, Reserva

# ---------------- Usuários ----------------
@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'aprovado')
    list_filter = ('aprovado',)
    search_fields = ('nome', 'email', 'matricula')
    actions = ['aprovar_professores']

    def save_model(self, request, obj, form, change):
        if 'senha' in form.changed_data:
            obj.senha = make_password(obj.senha)
        super().save_model(request, obj, form, change)

    def aprovar_professores(self, request, queryset):
        updated = queryset.update(aprovado=True)
        self.message_user(request, f"{updated} professor(es) aprovados com sucesso!")
    aprovar_professores.short_description = "Aprovar professores selecionados"


@admin.register(Coordenador)
class CoordenadorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'aprovado')
    list_filter = ('aprovado',)
    search_fields = ('nome', 'email', 'matricula')
    actions = ['aprovar_coordenadores']

    def save_model(self, request, obj, form, change):
        if 'senha' in form.changed_data:
            obj.senha = make_password(obj.senha)
        super().save_model(request, obj, form, change)

    def aprovar_coordenadores(self, request, queryset):
        updated = queryset.update(aprovado=True)
        self.message_user(request, f"{updated} coordenador(es) aprovados com sucesso!")
    aprovar_coordenadores.short_description = "Aprovar coordenadores selecionados"


# ---------------- Laboratório ----------------
@admin.register(Laboratorio)
class LaboratorioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'bloco', 'tipo', 'capacidade', 'responsavel')
    list_filter = ('tipo', 'bloco')
    search_fields = ('nome', 'bloco', 'responsavel__nome')


# ---------------- Horário de Funcionamento ----------------
@admin.register(HorarioFuncionamento)
class HorarioFuncionamentoAdmin(admin.ModelAdmin):
    list_display = ('turno', 'periodo', 'hora_inicio', 'hora_fim')
    list_filter = ('turno', 'periodo')
    search_fields = ('turno', 'periodo')


# ---------------- Horário Fixo ----------------
@admin.register(HorarioFixo)
class HorarioFixoAdmin(admin.ModelAdmin):
    list_display = ('laboratorio', 'dia_semana', 'funcionamento', 'disciplina', 'turma')
    list_filter = ('laboratorio', 'dia_semana')
    search_fields = ('laboratorio__nome', 'disciplina', 'turma')


# ---------------- Reserva ----------------
@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('laboratorio', 'professor', 'data', 'horario', 'status')
    list_filter = ('laboratorio', 'professor', 'status')
    search_fields = ('laboratorio__nome', 'professor__nome', 'disciplina', 'turma')
    readonly_fields = ('criado_em', 'atualizado_em')
