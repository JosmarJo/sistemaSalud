import os
import django

# Configurar el entorno de Django para ejecutar el script directamente
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sistema_salud.settings')
django.setup()

from salud.models import Logia

def populate():
    print("Iniciando la población de datos para Logias de Venezuela...")
    
    logias_data = [
        {
            "nombre": "Respetable Logia Luz y Verdad",
            "numero": 10,
            "valle": "Caracas",
            "estado": "Distrito Capital"
        },
        {
            "nombre": "Respetable Logia Estrella del Zulia",
            "numero": 35,
            "valle": "Maracaibo",
            "estado": "Zulia"
        },
        {
            "nombre": "Respetable Logia Sol de Carabobo",
            "numero": 15,
            "valle": "Valencia",
            "estado": "Carabobo"
        },
        {
            "nombre": "Respetable Logia Armonía y Fraternidad",
            "numero": 58,
            "valle": "Barquisimeto",
            "estado": "Lara"
        },
        {
            "nombre": "Respetable Logia Unión y Patria",
            "numero": 9,
            "valle": "Ciudad Bolívar",
            "estado": "Bolívar"
        }
    ]

    for data in logias_data:
        logia, created = Logia.objects.get_or_create(
            nombre=data["nombre"],
            numero=data["numero"],
            valle=data["valle"],
            estado=data["estado"]
        )
        if created:
            print(f"Logia creada: {logia}")
        else:
            print(f"Logia ya existía: {logia}")

    print("¡Población de base de datos finalizada exitosamente!")

if __name__ == '__main__':
    populate()
