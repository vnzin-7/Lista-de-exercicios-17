# core/urls.py

# Garanta que 're_path' está importado!
from django.urls import re_path
from . import views

urlpatterns = [
    # Rota: /artigo/titulo-do-artigo-v1/
    re_path(r'^artigo/(?P<slug_titulo>[-\w]+)/$', views.artigo, name='artigo'),
]