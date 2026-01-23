// =============================================
// CONFIGURATION DU SITE - MODIFIEZ ICI
// =============================================

const CONFIG = {

    // ---- INFORMATIONS DU CLUB ----
    nomClub: "JJB CLUB",
    slogan: "L'art de la souplessse",
    description: "Rejoignez notre club et découvrez le Jiu-Jitsu Brésilien",

    // ---- COORDONNÉES ----
    contact: {
        adresse: "Salle des sports<br>123 Rue Example<br>75000 Paris",
        email: "contact@jjbclub.fr",
        telephone: "06 XX XX XX XX",
        facebook: "https://facebook.com/votre-page",
        instagram: "https://instagram.com/votre-compte"
    },

    // ---- HORAIRES DES COURS ----
    // Types de niveau: "all" (tous niveaux), "advanced" (avancé), "kids" (enfants)
    horaires: [
        {
            jour: "Lundi",
            cours: "Fondamentaux",
            horaire: "19h00 - 20h30",
            niveau: "all",
            niveauTexte: "Tous niveau"
        },
        {
            jour: "Mercredi",
            cours: "Technique",
            horaire: "19h00 - 20h30",
            niveau: "all",
            niveauTexte: "Tous niveaux"
        },
        {
            jour: "Mercredi",
            cours: "Sparring",
            horaire: "20h30 - 21h30",
            niveau: "advanced",
            niveauTexte: "Avancé"
        },
        {
            jour: "Vendredi",
            cours: "Open Mat",
            horaire: "19h00 - 21h00",
            niveau: "all",
            niveauTexte: "Tous niveaux"
        },
        {
            jour: "Samedi",
            cours: "Cours Enfants",
            horaire: "10h00 - 11h00",
            niveau: "kids",
            niveauTexte: "6-12 ans"
        }
    ],

    // ---- TARIFS ----
    tarifs: [
        {
            nom: "Découverte",
            prix: "0",
            periode: "Premier cours",
            populaire: false,
            avantages: [
                "1 cours d'essai offert",
                "Prêt de kimono",
                "Sans engagement"
            ]
        },
        {
            nom: "Annuel",
            prix: "45",
            periode: "par mois",
            populaire: true,  // Mettre true pour le tarif recommandé
            avantages: [
                "Accès illimité aux cours",
                "Open mat inclus",
                "Licence FFJDA incluse",
                "Paiement en 1x, 3x ou 10x"
            ]
        },
        {
            nom: "Trimestriel",
            prix: "55",
            periode: "par mois",
            populaire: false,
            avantages: [
                "Accès illimité aux cours",
                "Open mat inclus",
                "Sans engagement long"
            ]
        }
    ],

    // ---- PRÉSENTATION DU JJB ----
    presentation: [
        {
            icone: "🥋",
            titre: "Art Martial Complet",
            texte: "Le JJB est un art martial au sol qui privilégie la technique sur la force. Accessible à tous, il permet de maîtriser un adversaire plus grand et plus fort."
        },
        {
            icone: "💪",
            titre: "Condition Physique",
            texte: "Améliorez votre cardio, votre souplesse et votre force fonctionnelle. Le JJB sollicite l'ensemble du corps de manière harmonieuse."
        },
        {
            icone: "🧠",
            titre: "Mental & Stratégie",
            texte: "Surnommé \"les échecs humains\", le JJB développe la réflexion tactique, la patience et la gestion du stress."
        },
        {
            icone: "🤝",
            titre: "Communauté",
            texte: "Intégrez une famille de passionnés bienveillants. L'entraide et le respect sont au cœur de notre pratique."
        }
    ]
};
