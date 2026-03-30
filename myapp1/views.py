from sqlite3 import IntegrityError
from urllib import request

from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

from .forms import CreateVolleyPlayerForm, DeleteVolleyPlayerForm, ReadVolleyPlayerForm, UpdateVolleyPlayerForm
from .models import VolleyPlayer
def index(request):
	return render(request,'index.html')

def add_player(request):
    message = ""
    if request.method == 'POST':
        form = CreateVolleyPlayerForm(request.POST)
        if form.is_valid():
            try:
                playerform = form.cleaned_data
                player_id = playerform['player_id']
                name = playerform['name']
                family_name = playerform['family_name']
                father_name = playerform['father_name']
                mother_name = playerform['mother_name']
                birthday = playerform['birthday']
                date_joined = playerform['date_joined']
                position = playerform['position']
                salary = playerform['salary']
                contact_person = playerform['contact_person']
                phone_number = playerform['phone_number']
                email = playerform['email']

                VolleyPlayer.objects.create(
                    player_id=player_id,
                    name=name,
                    family_name=family_name,
                    father_name=father_name,
                    mother_name=mother_name,
                    birthday=birthday,
                    date_joined=date_joined,
                    position=position,
                    salary=salary,
                    contact_person=contact_person,
                    phone_number=phone_number,
                    email=email
                )
                message = "Player added successfully."
            except IntegrityError:
                form.add_error('player_id', 'Player ID already exists.')
    else:
        form = CreateVolleyPlayerForm()

    S = VolleyPlayer.objects.all()
    return render(request, 'add_player.html', {
        'form': form,
        'S': S,
        'message': message,
    })

def read_player(request):
    message=""
    if request.method == 'POST':
        form = ReadVolleyPlayerForm(request.POST)
        if form.is_valid():
            playerform = form.cleaned_data
            player_id = playerform['player_id']

            if player_id:
                try:
                     A=VolleyPlayer.objects.get(player_id=player_id)
                except VolleyPlayer.DoesNotExist:
                    A = None
                    form.add_error('player_id', 'Player ID does not exist.')
    else:
        form = ReadVolleyPlayerForm()

    S = VolleyPlayer.objects.all()
    return render(request, 'read_player.html', {'form': form, 'S': S, 'A': A if 'A' in locals() else None, 'message': message})

def update_player(request):
    player = None
    form = None
    messageerror=""
    message=""
    if request.method == 'POST':
        if 'load' in request.POST:
            player_id = request.POST.get('player_id')

            try:
                player = VolleyPlayer.objects.get(player_id=player_id)
                form = UpdateVolleyPlayerForm(instance=player)
            except:
                messageerror="Player not found."
        elif 'update' in request.POST:
            player_id = request.POST.get('player_id')
            try:
                player = VolleyPlayer.objects.get(player_id=player_id)

                form = UpdateVolleyPlayerForm(request.POST, instance=player)
                if form.is_valid():
                    form.save()
                    message = "Player updated successfully."
                    return render(request, 'update_player.html', {
                        'form': form,
                        'message': message
                    })
            except:
                messageerror="Player not found."
    return render(request, 'update_player.html', {
        'form': form,
        'player': player,
        'message': message,
        'messageerror': messageerror
    })

def delete_player(request):
    message=""
    if request.method == 'POST':
        form = DeleteVolleyPlayerForm(request.POST)
        if form.is_valid():
            try:
                playerform = form.cleaned_data
                player_id = playerform['player_id']    
                player = VolleyPlayer.objects.get(player_id=player_id)
                player.delete()
                message = "Player deleted successfully."
            except VolleyPlayer.DoesNotExist:
                form.add_error('player_id', 'Player ID does not exist.')
    else:
        form = DeleteVolleyPlayerForm()

    S = VolleyPlayer.objects.all()
    return render(request, 'delete_player.html', {'form': form, 'S': S, 'message': message})