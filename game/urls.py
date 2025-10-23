from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Login en la raíz
    path('', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    

    # Página después del login
    path('index/', views.index, name='index'),

    # Registro de usuarios
    path('registro/', views.register, name='register'),

    # Logout (redirige al login automáticamente)
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),

    # Vistas protegidas
    path('juego/', views.juego, name='juego'),
    path('ranking/', views.ranking, name='ranking'),
    path('profile/', views.profile_view, name='profile'),

    # Endpoints API
    path('api/get-word/<int:category_id>/', views.api_get_word, name='api_get_word'),
    path('api/save-score/', views.api_save_score, name='api_save_score'),
    path('api/get-word-full/<int:word_id>/', views.api_get_word_full, name='api_get_word_full'),
    
    
]
