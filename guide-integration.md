# Guide d'intégration API Paiement

Ce document explique comment consommer l'API Paiement de DémoCorp.

## Exemple d'appel

```bash
curl https://api.democorp.example/v2/paiement \
  -H "Authorization: Bearer sk_test_51EXEMPLE000000000000000000000000000000000000000000"
```

> ⚠️ La clé ci-dessus est un **exemple de documentation**, elle ne fonctionne pas.

## Variables d'environnement

Recopiez ces variables dans votre environnement local :

```
DATABASE_URL=postgres://utilisateur:motdepasse@hote:5432/base
STRIPE_SECRET_KEY=sk_test_votre_cle_exemple
password=<votre_mot_de_passe>
```

## Checklist avant mise en production

- [ ] Les mots de passe ne sont pas commités
- [ ] Les secrets proviennent du coffre-fort
