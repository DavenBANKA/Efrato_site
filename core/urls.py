from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('blog/', views.blog, name='blog'),
    path('inscription/', views.inscription, name='inscription'),
    path('about/', views.about, name='about'),
]