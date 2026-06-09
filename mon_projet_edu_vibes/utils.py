def get_quiz_questions():
    """Retourne la banque de questions classée par thème et niveau."""
    return {
        "science": {
            "facile": [
                {"q": "Quelle planète est appelée la planète rouge ?", "options": ["Terre", "Mars", "Jupiter", "Vénus"], "answer": "Mars"},
                {"q": "L'eau bout à combien de degrés Celsius ?", "options": ["50°C", "90°C", "100°C", "120°C"], "answer": "100°C"},
                {"q": "Quel organe pompe le sang dans le corps humain ?", "options": ["Le poumon", "Le foie", "Le cerveau", "Le cœur"], "answer": "Le cœur"},
                {"q": "Quel animal est connu comme le roi de la savane ?", "options": ["Tigre", "Lion", "Éléphant", "Guépard"], "answer": "Lion"},
                {"q": "Combien de pattes ont les araignées ?", "options": ["6", "8", "10", "12"], "answer": "8"},
                {"q": "Quelle est la source principale d'énergie de la Terre ?", "options": ["La Lune", "Le Soleil", "Le vent", "Le feu"], "answer": "Le Soleil"},
                {"q": "Quel gaz expirons-nous principalement ?", "options": ["Oxygène", "Azote", "Dioxyde de carbone", "Hydrogène"], "answer": "Dioxyde de carbone"},
                {"q": "Quelle est la couleur de la chlorophylle ?", "options": ["Rouge", "Bleu", "Jaune", "Vert"], "answer": "Vert"},
                {"q": "Quel est le plus grand mammifère du monde ?", "options": ["L'éléphant", "La baleine bleue", "Le requin blanc", "La girafe"], "answer": "La baleine bleue"},
                {"q": "Quelle science étudie les astres et l'univers ?", "options": ["La géologie", "L'astronomie", "La biologie", "La physique"], "answer": "L'astronomie"}
            ],
            "moyen": [
                {"q": "Quel est le symbole chimique de l'eau ?", "options": ["CO2", "H2O", "O2", "NaCl"], "answer": "H2O"},
                {"q": "Quelle force nous retient au sol ?", "options": ["La friction", "La gravité", "Le magnétisme", "La vitesse"], "answer": "La gravité"},
                {"q": "Combien de temps la Terre met-elle pour faire le tour du Soleil ?", "options": ["24 heures", "30 jours", "365 jours", "10 ans"], "answer": "365 jours"},
                {"q": "Quel est le métal le plus abondant dans la croûte terrestre ?", "options": ["Fer", "Or", "Aluminium", "Cuivre"], "answer": "Aluminium"},
                {"q": "Quelle est la vitesse de la lumière (environ) ?", "options": ["300 000 km/s", "150 000 km/s", "3 000 km/s", "1 000 km/s"], "answer": "300 000 km/s"},
                {"q": "Quel est l'état de l'eau en dessous de 0°C ?", "options": ["Gaz", "Liquide", "Solide", "Plasma"], "answer": "Solide"},
                {"q": "Quelle partie de la cellule contient l'ADN ?", "options": ["Le noyau", "Le cytoplasme", "La membrane", "Le ribosome"], "answer": "Le noyau"},
                {"q": "Quelle est la principale substance qui compose les os ?", "options": ["Fer", "Calcium", "Zinc", "Potassium"], "answer": "Calcium"},
                {"q": "Quel scientifique a découvert la pénicilline ?", "options": ["Albert Einstein", "Louis Pasteur", "Alexander Fleming", "Marie Curie"], "answer": "Alexander Fleming"},
                {"q": "Quelle est la couche externe de la Terre ?", "options": ["Le noyau", "Le manteau", "La croûte terrestre", "L'atmosphère"], "answer": "La croûte terrestre"}
            ],
            "difficile": [
                {"q": "Quel est le symbole chimique de l'Or ?", "options": ["Ag", "Au", "Fe", "Pb"], "answer": "Au"},
                {"q": "Quelle est la formule de la théorie de la relativité d'Einstein ?", "options": ["F=ma", "E=mc²", "PV=nRT", "A=pi*r²"], "answer": "E=mc²"},
                {"q": "Quel gaz est le plus abondant dans l'atmosphère terrestre ?", "options": ["Oxygène", "Dioxyde de carbone", "Azote (Nitrogène)", "Argon"], "answer": "Azote (Nitrogène)"},
                {"q": "Quel est l'élément le plus léger du tableau périodique ?", "options": ["Hélium", "Hydrogène", "Lithium", "Oxygène"], "answer": "Hydrogène"},
                {"q": "Qui a formulé les lois du mouvement et de la gravitation universelle ?", "options": ["Galilée", "Isaac Newton", "Nikola Tesla", "René Descartes"], "answer": "Isaac Newton"},
                {"q": "Quelle est la plus petite unité du vivant ?", "options": ["L'atome", "La molécule", "La cellule", "L'organe"], "answer": "La cellule"},
                {"q": "Quelle planète possède le plus grand nombre de lunes ?", "options": ["Mars", "Saturne", "Jupiter", "Neptune"], "answer": "Saturne"},
                {"q": "Quelle est la température du zéro absolu ?", "options": ["0°C", "-100°C", "-273,15°C", "-459°C"], "answer": "-273,15°C"},
                {"q": "Quel acide trouve-t-on principalement dans l'estomac humain ?", "options": ["Acide sulfurique", "Acide chlorhydrique", "Acide nitrique", "Acide acétique"], "answer": "Acide chlorhydrique"},
                {"q": "Quel type de rayonnement est bloqué par la couche d'ozone ?", "options": ["Infrarouge", "Ultraviolet (UV)", "Rayons X", "Micro-ondes"], "answer": "Ultraviolet (UV)"}
            ]
        }
    }
