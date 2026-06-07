#Relier autres fichiers
from donnees import roles_data
#imports
from random import randint

#roles
def get_roles():
	return roles_data.copy()

def get_roles_sbires()->list[str]:
	roles = get_roles()
	sbires = []
	for nom,desc in roles.items():
		if desc["Camp"] == "Sbire":
			sbires.append(nom)
	return sbires 

def get_roles_citadins()->list[str]:
	roles = get_roles()
	citadins = []
	for nom,desc in roles.items():
		if desc["Camp"] == "Citadin":
			citadins.append(nom)
	return citadins 

def get_roles_etrangers()->list[str]:
	roles = get_roles()
	etrangers = []
	for nom,desc in roles.items():
		if desc["Camp"] == "Etranger":
			etrangers.append(nom)
	return etrangers 

#roles absents
def get_roles_absents(compo,camp=None):
	roles_absents = get_roles()
	for role in compo:
		roles_absents.pop( role )

	if camp!=None:
		res = {}
		for nom,desc in roles_absents.items():
			if desc["Camp"] == camp:
				res[nom] = desc
		res = list(res.keys())
	else:
		res = list(roles_absents.keys())
	return res

#toucher aux roles
def get_roles_facade(compo,n:int):
	absents = get_roles_absents(compo,"Citadin")
	i = randint(0+n,len(absents)-1)
	return absents[i-n:i]

def get_roles_ordonnes(compo):
	copie = compo.copy()
	ordonnee = []
	roles_data = get_roles()
	for joueur in range(len(copie)):
		role = copie.pop()
		if roles_data[role]["Tour de Passage"] is not None:
			k=0
			while k<len(ordonnee) and roles_data[role]["Tour de Passage"] > roles_data[ordonnee[k]]["Tour de Passage"]:
				k+=1
			ordonnee.insert(k,role)
	return ordonnee





#composition
def get_composition(nombre_joueurs:int)-> list[str]:
	compo = ["Diablotin"]
	__ajouter_mechants(compo,nombre_joueurs)
	if "Baron" in compo :
		__ajouter_etrangers(compo,2)
		compo.append('Archiviste')
	__ajouter_citadins(compo,nombre_joueurs)
	return __melanger(compo)

def __melanger(compo):
	melangee=[]
	for k in range(len(compo)):
		i = randint(0,len(compo)-1)
		melangee.append( compo.pop(i) )
	return melangee

def __ajouter_mechants(compo,nombre_joueurs):
	nbmechants = nombre_joueurs//3 -1
	listemechants = get_roles_sbires()
	while nbmechants >0:
		nbmechants-=1
		i = randint(0,len(listemechants)-1)
		compo.append(listemechants.pop(i))
	____equilibrer_mechants(compo,nombre_joueurs)

def __ajouter_etrangers(compo,nombre_etrangers):
	etrangers = get_roles_etrangers()
	for k in range(nombre_etrangers):
		if not etrangers:
			break
		i = randint(0,len(etrangers)-1)
		compo.append( etrangers.pop(i) )

def __ajouter_citadins(compo,nombre_joueurs):
	citadins = get_roles_citadins() + get_roles_etrangers()
	while len(compo) < nombre_joueurs :
		i = randint(0,len(citadins)-1)
		role = citadins.pop(i)
		if role not in compo:
			if role=='Archiviste':
				if etranger_dans(compo):
					compo.append( role )
			else:
				compo.append( role )
				
	____equilibrer_gentils(compo,nombre_joueurs)

def etranger_dans(compo):
	roles_data=get_roles()
	for joueur in compo:
		if roles_data[joueur]["Camp"]=="Etranger":
			return True
	return False

def ____equilibrer_mechants(compo,nombre_joueurs):
	if nombre_joueurs < 12 :
		if ("Empoisonneur" in compo) and ("Espion" in compo):
			#on dégage Empoi ou Espion aléatoirement
			if randint(0,1) == 0: 
				sauter = compo.index("Empoisonneur")
			else :
				sauter = compo.index("Espion")
			compo.pop( sauter )

			#on rajoute Femme ou Baron aléatoirement
			#ils y sont forcément pas déjà car trop peu de joueurs
			if randint(0,1) == 0: 
				compo.insert(1,"Femme Écarlate")
			else:
				compo.insert(1,"Baron")

def ____equilibrer_gentils(compo,nombre_joueurs):
	#roles a info
	if "Cuistot" in compo and "Horloger" in compo:
		#dégager role doublon en fonction du nombre_joueurs
		if nombre_joueurs > 8 :
			sauter = compo.index("Horloger")
		else:
			sauter = compo.index("Cuistot")
		absents = get_roles_absents(compo,"Citadin")
		compo.pop( sauter )
		i = randint(0, len(absents)-1)
		compo.append(absents[i])



