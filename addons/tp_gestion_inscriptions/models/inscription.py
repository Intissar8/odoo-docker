from odoo import models, fields

class TpInscription(models.Model):
    """
    Model for Gestion des Inscriptions.
    """
    _name = "tp.inscription"  # Technical name of the model
    _description = "Gestion des Inscriptions"  # Human-readable description

    # Student full name
    etudiant = fields.Char(
        string="Nom de l'étudiant",
        required=True
    )

    # Student email
    email = fields.Char(
        string="Email"
    )

    # Link to project
    projet_id = fields.Many2one(
        'tp.projet',             # model from tp_gestion_projets
        string='Projet',         
        ondelete='set null'      # if project deleted, set to null
    )

    # Date of registration, default is today
    date_inscription = fields.Date(
        string="Date d'inscription",
        default=fields.Date.today
    )

    # Status of registration
    statut = fields.Selection([
        ("en_attente", "En attente"),
        ("acceptee", "Acceptée"),
        ("refusee", "Refusée"),
    ], string="Statut", default="en_attente")
