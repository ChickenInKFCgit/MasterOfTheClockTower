#fichiers
from regles_du_jeu import get_roles,get_composition, get_roles_facade, get_roles_ordonnes
from donnees import documentation_roles,coordonnees_chambre
from random import randint
#jeu
class JeuBOTCT:
	def __init__(self,prenoms_joueurs:list[str]):
		self.prenoms = prenoms_joueurs

		self.composition = get_composition(len(prenoms_joueurs))
		self.roles_data = get_roles()
		self.joueurs_morts = []

		self.roles_facade = get_roles_facade(self.composition,3)
		self.role_ivrogne = get_roles_facade(self.composition,1)[0]
		self.role_espion = get_roles_facade(self.composition,1)[0]

		self.ping_mort_vivant=False
		self.joueur_empoisonne = -1
		self.joueur_maudit = -1
		self.position_piege = -1
		self.maitre_majordome = -1
		self.joueur_protege = -1
		self.joueur_victime_du_politicien = -1

	def dresser_fichier_mdj(self):
		texte=""

		texte+=self.mettre_en_forme_compo()
		texte+="\n\n___________________________________________\n"

		texte+=self.ordre_passage_premiere_nuit()
		texte+="\n\n"
		texte+=self.ordre_passage_nuit()
		
		texte+="\n\n___________________________________________\n"
		texte+=self.mettre_en_forme_compo()

		return texte

	def mettre_en_forme_compo(self):
		texte=""
		for joueur in range(len(self.composition)):
			if self.composition[joueur]=='Ivrogne':
				texte+=f"J{joueur+1} : {self.role_ivrogne} ({self.composition[joueur]})\n"
			else:
				texte+=f"J{joueur+1} : {self.composition[joueur]}\n"	
			
		return texte

	def get_ordre_roles_premiere_nuit(self):
		#renvoie indices
		res = []
		bannis = ('Moine','Mort-Vivant','Fossoyeur','Politicien')
		for role in get_roles_ordonnes(self.composition):
			if role=='Ivrogne':
				if self.role_ivrogne not in bannis:
					if self.roles_data[self.role_ivrogne]["Action"]=="Action en début de Partie":
						res.append(self.composition.index(role))
			elif role not in bannis:
				res.append(self.composition.index(role))
			
		return res

	def get_ordre_roles_nuit(self):
		ordre_roles_premiere_nuit = get_roles_ordonnes(self.composition)
		ordre_roles =[]
		roles_data = get_roles()

		for k in range(len(ordre_roles_premiere_nuit)):
			role = ordre_roles_premiere_nuit.pop(0)
			if roles_data[role]["Action"] != "Action en début de Partie":
				if role=='Ivrogne':
					if self.roles_data[self.role_ivrogne]["Action"]=="Action de Nuit" :
						ordre_roles.append(self.composition.index(role))
				else:
					ordre_roles.append(self.composition.index(role))
		liste_finale = []
		for joueur in ordre_roles:
			if self.composition[joueur] =='Mort-Vivant':
				if self.ping_mort_vivant:
					self.ping_mort_vivant=False
					liste_finale.append(joueur)
			elif not joueur in self.joueurs_morts:
				liste_finale.append(joueur)

		return liste_finale

	def ordre_passage_premiere_nuit(self):
		ordre_roles_premiere_nuit = get_roles_ordonnes(self.composition)

		#affichage
		texte = "\n___________________________\nOrdre de passage PREMIèRE nuit : \n"
		for joueur in range(len(self.composition)):
			texte+=f"\nJ{joueur+1}"
		for role in ordre_roles_premiere_nuit:
			if role=="Ivrogne" and self.roles_data[self.role_ivrogne]["Action"] in ("Action de Nuit","Action en début de Partie"): 
				texte+="\n"+self.role_ivrogne+f"({role}) - J{self.composition.index(role)+1}"
			else:
				texte+="\n"+role+f" - J{self.composition.index(role)+1}"
			texte+=self.pouvoirs_premiere_nuit(i)

		return texte

	def ordre_passage_nuit(self):
		ordres_roles=self.get_ordre_roles_nuit()
		
		#affichage
		texte="\n___________________________\nOrdre de passage de nuit : \n"
		for role in ordre_roles:
			if role=="Ivrogne":
				texte+="\n"+self.role_ivrogne+f"({role}) - J{self.composition.index(role)+1}"
			else:
				texte+="\n"+role+f" - J{self.composition.index(role)+1}"
			texte+=self.pouvoirs_nuit(role)
		return texte

	def afficher_commandes_livres(self):
		texte=""
		for joueur in range(len(self.composition)):
			texte+= f"{joueur+1}\n"+self.get_commande_donner_livre(joueur)+"\n"
		return texte

	def get_commande_donner_livre(self,num_joueur:int):
		if num_joueur >= len(self.composition):
			return None
		role = self.composition[num_joueur]
		if role=='Ivrogne':
			role=self.role_ivrogne 

		description = documentation_roles[role]
		xyz = coordonnees_chambre[num_joueur]

		page1 = f'{{"text":"▒▒▒▒▒▒▒▒▒▒▒\\n░░░░░░░░░░░░\\n    Tu es : \\n   {role}\\n░░░░░░░░░░░░\\n▒▒▒▒▒▒▒▒▒▒▒","bold":true,"color":"dark_purple"}}'
		page2 = f'{{"text":"{description}"}}'

		texte = (
			f'summon item {xyz[0]} {xyz[1]} {xyz[2]} '
			f'{{Item:{{id:"minecraft:written_book",count:1,components:{{'
			f'"minecraft:written_book_content":{{pages:[{page1},{page2}],title:"{role}",author:"Maître Du Jeu",generation:0}}}}}}}}'
		)
		return texte

	def pouvoirs_premiere_nuit(self,i):
		def __donner_role_entre_deux_joueurs(mon_role,camp):
			trouvaille = -10000
			for joueur in range(len(self.composition)):
				if self.roles_data[self.composition[joueur]]["Camp"] == camp:
					if self.composition[joueur] != mon_role:
						trouvaille= joueur
						if randint(0,1)==0:
							break
			faux = 0
			while faux==self.composition.index(role) or faux==trouvaille:
				faux=randint(0,len(self.composition)-1)
			
			if randint(0,1)==0:
				return f"Entre J{trouvaille+1} & J{faux+1}, il y a le role : {self.composition[trouvaille]}"
			else:
				return f"Entre J{faux+1} & J{trouvaille+1}, il y a le role : {self.composition[trouvaille]}"

		role=self.composition[i]
		texte="\n\t"
		if role=='Ivrogne':
			return self.ivrogne_premiere_nuit(self.role_ivrogne)

		
		elif role=='Diablotin':
			texte+=f"tu peux prétendre être : {str(self.roles_facade)}.\n\t"
			allies = []
			for joueur in range(len(self.composition)):
				if self.roles_data[self.composition[joueur]]["Camp"] == "Sbire":
					allies.append(f"J{joueur+1}")
			texte+=f"Tes alliés sont : {allies}"

		elif role=='Espion':
			texte+=f"tu peux prétendre être {self.role_espion}.\n\t"
			texte+="Je vais te dire les roles de tout le monde 2 fois, tu devras tout retenir ou noter. Je ne répèterai pas."
		elif role=='Empoisonneur':
			texte+="Qui veux tu empoisonner cette nuit?"
		elif role=='Sorcière':
			texte+="Qui veux tu maudire cette nuit ?"
		elif role=='Mort-Vivant':
			texte+="Puisque tu viens de mourir, de qui souhaites-tu apprendre l'identité ?"
		elif role=='Archiviste':
			texte+= __donner_role_entre_deux_joueurs('Archiviste',"Etranger")

		elif role=='Lavandière':
			texte+= __donner_role_entre_deux_joueurs('Lavandière',"Citadin")

		elif role=='Enquêteur':
			texte+= __donner_role_entre_deux_joueurs('Enquêteur',"Sbire")

		elif role=='Horloger':
			trouvaille=-10000
			for joueur in range(len(self.composition)):
				if self.roles_data[self.composition[joueur]]["Camp"] == "Sbire":
					trouvaille= joueur
					if randint(0,1)==0:
						break
			i_diablo = self.composition.index('Diablotin')
			l1 = self.composition[i_diablo:]+self.composition[:i_diablo]
			l2 = l1[::-1]
			distance = -90000
			for k in range(len(l1)):
				if self.roles_data[l1[k]]["Camp"]=="Sbire":
					distance = k-1
					break
			for k in range(len(l2)):
				if self.roles_data[l2[k]]["Camp"]=="Sbire":
					distance =len(self.composition)-k-2
					break
			
			texte+= f"Entre le diablotin et un de ses sbires, il y a {distance} sièges. [Verifie quand meme]"

		elif role=='Cuistot':
			indices_mechants = []
			for joueur in range(len(self.composition)):
				if self.roles_data[self.composition[joueur]]["Camp"] in ("Sbire","Démon"):
					indices_mechants.append(joueur)

			paires=0

			while len(indices_mechants)>0:
				i = indices_mechants.pop()
				k=1
				while i+k in indices_mechants:
					indices_mechants.pop( indices_mechants.index(i+k) )
					k+=1
					paires+=1
				while i-k in indices_mechants:
					indices_mechants.pop( indices_mechants.index(i-k) )
					k+=1
					paires+=1
			texte+=f"Autour de la table, il y a {paires} paires de démons."


		elif role=='Voyante':
			self.voyante_joueur_vu_comme_diablo = self.composition.index('Voyante')
			while self.voyante_joueur_vu_comme_diablo==self.composition.index('Voyante'):
				self.voyante_joueur_vu_comme_diablo = randint(0,len(self.composition)-1)
			texte+=f"NOTE AU MDJ : J{self.voyante_joueur_vu_comme_diablo+1} vu comme diablotin"

		elif role=='Reclus':
			roles_potentiels = self.roles_data.keys()
			role = roles_potentiels[randint(0,len(roles_potentiels)-1)]
			texte+= f"NOTE AU MDJ : role façade : {role}"

		elif role=='Trappeur':
			texte+="Devant quelle chambre veux tu poser ton piège ?"

		elif role=='Empathe':
			joueurs_en_vie = [role for role in self.composition if role not in self.joueurs_morts]
			i = joueurs_en_vie.index( 'Empathe' )
			mechants=0
			if self.roles_data[joueurs_en_vie[(i-1)]]["Camp"] in ('Sbire','Démon'):
				mechants+=1
			if self.roles_data[joueurs_en_vie[( (i+1)%(len(joueurs_en_vie)) )]]["Camp"] in ('Sbire','Démon'):
				mechants+=1
			texte+=f"Il y a {mechants} démons autour de toi."

		elif role=='Majordome':
			texte+="Qui veux tu servir demain ?"
		
		return texte

	def ivrogne_premiere_nuit(self,role):
		def gamble_role(camp):
			roles_potentiels = []
			for role,data in self.roles_data.items():
				if data["Camp"]==camp:
					roles_potentiels.append(role)
			return roles_potentiels[randint(0,len(roles_potentiels)-1)]

		def gamble_joueur(pastouche=-1):
			ivrogne=self.composition.index( 'Ivrogne')
			joueur=ivrogne
			while joueur==ivrogne or joueur==pastouche:
				joueur=randint(0,len(self.composition)-1)
			return joueur

		def gamble_nombre(maximum):
			return randint(0,maximum)
		texte="\n"

		if role=='Archiviste':
			role = gamble_role("Etranger")
			j1 = gamble_joueur()
			j2 = gamble_joueur(pastouche=j1)
			texte+= f"Entre J{j1+1} & J{j2+1}, il y a le role : {role}"

		elif role=='Lavandière':
			role = gamble_role("Citadin")
			j1 = gamble_joueur()
			j2 = gamble_joueur(pastouche=j1)
			texte+= f"Entre J{j1+1} & J{j2+1}, il y a le role : {role}"

		elif role=='Enquêteur':
			role = gamble_role("Sbire")
			j1 = gamble_joueur()
			j2 = gamble_joueur(pastouche=j1)
			texte+= f"Entre J{j1+1} & J{j2+1}, il y a le role : {role}"

		elif role=='Horloger':
			texte+= f"Entre le diablotin et un de ses sbires, il y a {gamble_nombre(len(self.composition)//2)} sièges. "

		elif role=='Cuistot':
			texte+=f"Autour de la table, il y a {gamble_nombre(maximum=3)} paires de démons."


		elif role=='Voyante':
			texte+=f"NOTE AU MDJ : AMUSE TOI BIEN"

		elif role=='Empathe':
			texte=f"Il y a {gamble_nombre(2)} démons autour de toi."
		
		return texte

	def pouvoirs_nuit(self,role,ivrogne=False):
		texte="\n\t"
		if role=='Ivrogne':
			return self.pouvoirs_nuit(self.role_ivrogne,ivrogne=True) + " NOTE AU MDJ : MENS LUI BAHAHAH"
		elif role=='Diablotin':
			texte+="Qui veux-tu tuer ?"
		elif role=='Empoisonneur':
			texte+="Qui veux-tu empoisonner ?"
		elif role=='Sorcière':
			texte+="Qui veux-tu maudire ?"
		elif role=='Mort-Vivant':
			texte+="NOTE AU MJ : QUE SI IL VIENT DE CREVER : De qui veux-tu apprendre l'identité ?"
		elif role=='Empathe':
			mechants_a_cote = []
			if ivrogne:
				for k in range(randint(0,2)):
					mechants_a_cote.append(randint(0,len(self.composition)-1))
			else:
				i = joueurs_en_vie.index( 'Empathe' )
				joueurs_en_vie = [role for role in self.composition if role not in self.joueurs_morts]
				mechants=0
				if self.roles_data[joueurs_en_vie[(i-1)]]["Camp"] in ('Sbire','Démon'):
					mechants+=1
				if self.roles_data[joueurs_en_vie[( (i+1)%(len(joueurs_en_vie)) )]]["Camp"] in ('Sbire','Démon'):
					mechants+=1
			texte+=f"Il y a {mechants} démons autour de toi."
		elif role=='Fossoyeur':
			texte+="NOTE AU MJ : QUE SI QQ TUE AU VOTE DERNIER TOUR : L'identité de XX, qui vient de mourir était : XX"
		elif role=='Politicien':
			texte+="Vers qui veux-tu rediriger les pouvoirs qui te ciblent ?"
		elif role=='Moine':
			texte+="Qui, à part toi même, veux tu protéger cette nuit?"
		elif role=='Trappeur':
			texte+="NOTE AU MJ : ADAPTE. La nuit dernière, ton piège a été activé/n'a pas été activé. Devant quelle chambre veux tu installer ton prochain piège?"
		elif role=='Voyante':
			texte+="Quelles personnes veux-tu observer ? ... Entre x1 et x2, il y a XX diablotins."
		elif role=='Majordome':
			texte+="Quelle personne veux tu servir demain ?"
		return texte
		
	def tuer(self,i):
		if i not in self.joueurs_morts:
			if i!=self.joueur_protege:
				self.joueurs_morts.append(i)
				if self.composition[i] == 'Mort-Vivant':
					self.ping_mort_vivant = True
		
	def reanimer(self,i):
		self.joueurs_morts.pop( self.joueurs_morts.index(i) )
		if self.composition[i] == 'Mort-Vivant':
			self.ping_mort_vivant = False
	
	def est_mort(self,i):
		return i in self.joueurs_morts

	def get_role(self,i):
		if i>=len(self.composition):
			return ""
		if self.composition[i] == 'Ivrogne':
			return f'{self.role_ivrogne} (Ivrogne)'
		else:
			return self.composition[i]
	
	def set_noms_joueurs(self,liste):
		self.prenoms=liste

	def get_roles_action_premiere_nuit(self):
		res = []
		for role,data in self.roles_data.items():
			if not role in ('Diablotin','Mort-Vivant','Moine'):
				if data["Action"] in ('Action en début de Partie','Action de Nuit'):
					if data["Requete joueur"]>0:
						res.append(role)
		return res
	
	def get_roles_action_nuit(self):
		res = []
		for role,data in self.roles_data.items():
			if role=='Mort-Vivant':
				if self.ping_mort_vivant:
					res.append(role)
			elif data["Action"] == 'Action de Nuit':
				if data["Requete joueur"]>0:
					res.append(role)
			
		return res

	def get_noms_en_vie(self):
		res=[]
		for k in range(len(self.composition)):
			if k not in self.joueurs_morts:
				res.append(self.prenoms[k])
		return res

	def set_empoisonne(self,i):
		self.joueur_empoisonne = i

	def set_maudit(self,i):
		self.joueur_maudit = i

	def set_piege(self,i):
		self.position_piege = i

	def set_maitre(self,i):
		self.maitre_majordome = i

	def set_protege(self,i):
		self.joueur_protege = i
	
	def set_redirection(self,i):
		self.joueur_victime_du_politicien = i