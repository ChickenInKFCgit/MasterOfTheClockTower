roles_data = {
    "Diablotin": {"Camp": "Démon", "Info": False, "Action": "Action de Nuit", "Tour de Passage": -50, "Requete joueur": 1},

    "Baron": {"Camp": "Sbire", "Info": False, "Action": "Action Passive", "Tour de Passage": None, "Requete joueur": 0},
    "Empoisonneur": {"Camp": "Sbire", "Info": False, "Action": "Action de Nuit", "Tour de Passage": -75, "Requete joueur": 1},
    "Espion": {"Camp": "Sbire", "Info": True, "Action": "Action de Nuit", "Tour de Passage": 11, "Requete joueur": 1},
    "Politicien": {"Camp": "Sbire", "Info": False, "Action": "Action de Nuit", "Tour de Passage": -30, "Requete joueur": 1},
    "Femme Écarlate": {"Camp": "Sbire", "Info": False, "Action": "Action Passive", "Tour de Passage": None, "Requete joueur": 0},

    "Archiviste": {"Camp": "Citadin", "Info": True, "Action": "Action en début de partie", "Tour de Passage": 4, "Requete joueur": 0},
    "Mort-Vivant": {"Camp": "Citadin", "Info": True, "Action": "Action Passive", "Tour de Passage": 10, "Requete joueur": 1},
    "Horloger": {"Camp": "Citadin", "Info": True, "Action": "Action en début de partie", "Tour de Passage": 4, "Requete joueur": 0},
    "Cuistot": {"Camp": "Citadin", "Info": True, "Action": "Action en début de partie", "Tour de Passage": 4, "Requete joueur": 0},
    "Empathe": {"Camp": "Citadin", "Info": True, "Action": "Action de Nuit", "Tour de Passage": 7, "Requete joueur": 0},
    "Détective": {"Camp": "Citadin", "Info": True, "Action": "Action en début de partie", "Tour de Passage": 0, "Requete joueur": 0},
    "Fossoyeur": {"Camp": "Citadin", "Info": True, "Action": "Action de Nuit", "Tour de Passage": 0, "Requete joueur": 0},
    "Lavandière": {"Camp": "Citadin", "Info": True, "Action": "Action en début de partie", "Tour de Passage": 4, "Requete joueur": 0},
    "Moine": {"Camp": "Citadin", "Info": False, "Action": "Action de Nuit", "Tour de Passage": -55, "Requete joueur": 1},
    "Pourfendeur": {"Camp": "Citadin", "Info": False, "Action": "Action de Conseil", "Tour de Passage": None, "Requete joueur": 0},
    "Chevalier": {"Camp": "Citadin", "Info": False, "Action": "Action Passive", "Tour de Passage": None, "Requete joueur": 0},
    "Trappeur": {"Camp": "Citadin", "Info": True, "Action": "Action de Nuit", "Tour de Passage": -40, "Requete joueur": 1},
    "Vierge": {"Camp": "Citadin", "Info": False, "Action": "Action Passive", "Tour de Passage": None, "Requete joueur": 0},
    "Voyante": {"Camp": "Citadin", "Info": True, "Action": "Action de Nuit", "Tour de Passage": 3, "Requete joueur": 2},

    "Ivrogne": {"Camp": "Étranger", "Info": False, "Action": "Action Passive", "Tour de Passage": 100, "Requete joueur": 0},
    "Majordome": {"Camp": "Étranger", "Info": False, "Action": "Action de Nuit", "Tour de Passage": 100, "Requete joueur": 1},
    "Reclus": {"Camp": "Étranger", "Info": False, "Action": "Action Passive", "Tour de Passage": None, "Requete joueur": 0},
    "Prophète": {"Camp": "Étranger", "Info": False, "Action": "Action Passive", "Tour de Passage": None, "Requete joueur": 0}
}

documentation_roles = {
    'Diablotin': "Le Diablotin est le chef des Démons. Chaque nuit, il choisit un joueur à tuer (ou lui-même, ce qui transfère ses pouvoirs à un Sbire). Il connaît les rôles de ses alliés et trois rôles absents de la partie. Si le Diablotin meurt, les Citadins gagnent. S'il se cible lui-même, un Sbire aléatoire (priorité à la Femme Écarlate) devient le nouveau Diablotin.",

    'Baron': "Si le Baron est en jeu, deux rôles Étrangers supplémentaires sont ajoutés. Il apparaît comme un rôle d'Étranger aléatoire.",

    'Empoisonneur': "Chaque nuit, il empoisonne un joueur. Jusqu'à la nuit suivante, ce joueur peut recevoir des informations erronées et/ou voir ses pouvoirs inefficaces, sans le savoir.",

    'Sorcière': "Chaque nuit, elle maudit un joueur. Son vote comptera négativement lors du conseil suivant.",

    'Espion': "La première nuit, il apprend tous les rôles en jeu. Chaque nuit, il peut connaître le rôle exact d'un joueur.",

    'Politicien': "Chaque nuit, il désigne un joueur. Tous les pouvoirs le ciblant sont redirigés vers ce joueur.",

    'Femme Écarlate': "Si au moins cinq joueurs sont en vie lorsque le Diablotin meurt, elle devient le nouveau Diablotin.",

    'Archiviste': "La première nuit, deux joueurs et un rôle Étranger sont indiqués. L'un des deux possède ce rôle.",

    'Mort-Vivant': "S'il meurt, il se réveille la nuit suivante pour choisir un joueur dont il apprend le rôle (même mort).",

    'Horloger': "Au début de la partie, il connaît la distance en sièges entre le Diablotin et l'un de ses Sbires.",

    'Cuistot': "La première nuit, il apprend le nombre de paires de Démons adjacents. Trois Démons d'affilée comptent comme deux paires. Il peut redemander cette information une fois dans la partie.",

    'Empathe': "Chaque nuit, il apprend le nombre de Démons adjacents (0, 1 ou 2). Les morts ne comptent pas.",

    'Détective': "La première nuit, deux joueurs et un rôle de Sbire sont indiqués. L'un des deux possède ce rôle.",

    'Fossoyeur': "Chaque nuit, il apprend le rôle du joueur exécuté. Si c'était l'Ivrogne, il voit 'Ivrogne'.",

    'Lavandière': "La première nuit, deux joueurs et un rôle Citadin sont indiqués. L'un des deux possède ce rôle.",

    'Moine': "Chaque nuit, il protège un joueur (autre que lui-même) de la mort par le Diablotin. Peut cibler plusieurs fois le même joueur.",

    'Pourfendeur': "Une fois par partie, de jour, il désigne une cible publiquement. Si c'est le Diablotin, il meurt.",

    'Chevalier': "Il ne peut pas mourir du Diablotin la nuit.",

    'Trappeur': "Chaque nuit, il pose un piège. La nuit suivante, il sait s'il a été déclenché. Il se déclenche si une action de nuit vise la cible.",

    'Vierge': "Si elle est nommée au vote par un Citadin, ce joueur est immédiatement exécuté et le conseil s'arrête. Une seule fois.",

    'Voyante': "Chaque nuit, elle choisit deux joueurs et apprend si le Diablotin est parmi eux. Un Citadin (le 'Leurre') apparaît toujours comme Diablotin pour elle. Elle peut se cibler ou cibler des morts.",

    'Ivrogne': "Il pense être un Citadin mais ses pouvoirs ne fonctionnent pas. Ses informations sont aléatoires. Il apparaît comme son faux rôle (sauf pour Archiviste et Fossoyeur).",

    'Majordome': "Chaque nuit, il choisit un Maître. Le vote de ce dernier compte double lors du conseil suivant.",

    'Reclus': "Il peut apparaître comme n'importe quel camp, y compris Démon, pour les rôles à information.",

    'Prophète': "S'il est exécuté, les Citadins perdent immédiatement."
}

#indice+1 = n° du joueur
coordonnees_chambre = [
	('-42.5','29','-5.5'), #1
	('-53.5','19','-69.5'), #2
	('-30.5','25','-137.5'), #3
	('36.5','25','-143.5'), #4
	('100.5','25','-44.5'), #5
	('110.5','32','23.5'), #6   
	('64.5','38','86.5'), #7    
	('162.5','63','-82.5'), #8   
	('-153.5','45','-10.5'), #9
	('-162.5','47','-108.5'), #10   
]