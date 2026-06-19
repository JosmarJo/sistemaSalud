from django.db import models

class Logia(models.Model):
    nombre = models.CharField(max_length=150, verbose_name="Nombre de la Logia")
    numero = models.PositiveIntegerField(verbose_name="Número de Logia", help_text="Ejemplo: 42")
    valle = models.CharField(max_length=100, verbose_name="Valle (Ciudad)", help_text="Ciudad o sede de la logia")
    estado = models.CharField(max_length=100, verbose_name="Estado", help_text="Estado de Venezuela")

    class Meta:
        verbose_name = "Logia"
        verbose_name_plural = "Logias"
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} N° {self.numero} ({self.valle})"


class Paciente(models.Model):
    nombres = models.CharField(max_length=100, verbose_name="Nombres")
    apellidos = models.CharField(max_length=100, verbose_name="Apellidos")
    cedula = models.CharField(max_length=15, unique=True, verbose_name="Cédula de Identidad")
    logia = models.ForeignKey(
        Logia, 
        on_delete=models.PROTECT, 
        related_name="pacientes", 
        verbose_name="Logia de origen"
    )
    caso_salud = models.TextField(
        verbose_name="Caso de Salud", 
        help_text="Motivo de la atención, descripción del caso o historial médico del paciente."
    )
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"
        ordering = ['-fecha_registro']

    def __str__(self):
        return f"{self.nombres} {self.apellidos} - V-{self.cedula}"
