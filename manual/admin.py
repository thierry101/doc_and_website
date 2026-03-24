from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin
from .models import Categorie, Article, DocumentAssocie, SettingWebsite, SousCategorie

# Register your models here.

admin.site.register(SettingWebsite)
admin.site.register(SousCategorie)

@admin.register(Article)
class ArticleAdmin(SummernoteModelAdmin): # On hérite de SummernoteModelAdmin
    summernote_fields = ('contenu',) # Le champ à transformer
    list_display = ('titre', 'sous_categorie', 'ordre')
    prepopulated_fields = {'slug': ('titre',)}

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('titre', 'ordre')


class DocumentInline(admin.TabularInline):
    model = DocumentAssocie
    extra = 1
