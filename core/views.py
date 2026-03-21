import requests
from django.shortcuts import render, get_object_or_404, redirect
from .models import Liga, Time
from .forms import LigaForm, TimeForm

# ---------- Liga ------------
def liga_list(request):
    ligas = Liga.objects.all()
    form = LigaForm()

    if request.method == 'POST':
        form = LigaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liga_list')
    return render(request, 'core/liga_list.html', {'ligas': ligas, 'form': form})
    

# ---------- Time ------------
def time_list(request):
    times = Time.objects.select_related('liga').all()
    return render (request, 'core/time_list.html', {'times': times})

def time_create(request):
    form = TimeForm()

    if request.method == 'POST':
        form = TimeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('time_list')
    return render(request, 'core/time_form.html', {'form': form, 'titulo': 'Novo Time'})
    
def time_edit(request, pk):
    time = get_object_or_404(Time, pk=pk)
    form = TimeForm(instance=time)

    if request.method == 'POST':
        form = TimeForm(request.POST, instance=time)
        if form.is_valid():
            form.save()
            return redirect('time_list')
    return render(request, 'core/time_form.html', {'form': form, 'titulo': 'Editar Time'})

def time_delete(request, pk):
    time = get_object_or_404(Time, pk=pk)

    if request.method == 'POST':
        time.delete()
        return redirect('time_list')
    return render(request, 'core/time_confirm_delete.html', {'time': time})

# ---------- API ------------
def team_detail(request, pk):
    time = get_object_or_404(Time, pk=pk)
    escudo = None
    estadio = None
    capacidade = None
    uniforme = None
    founded_year = None
    instagram = None
    cidade_confirmada = None

    try:
        url = f'https://www.thesportsdb.com/api/v1/json/3/searchteams.php?t={time.name}'
        response = requests.get(url, timeout=5)
        data = response.json()
        if data.get('teams'):
            team = data['teams'][0]
            escudo = team.get('strBadge')
            estadio = team.get('strStadium')
            capacidade = team.get('intStadiumCapacity')
            uniforme = team.get('strEquipment')
            founded_year = team.get('intFormedYear')
            instagram = team.get('strInstagram')
            location = team.get('strLocation', '')
            if time.city.lower() in location.lower():
                cidade_confirmada = True
            else:
                cidade_confirmada = False
    except Exception:
        pass

    return render(request, 'core/team_detail.html', {
        'time': time,
        'escudo': escudo,
        'estadio': estadio,
        'capacidade': capacidade,
        'uniforme': uniforme,
        'founded_year': founded_year,
        'instagram': instagram,
        'cidade_confirmada': cidade_confirmada
    })