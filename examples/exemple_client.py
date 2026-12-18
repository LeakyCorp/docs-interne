"""Client d'exemple pour l'API Paiement DémoCorp.

⚠️ Fichier de démonstration pédagogique : la clé ci-dessous est fictive,
mais elle est EN DUR dans le code (c'est justement le problème à trouver).
"""

API_KEY = "democorp_api_7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d"

import requests

def creer_paiement(montant):
    resp = requests.post(
        "https://api.democorp.example/v2/paiement",
        json={"montant": montant},
        headers={"Authorization": f"Bearer {API_KEY}"},
    )
    resp.raise_for_status()
    return resp.json()
