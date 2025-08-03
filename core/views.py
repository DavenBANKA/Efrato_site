from django.shortcuts import render

def accueil(request):
    """Rend la page d'accueil de EPL E.FRA.TO."""
    return render(request, 'core/home.html')

def blog(request):
    """Rend la page du blog (placeholder)."""
    return render(request, 'core/blog.html', {'message': 'Page du blog en construction'})

def inscription(request):
    """Rend la page d'inscription (placeholder)."""
    return render(request, 'core/inscription.html', {'message': 'Page d’inscription en construction'})
def about(request):
    """Rend la page d'inscription (placeholder)."""
    return render(request, 'core/about.html', {'message': 'Page d’about en construction'})