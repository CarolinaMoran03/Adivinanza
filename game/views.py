# game/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET
from django.http import JsonResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Max
import random
import json
from .forms import RegistroForm, UserProfileForm
from .models import Category, Word, Score
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required

@never_cache
@login_required(login_url='login')

# ===============================
# VISTAS PÚBLICAS
# ===============================
def register(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('juego')
    else:
        form = RegistroForm()
    return render(request, 'register.html', {'form': form})


# ===============================
# VISTAS PRIVADAS
# ===============================
@never_cache
@login_required(login_url='login')
def index(request):
    pasos = [
        {
            "titulo": "Selecciona una Categoría",
            "titulo_completo": "Paso 1: selecciona una categoría",
            "desc": "Elige tu categoría favorita para comenzar",
            "img": "https://www.androidsis.com/wp-content/uploads/2023/08/Los-mejores-juegos-de-adivinanzas-y-acertijos-para-Android.jpg",
            "color1": "blue", "color2": "blue",
            "texto1": "Comienza tu aventura de adivinanza eligiendo entre diversas categorías..."
        },
        {
            "titulo": "Recibe Pistas",
            "titulo_completo": "Paso 2: Recibe Pistas",
            "desc": "Obtén pistas útiles para guiarte",
            "img": "https://images.unsplash.com/photo-1434030216411-0b793f4b4173",
            "color1": "green", "color2": "green",
            "texto1": "Una vez que hayas seleccionado tu categoría, recibirás pistas..."
        },
        {
            "titulo": "Adivina la Palabra",
            "titulo_completo": "Paso 3: Adivina La Palabra",
            "desc": "Pon a prueba tus habilidades",
            "img": "https://images.unsplash.com/photo-1516534775068-ba3e7458af70",
            "color1": "purple", "color2": "purple",
            "texto1": "Con las pistas en mano, ¡es hora de poner a prueba tus habilidades!"
        },
        {
            "titulo": "Comparte tu Puntuación",
            "titulo_completo": "Paso 4: Comparte tu Puntuación",
            "desc": "Presume tus logros con amigos",
            "img": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f",
            "color1": "orange", "color2": "orange",
            "texto1": "Después de adivinar la palabra, es momento de compartir tus logros..."
        }
    ]
    categories = Category.objects.all()
    return render(request, "index.html", {"categories": categories, "pasos": pasos})

@never_cache
@login_required(login_url='login')
def juego(request):
    categories = Category.objects.all()
    return render(request, 'game.html', {'categories': categories})


@never_cache
@login_required(login_url='login')
def profile_view(request):
    user = request.user
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Tus datos se han actualizado correctamente!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=user)
    return render(request, 'profile.html', {'form': form})


@never_cache
@login_required(login_url='login')
def profile(request):
    return render(request, 'profile.html')


@never_cache
@login_required(login_url='login')
def ranking(request):
    top_scores = Score.objects.values('user__username').annotate(max_points=Max('points')).order_by('-max_points')[:10]
    return render(request, 'ranking.html', {'top_scores': top_scores})


# ===============================
# APIs
# ===============================


def api_get_word(request, category_id):
    cat = get_object_or_404(Category, pk=category_id)
    words = list(cat.words.all().values('id', 'text', 'hint'))
    if not words:
        return JsonResponse({'error': 'No words'}, status=404)
    w = random.choice(words)
    return JsonResponse({'id': w['id'], 'text': w['text'], 'hint': w['hint']})  # ← CAMBIO AQUÍ



def api_save_score(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)
    try:
        payload = json.loads(request.body)
        username = payload.get('username')
        points = int(payload.get('points', 0))
        category_id = payload.get('category_id')
        user = User.objects.get(username=username)
        cat = Category.objects.get(pk=category_id) if category_id else None
        Score.objects.create(user=user, points=points, category=cat)
        return JsonResponse({'status': 'ok'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)



def api_get_word_full(request, word_id):
    try:
        w = Word.objects.get(pk=word_id)
        return JsonResponse({'text': w.text})
    except Word.DoesNotExist:
        return JsonResponse({'error': 'No existe'}, status=404)

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})
