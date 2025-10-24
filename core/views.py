# core/views.py

from django.http import HttpResponse

def artigo(request, slug_titulo):
    """
    Recebe o slug do artigo (com letras, números, hífens e underscores)
    e exibe o título.
    """
    
    mensagem = f"Título do Artigo (Slug): {slug_titulo}"
    
    # Em uma aplicação real, este slug seria usado para buscar 
    # o conteúdo completo do artigo no banco de dados.
    return HttpResponse(f"<h1>{mensagem}</h1>")