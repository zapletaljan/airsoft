from django.shortcuts import render, redirect, get_object_or_404
from .models import Akce, Arena

# Funkce pro přidání do oblíbených
def pridat_do_oblibenych(request, akce_id):
    # Inicializace seznamu v session, pokud neexistuje
    if 'oblibene_ids' not in request.session:
        request.session['oblibene_ids'] = []
    
    oblibene_list = request.session['oblibene_ids']
    if akce_id not in oblibene_list:
        oblibene_list.append(akce_id)
        request.session.modified = True
        
    return redirect('index')

# Hlavní stránka
def index(request):
    vsechny_akce = Akce.objects.select_related('id_arena').all().order_by('datum_cas')
    return render(request, 'airsoft/index.html', {'vsechny_akce': vsechny_akce})

# Zobrazení oblíbených (bez kapacity, jen názvy)
def oblibene(request):
    oblibene_ids = request.session.get('oblibene_ids', [])
    oblibene_akce = Akce.objects.filter(id__in=oblibene_ids).select_related('id_arena')
    
    return render(request, 'airsoft/oblibene.html', {'oblibene_akce': oblibene_akce})

# Ostatní prázdné stránky
def historie_akci(request):
    return render(request, 'airsoft/historie.html')

def profil(request):
    return render(request, 'airsoft/profil.html')

def odebrat_z_oblibenych(request, akce_id):
    if 'oblibene_ids' in request.session:
        oblibene_list = request.session['oblibene_ids']
        if akce_id in oblibene_list:
            oblibene_list.remove(akce_id)
            request.session.modified = True
            
    return redirect('oblibene') # Po smazání nás to vrátí zpět na stránku oblíbených