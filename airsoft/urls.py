from django.contrib import admin
from django.urls import path
from projekt import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('domu/', views.index, name='index'),
    path('historie_akci/', views.historie_akci, name='historie_akci'),
    path('oblibene/', views.oblibene, name='oblibene'),
    path('profil/', views.profil, name='profil'),
    path('oblibene/pridat/<int:akce_id>/', views.pridat_do_oblibenych, name='pridat_do_oblibenych'),
    path('oblibene/odebrat/<int:akce_id>/', views.odebrat_z_oblibenych, name='odebrat_z_oblibenych'),
]