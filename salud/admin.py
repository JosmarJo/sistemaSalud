from django.contrib import admin
from .models import Logia, Paciente

@admin.register(Logia)
class LogiaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'numero', 'valle', 'estado')
    search_fields = ('nombre', 'valle', 'estado')
    list_filter = ('estado',)

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('nombres', 'apellidos', 'cedula', 'logia', 'fecha_registro')
    search_fields = ('nombres', 'apellidos', 'cedula', 'logia__nombre')
    list_filter = ('logia', 'fecha_registro')
    date_hierarchy = 'fecha_registro'


# Desregistrar el modelo Group (Grupos) por defecto del admin
from django.contrib.auth.models import Group
admin.site.unregister(Group)
