#Relier autres fichiers
from jeu import JeuBOTCT

import tkinter as tk
from tkinter import simpledialog
from tkinter.ttk import Combobox
import math
from regles_du_jeu import *
from donnees import *

#main
class interfaceGraphique:
	def __init__(self):
		self.jeu = self.__charger_anciennes_personnes("roles.txt")
		self.liste_joueurs= self.jeu.prenoms

		self.canvas=None #pour dessiner les joueurs
		self.interface=None #pour afficher les joueurs
		self.detail=None #pour l'ordre de passage chaque nuit

		self.e = self.config_tk()

		self.affichage_nuit = tk.StringVar(value="Nuit n°1")
		self.nuit = 1

		self.construire_affichage()
		self.lancer_ui()
		#zone d'après appli
		
	
	def __charger_anciennes_personnes(self,fichier):
		return JeuBOTCT(["Mathilde","Daniel", "Caleb", "Sophie", "Baptiste","Mati", "Rachel", "Lou","Julie"])


	def config_tk(self):
		e= tk.Tk()

		#logo et titre
		e.title("Master Of The Clocktower")
		try:
			e.iconphoto(True,tk.PhotoImage(file="logo.png"))
		except Exception:
			pass 

		#dimensions et position
		largeur,hauteur = 1300, 550 #pixels
		x= (e.winfo_screenwidth()-largeur)/2
		y= (e.winfo_screenheight()-(hauteur*1.2))/2 
		e.geometry(f"{largeur}x{hauteur}+{int(x)}+{int(y)}")
		e.minsize(2*largeur//3,2*hauteur//3)


		return e

	def construire_affichage(self):
		tk.Button(self.e,text="Nouvelle Composition", font=("Segoe UI", 12, "bold"),
			relief="groove",cursor="tcross",border=2,activebackground="#865AF5",activeforeground="#FFFFFF",background="#C2AAFF",
			command=self.__generer_new_compo).grid(row=0,column=2)
		self.__dessiner_cercle()
		self.__dessiner_ui_joueurs()
		self.__dessiner_ordre_passage()
		
	def __generer_new_compo(self):
		self.jeu = JeuBOTCT(self.liste_joueurs)
		self.nuit=0
		self.jeu.joueurs_morts=[]
		self.__avancer_nuit(self.e,skip=True)
		self.__dessiner_ui_joueurs()
		self.__dessiner_ordre_passage(reset=True)
		self.__dessiner_cercle()

	def __ajouter_joueur(self):
		if len(self.liste_joueurs)<15:
			self.liste_joueurs.append(f"J{len(self.liste_joueurs)+1}")
			self.__dessiner_cercle()
			self.__dessiner_ui_joueurs(changement=True)

	def __enlever_joueur(self,k=-1):
		if len(self.liste_joueurs)>0:
			self.liste_joueurs.pop(k)
			self.__dessiner_cercle()
			self.__dessiner_ui_joueurs(changement=True)

	def __dessiner_cercle(self):
		l,h=300,300
		r= 50 + 5*len(self.liste_joueurs)
		c = (l//2-r, h//2-r)
		largeur = 7
		#dessiner cercle
		if self.canvas is None:
			self.canvas = tk.Canvas(self.e,background="#F8B87C",width=l, height=h)
			self.cercle_js = self.canvas.create_oval(
				c[0], c[1], l//2+r, h//2+r,
				outline="#5B3F26",width=largeur)
			self.canvas.grid(row=1,column=2)
		else: 
			self.canvas.coords(
				self.cercle_js,
				c[0], c[1], l//2+r, h//2+r,
			)
		
		#dessiner points
		rayon = 0
		self.canvas.delete("prenom")
		for k in range(len(self.liste_joueurs)):
			angle = k* 2*(math.pi)/len(self.liste_joueurs)
			x = c[0]+r + r*math.cos(angle)
			y = c[1]+r + r*math.sin(angle)
			
			prenom = self.canvas.create_text(
				x-rayon,y-rayon,
				text=self.liste_joueurs[k],
				fill="#000000",
				font=("Segoe UI",10,"bold"),
				
				tag="prenom"
			)

			x1,y1,x2,y2 = self.canvas.bbox(prenom)
			couleur ="#FFFFFF" if not self.jeu.est_mort(k) else "#FF0303"

			self.canvas.tag_lower(self.canvas.create_rectangle(
									x1,y1,x2,y2,
									fill=couleur,
									outline="",
									
									tag="prenom"
								),prenom)

	def __dessiner_ui_joueurs(self, changement=False):
		def creer_bouton(ligne,k):
			couleur ="#FFFFFF" if not self.jeu.est_mort(k) else "#EB6161"
			tk.Button(ligne,text="-",
						font=("Segoe UI",10,"bold"),command=lambda k=k:self.__enlever_joueur(k),
						relief="groove",cursor="hand2",border=2).grid(row=0,column=0)
			tk.Button(ligne,text=f"{self.liste_joueurs[k]} - {self.jeu.get_role(k)}",
						background=couleur,font=("Segoe UI",10,"bold"),command=lambda k=k:self.changer_etat(k),
						wraplength=160,
						relief="groove",cursor="pirate",border=2, activeforeground="#FF0000").grid(row=0,column=1)
			tk.Button(ligne,text="✏️",
						font=("Segoe UI Emoji",10,"bold"),command=lambda k=k:self.renommer(k),
						relief="groove",cursor="hand2",border=2).grid(row=0,column=2)
			tk.Button(ligne,text="📖",
						font=("Segoe UI Emoji",10,"bold"),command=lambda k=k:self.__copier_bouquin(k),
						relief="groove",cursor="hand2",border=2,activebackground="#4CBDFF").grid(row=0,column=3)
			tk.Button(ligne,text="Role",
						font=("Segoe UI Emoji",10,"bold"),command=lambda k=k:self.__changer_role(k),
						relief="groove",cursor="hand2",border=2,activebackground="#4CBDFF").grid(row=0,column=4)
			
			ligne.grid(row=k+1,column=1, sticky="nw")

		if self.interface==None or changement:
			if changement:
				for children in self.interface.winfo_children():
					children.destroy()
			self.interface = tk.Frame(self.e,width=250,height=500)
			self.interface.grid_propagate(False)
			for ligne in self.interface.winfo_children():
				ligne.destroy()
			tk.Button(self.interface,text="+",command=self.__ajouter_joueur,
			 relief="groove",cursor="tcross",border=2).grid(row=0,column=1,sticky="nw")

			for k in range(len(self.liste_joueurs)):
				ligne = tk.Frame(self.interface)
				creer_bouton(ligne,k)

			self.interface.grid(row=1,column=1,rowspan=5000)
		
		else:
			lignes = list(self.interface.winfo_children())
			lignes.pop(0)
			for k in range(len(lignes)): #on saute le bouton "+"
				bouton = (lignes[k].winfo_children())[1]
				couleur ="#FFFFFF" if not self.jeu.est_mort(k) else "#EB6161"
				bouton.config(bg=couleur)
				bouton.config(text=f"{self.liste_joueurs[k]} - {self.jeu.get_role(k)}")

	def __dessiner_ordre_passage(self,changement=False,reset=False):
		def creer_ligne(k,whitelist):
			ligne = tk.Frame(self.detail)
			prenom=self.liste_joueurs[k]
			role=self.jeu.get_role(k)
			message= documentation_roles[role]  # self.jeu.pouvoirs_premiere_nuit(k)
			tk.Label(ligne,text=f"J{k+1} - {prenom} - {role}\n{message}",background="#C2AAFF",justify=tk.LEFT).grid(row=0,column=0)
			if role in (whitelist):
				if role=='Mort-Vivant':
					en_vie=self.liste_joueurs
				else:
					en_vie = self.jeu.get_noms_en_vie()
				self.combobox_utiliser_pouvoirs[role] = Combobox(ligne,values=en_vie)
				self.combobox_utiliser_pouvoirs[role].set(en_vie[0])
				self.combobox_utiliser_pouvoirs[role].grid(row=0,column=1)

			ligne.pack(anchor="nw")


		if self.detail==None or reset:
			if reset:
				for ligne in self.detail.winfo_children():
					for children in ligne.winfo_children():
						children.destroy()
					ligne.destroy()
			else:
				self.partie_droite = tk.Frame(self.e,width=250,height=500)
				self.partie_droite.grid_propagate(False)
				self.detail = tk.Frame(self.partie_droite,width=250,height=500)
				
				ligne = tk.Frame(self.partie_droite)
				tk.Button(ligne,textvariable=self.affichage_nuit, state="disabled",
				relief="groove",border=1).grid(row=0,column=1)
				tk.Button(ligne,text="Nuit Suivante",
				command=lambda l=ligne:self.__avancer_nuit(l),
				relief="groove",cursor="tcross",border=2).grid(row=0,column=2)
				
				ligne.pack()
				self.detail.pack()
				self.partie_droite.grid(row=1,column=3,rowspan=5000,sticky="nw")

			self.combobox_utiliser_pouvoirs = {}
			#MAINTENANT : ORDRE PASSAGE PREMIERE NUIT ET POUVOIRS
			whitelist= self.jeu.get_roles_action_premiere_nuit()
			for k in self.jeu.get_ordre_roles_premiere_nuit():
				creer_ligne(k,whitelist)
				
		
		elif changement:
			for ligne in self.detail.winfo_children():
				for children in ligne.winfo_children():
					children.destroy()
				ligne.destroy()

			self.combobox_utiliser_pouvoirs = {}
			whitelist = self.jeu.get_roles_action_nuit()
			for k in self.jeu.get_ordre_roles_nuit():
				creer_ligne(k,whitelist)
			#ICI : ORDRE PASSAGE NUIT ET POUVOIRS (EN EXCLUANT LES MORTS)
			#faudrait calculer qui gagne et quand aussi

	def __copier_bouquin(self,i):
		if self.jeu != None:
			contenu = self.jeu.get_commande_donner_livre(i)
			if contenu is not None:
				self.e.clipboard_clear()
				self.e.clipboard_append(contenu)

	def renommer(self,i):
		nouveau_nom = simpledialog.askstring(parent=self.interface,title=" ",prompt="Nom du Joueur :",initialvalue=self.liste_joueurs[i])
		if nouveau_nom!=None and nouveau_nom!="":
			self.liste_joueurs[i] = nouveau_nom
			self.jeu.set_noms_joueurs(self.liste_joueurs)
			self.__dessiner_cercle()
			self.__dessiner_ui_joueurs()

	def changer_etat(self,i):
		if self.jeu.est_mort(i):
			self.jeu.reanimer(i)
		else:
			self.jeu.tuer(i)
		self.__dessiner_cercle()
		self.__dessiner_ui_joueurs()

	def lancer_ui(self):
		self.e.mainloop()

	def __avancer_nuit(self,ligne,skip=False):
		if not skip:
			valider = simpledialog.askstring(title=" ",prompt=f"Sûr de vouloir passer la Nuit n°{self.nuit}?",initialvalue="OUI",parent=ligne)
		else:
			valider="OUI"
		if valider=="OUI":
			self.nuit+=1
			self.affichage_nuit.set(f"Nuit n°{self.nuit}")
			if skip:
				self.__dessiner_ordre_passage(reset=True)
			else:
				self.__comptabiliser_actions()
				self.__dessiner_cercle()
				self.__dessiner_ui_joueurs()
				self.__dessiner_ordre_passage(changement=True)
				#faudra appliquer les choix faits tels que kill diablo ou protec moine
	
	def __comptabiliser_actions(self):

		#temporaire
		return None;
		for role,combo in self.combobox_utiliser_pouvoirs.items():
			if role=='Diablotin':
				i = self.liste_joueurs.index(combo.get())
				self.jeu.tuer(i)
			elif role=='Empoisonneur':
				i = self.liste_joueurs.index(combo.get())
				self.jeu.set_empoisonne(i)
			elif role=='Sorcière':
				i = self.liste_joueurs.index(combo.get())
				self.jeu.set_maudit(i)
			elif role=='Trappeur':
				i = self.liste_joueurs.index(combo.get())
				self.jeu.set_piege(i)
			elif role=='Majordome':
				i = self.liste_joueurs.index(combo.get())
				self.jeu.set_maitre(i)
			elif role=='Moine':
				i = self.liste_joueurs.index(combo.get())
				self.jeu.set_protege(i)
			elif role=='Politicien':
				i = self.liste_joueurs.index(combo.get())
				self.jeu.set_redirection(i)

	def __changer_role(self,i):
		texte = str(get_roles_absents(self.jeu.composition))
		nouveau_role = simpledialog.askstring(parent=self.interface,title=" ",prompt=texte,initialvalue=self.jeu.composition[i])
		if nouveau_role in get_roles_absents(self.jeu.composition):
			self.jeu.composition[i] = nouveau_role
			self.__dessiner_cercle()
			self.__dessiner_ordre_passage(changement=True)
			self.__dessiner_ui_joueurs()
			

				

	



interfaceGraphique()


#discussions de plus en plus court
#conseils de plus en plus long

#diablo pas de kill first night
#pas de moine sah premiere nuit
#fossoyeur jouent quand  ils crevent