from django.db import models
from django.utils.text import slugify

# Create your models here.

class Categorie(models.Model):
    titre = models.CharField(max_length=100)
    icone = models.CharField(max_length=50, help_text="Nom de l'icône Bootstrap (ex: bi-people)")
    ordre = models.IntegerField(default=0, help_text="Ordre d'affichage dans la sidebar")
    slug = models.SlugField(blank=True)

    class Meta:
        ordering = ['ordre']
        verbose_name = "Catégorie"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titre
    

class SousCategorie(models.Model):
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)
    titre = models.CharField(max_length=100, null=True)
    icone = models.CharField(max_length=50, help_text="Nom de l'icône Bootstrap")
    key_sub = models.CharField(blank=True)
    description = models.CharField(max_length=255, null=True)    
    ordre = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.key_sub:
            self.key_sub = slugify(self.titre)
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['ordre']

    def __str__(self):
        return self.titre


class Article(models.Model):
    sous_categorie = models.ForeignKey(SousCategorie, on_delete=models.CASCADE, related_name='articles', null=True, blank=True)
    titre = models.CharField(max_length=200)
    slug = models.SlugField(blank=True)
    contenu = models.TextField(help_text="Utilisez du HTML ou du texte brut")
    date_maj = models.DateTimeField(auto_now=True)
    ordre = models.IntegerField(default=0)
    est_publie = models.BooleanField(default=True)

    class Meta:
        ordering = ['ordre']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titre

class DocumentAssocie(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='fichiers')
    fichier = models.FileField(upload_to='docs_crm/')
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom
    

class SettingWebsite(models.Model):
    nom = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='Logos')
