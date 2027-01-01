from django.db import models
from django.utils import timezone


class Paiement(models.Model):
    MODES_PAIEMENT = [
        ('wave', 'Wave'),
        ('orange_money', 'Orange Money'),
        ('especes', 'Espèces'),
        ('virement', 'Virement bancaire'),
        ('cheque', 'Chèque'),
    ]

    # Lien vers le contrat de Moussa (on l'activera dès qu'il aura fini sa partie)
    # bail = models.ForeignKey('baux.Bail', on_delete=models.CASCADE, related_name='paiements')

    # Infos temporaires pour tester ton reçu PDF dès maintenant (avant le lien avec Moussa)
    nom_locataire = models.CharField(max_length=150, verbose_name="Reçu de M./Mme")
    adresse_bien = models.CharField(max_length=200, verbose_name="Immeuble / Situé à")

    # Détails de la quittance (comme sur ton modèle papier)
    numero_quittance = models.CharField(max_length=30, unique=True, verbose_name="N° Quittance")
    periode_debut = models.DateField(verbose_name="Période commençant le")
    periode_fin = models.DateField(verbose_name="et finissant le")

    loyer_attendu = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Loyer (FCFA)")
    montant_paye = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Net payé (FCFA)")
    mode_paiement = models.CharField(max_length=20, choices=MODES_PAIEMENT, default='wave', verbose_name="Mode de paiement")
    date_paiement = models.DateField(default=timezone.now, verbose_name="Date de paiement")

    class Meta:
        ordering = ['-date_paiement']

    @property
    def restant_du(self):
        # Calcule automatiquement s'il reste un impayé sur ce mois
        reste = self.loyer_attendu - self.montant_paye
        return reste if reste > 0 else 0

    def __str__(self):
        return f"Quittance N° {self.numero_quittance} - {self.nom_locataire}"

# Create your models here.
