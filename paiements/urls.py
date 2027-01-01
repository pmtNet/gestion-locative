from django.urls import path
from . import views

app_name = 'paiements'

urlpatterns = [
    path('', views.liste_paiements, name='liste'),
    path('ajouter/', views.ajouter_paiement, name='ajouter'),
    path('impayes/', views.liste_impayes, name='impayes'),
    path('recu/<int:paiement_id>/', views.generer_recu_pdf, name='recu_pdf'),
]
