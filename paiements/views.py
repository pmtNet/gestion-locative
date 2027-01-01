
import io
from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from .models import Paiement
from .forms import PaiementForm


def liste_paiements(request):
    paiements = Paiement.objects.all()
    return render(request, 'paiements/liste_paiements.html', {'paiements': paiements})


def ajouter_paiement(request):
    if request.method == 'POST':
        form = PaiementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('paiements:liste')
    else:
        form = PaiementForm()
    return render(request, 'paiements/ajouter_paiement.html', {'form': form})


def liste_impayes(request):
    # On récupère tous les paiements où le restant dû est supérieur à 0
    tous_les_paiements = Paiement.objects.all()
    impayes = [p for p in tous_les_paiements if p.restant_du > 0]
    return render(request, 'paiements/liste_impayes.html', {'impayes': impayes})


def generer_recu_pdf(request, paiement_id):
    paiement = get_object_or_404(Paiement, id=paiement_id)

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    largeur, hauteur = A4

    # En-tête de l'agence (inspiré de ton modèle papier)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, hauteur - 50, "GESTION LOCATIVE - QUITTANCE DE LOYER")

    p.setFont("Helvetica-Bold", 12)
    p.setFillColor(colors.darkred)
    p.drawString(420, hauteur - 50, f"N° {paiement.numero_quittance}")
    p.setFillColor(colors.black)

    # Ligne de séparation
    p.line(50, hauteur - 65, largeur - 50, hauteur - 65)

    # Tableau récapitulatif à gauche (Loyer / Net payé / Restant dû)
    p.rect(50, hauteur - 250, 170, 160)
    p.setFont("Helvetica-Bold", 10)
    p.drawString(60, hauteur - 110, f"Loyer : {paiement.loyer_attendu} FCFA")
    p.drawString(60, hauteur - 140, f"Net payé : {paiement.montant_paye} FCFA")
    p.drawString(60, hauteur - 170, f"Restant dû : {paiement.restant_du} FCFA")
    p.drawString(60, hauteur - 210, f"Mode : {paiement.get_mode_paiement_display()}")

    # Corps de la quittance à droite
    p.setFont("Helvetica", 11)
    p.drawString(240, hauteur - 110, f"Reçu de M./Mme : {paiement.nom_locataire}")
    p.drawString(240, hauteur - 135, f"La somme de : {paiement.montant_paye} francs CFA")
    p.drawString(240, hauteur - 160, f"Locaux situés à : {paiement.adresse_bien}")
    p.drawString(240, hauteur - 185, f"Période du : {paiement.periode_debut.strftime('%d/%m/%Y')} au {paiement.periode_fin.strftime('%d/%m/%Y')}")
    p.drawString(240, hauteur - 210, "Dont quittance sous toutes réserves de droits.")

    # Date et signature en bas à droite
    p.drawString(350, hauteur - 260, f"Fait le : {paiement.date_paiement.strftime('%d/%m/%Y')}")
    p.setFont("Helvetica-Bold", 11)
    p.drawString(350, hauteur - 280, "LA CAISSE / LE BAILLEUR")

    # Note bien en bas
    p.rect(50, hauteur - 360, largeur - 100, 60)
    p.setFont("Helvetica-Bold", 9)
    p.drawString(60, hauteur - 315, "NOTE BIEN :")
    p.setFont("Helvetica", 8)
    p.drawString(60, hauteur - 330, "1 - Un locataire ne peut déménager sans avoir donné congé par écrit dans les délais prescrits.")
    p.drawString(60, hauteur - 345, "2 - Il doit s'acquitter de ses consommations d'eau, d'électricité et de ses loyers dus.")

    p.showPage()
    p.save()

    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename=f"quittance_{paiement.numero_quittance}.pdf")
