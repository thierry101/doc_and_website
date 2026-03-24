
from manual.models import Categorie


def documentation_menu(request):
    # On récupère toutes les catégories et on pré-charge les articles
    # pour éviter de faire trop de requêtes SQL (optimisation)
    categories = Categorie.objects.all().order_by('ordre')
    
    return {
        'categories': categories
    }