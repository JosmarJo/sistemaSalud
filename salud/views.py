from django.shortcuts import render, redirect
from django.db.models import Q
from django.contrib import messages
from .models import Paciente, Logia
from .forms import PacienteForm

def paciente_list(request):
    """
    Vista didáctica para listar los pacientes.
    Permite buscar pacientes por nombre, apellido o cédula, y filtrar por Logia.
    """
    query = request.GET.get('q', '')
    logia_id = request.GET.get('logia', '')
    
    pacientes = Paciente.objects.select_related('logia').all()
    
    if query:
        pacientes = pacientes.filter(
            Q(nombres__icontains=query) |
            Q(apellidos__icontains=query) |
            Q(cedula__icontains=query)
        )
    
    if logia_id:
        pacientes = pacientes.filter(logia_id=logia_id)
        
    logias = Logia.objects.all()
    
    context = {
        'pacientes': pacientes,
        'logias': logias,
        'query': query,
        'logia_id': int(logia_id) if logia_id.isdigit() else '',
    }
    return render(request, 'salud/paciente_list.html', context)


def paciente_create(request):
    """
    Vista didáctica para registrar un nuevo paciente.
    Maneja el procesamiento del formulario y las alertas correspondientes.
    """
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            paciente = form.save()
            messages.success(request, f"¡El paciente {paciente.nombres} {paciente.apellidos} fue registrado con éxito!")
            return redirect('paciente_list')
        else:
            messages.error(request, "Por favor corrija los errores en el formulario.")
    else:
        form = PacienteForm()
        
    context = {
        'form': form,
    }
    return render(request, 'salud/paciente_form.html', context)
