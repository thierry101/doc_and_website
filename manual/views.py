from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
import os
from twilio.rest import Client

from manual.models import Article, SousCategorie

# Create your views here.



def home_doc(request):
    intro = get_object_or_404(Article, slug='introduction', est_publie=True)
    context = {'intro':intro}

    return render(request, 'manual/index.html', context)


def home_setting(request):
    parametre = get_object_or_404(Article, slug='parametre', est_publie=True)
    context = {'setting':parametre}

    return render(request, 'manual/index.html', context)

def home_dashboard(request):
    dashboard = get_object_or_404(Article, slug='tableau-de-bord', est_publie=True)
    context = {'dashboard':dashboard}

    return render(request, 'manual/index.html', context)


def home_sub_cat(request, slug):
    sub_categories = SousCategorie.objects.filter(categorie__slug=slug)
    context = {'sub_categories':sub_categories}
    return render(request, 'manual/index.html', context)


def article_detail(request, slug_parent, slug):
    article = get_object_or_404(Article, sous_categorie__key_sub=slug, est_publie=True)
    print("the article is ", article)
    context = {
        'article': article,
    }
    return render(request, 'manual/article_detail.html', context)
    # article = get_object_or_404(Article, slug=slug, est_publie=True)
    # setting = SettingWebsite.objects.all().first()
    # return render(request, 'manual/article_detail.html', {
    #     'article': article,
    #     'setting':setting,
    #     'slug': slug  # Pour marquer le lien comme 'active' dans la sidebar
    # })