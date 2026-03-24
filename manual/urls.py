from django.urls import path

from manual.views import article_detail, home_dashboard, home_doc, home_setting, home_sub_cat

urlpatterns = [
    path('introduction', home_doc, name='home_doc'),
    path('parametre', home_setting, name='home_setting'),
    path('tableau-de-bord', home_dashboard, name='home_dashboard'),
    path('<slug>', home_sub_cat, name='home_sub_cat'),
    path('<slug_parent>/<slug>', article_detail, name='article_detail'),
]

app_name="doc_home"
