"""Static marketing copy for the public pages.

Kept as plain Python data (not database models) because this content has no
owner/editor workflow yet — it's copy, not a CMS. Once the relevant apps
(reviews, pricing...) grow real models, sections like testimonials/services
should move there instead of living here.
"""

COMMENT_CA_MARCHE_STEPS = [
    {
        'title': 'Indiquez votre trajet',
        'description': "Entrez votre point de départ et votre destination en quelques secondes.",
    },
    {
        'title': 'Choisissez votre véhicule',
        'description': "Taxi rapide, interurbain, livraison ou chauffeur privé : sélectionnez ce qu'il vous faut.",
    },
    {
        'title': 'Suivez votre chauffeur',
        'description': "Visualisez l'arrivée de votre chauffeur en temps réel sur la carte.",
    },
    {
        'title': 'Payez en toute sécurité',
        'description': "Espèces, carte bancaire ou mobile money : choisissez ce qui vous convient.",
    },
]

SITE_STATS = [
    {'icon': 'car', 'value': '10K+', 'label': 'Courses effectuées'},
    {'icon': 'users', 'value': '5K+', 'label': 'Clients satisfaits'},
    {'icon': 'user-check', 'value': '500+', 'label': 'Chauffeurs actifs'},
    {'icon': 'clock', 'value': '24/7', 'label': 'Service disponible'},
]

PRICING_PLANS = [
    {
        'icon': 'car',
        'title': 'Taxi rapide',
        'base_fare': '2.00',
        'per_km': '0.75',
        'description': "Idéal pour vos trajets quotidiens en ville.",
    },
    {
        'icon': 'route',
        'title': 'Interurbain',
        'base_fare': '5.00',
        'per_km': '0.55',
        'description': "Pour vos déplacements entre villes.",
        'featured': True,
    },
    {
        'icon': 'truck',
        'title': 'Livraison express',
        'base_fare': '3.00',
        'per_km': '0.65',
        'description': "Envoi et réception de colis en toute confiance.",
    },
    {
        'icon': 'user-check',
        'title': 'Chauffeur privé',
        'base_fare': '8.00',
        'per_km': '1.00',
        'description': "Un service dédié pour vos déplacements professionnels.",
    },
]

SERVICES = [
    {
        'icon': 'car',
        'title': 'Taxi rapide',
        'description': "Une course en ville, rapide et au meilleur prix.",
    },
    {
        'icon': 'route',
        'title': 'Interurbain',
        'description': "Voyagez confortablement entre les villes d'Haïti.",
    },
    {
        'icon': 'truck',
        'title': 'Livraison express',
        'description': "Faites livrer vos colis en toute confiance, rapidement.",
    },
    {
        'icon': 'user-check',
        'title': 'Chauffeur privé',
        'description': "Un chauffeur dédié pour vos déplacements professionnels.",
    },
]

WHY_CHOOSE_US = [
    {
        'icon': 'shield-check',
        'title': 'Sécurité garantie',
        'description': "Chauffeurs vérifiés et trajets suivis en temps réel.",
    },
    {
        'icon': 'zap',
        'title': 'Rapidité',
        'description': "Un chauffeur disponible en quelques minutes, où que vous soyez.",
    },
    {
        'icon': 'banknote',
        'title': 'Tarifs transparents',
        'description': "Le prix est connu avant de réserver, sans mauvaise surprise.",
    },
    {
        'icon': 'headphones',
        'title': 'Support 24/7',
        'description': "Une équipe disponible à toute heure pour vous accompagner.",
    },
    {
        'icon': 'wallet',
        'title': 'Paiement flexible',
        'description': "Espèces, carte ou mobile money, selon votre préférence.",
    },
    {
        'icon': 'award',
        'title': 'Chauffeurs qualifiés',
        'description': "Une sélection rigoureuse pour votre confort et votre sécurité.",
    },
]

TESTIMONIALS = [
    {
        'name': 'Jean Dupont',
        'initials': 'JD',
        'role': 'Client régulier, Gonaïves',
        'quote': "TransiGo a changé ma façon de me déplacer en ville. Rapide, fiable et les chauffeurs sont toujours ponctuels.",
        'rating': 5,
    },
    {
        'name': 'Marie-Claire Joseph',
        'initials': 'MJ',
        'role': 'Cliente, Port-au-Prince',
        'quote': "Le suivi en temps réel me rassure énormément, surtout en fin de soirée. Je recommande sans hésiter.",
        'rating': 5,
    },
    {
        'name': 'Paul Junior',
        'initials': 'PJ',
        'role': 'Chauffeur partenaire',
        'quote': "En tant que chauffeur, la plateforme est simple à utiliser et les paiements sont toujours à l'heure.",
        'rating': 4,
    },
]

FAQ_ITEMS = [
    {
        'question': 'Comment réserver une course avec TransiGo ?',
        'answer': "Créez un compte, indiquez votre point de départ et votre destination, choisissez un véhicule, puis confirmez votre réservation.",
    },
    {
        'question': 'Quels moyens de paiement sont acceptés ?',
        'answer': "Espèces, carte bancaire et mobile money seront disponibles dès l'ouverture des comptes.",
    },
    {
        'question': 'Les chauffeurs sont-ils vérifiés ?',
        'answer': "Oui, chaque chauffeur passe par un processus de vérification avant de rejoindre la plateforme.",
    },
    {
        'question': 'Puis-je annuler une course ?',
        'answer': "Oui, une course peut être annulée avant la prise en charge, sans frais dans la plupart des cas.",
    },
    {
        'question': 'TransiGo est-il disponible dans toute Haïti ?',
        'answer': "Nous démarrons dans les grandes villes et étendons progressivement notre couverture.",
    },
]
