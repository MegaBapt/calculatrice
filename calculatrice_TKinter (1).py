import calcul

import inspect
from tkinter import *

numero = "0"
liste_num = []
liste_oper = []

def print_welcome_message():
	titre = calculatrice.title("calculatrice")

def ajouter_liste(calcul):
	liste_oper.append(calcul)
	Mise_a_Jour()

def Ajouter_Chiffre(chiffre):
    global numero
    numero = str(numero)
    if numero == "0" and chiffre != ".":
        numero = chiffre
    else:
        numero += chiffre
    Mise_a_Jour()

	
def Retirer_chiffre():
	global numero
	numero = str(numero)
	numero = numero[:-1]
	if numero == "":
		numero = "0"
	Mise_a_Jour()

def Enter():
	global numero
	liste_num.append(float(numero))
	numero = "0"
	Mise_a_Jour()

def Opposer_chiffre():
	global numero
	if numero[0] == "-":
		numero = numero[1:]
	else:
		numero = "-" + numero
	Mise_a_Jour()

def Mise_a_Jour():
	noms_fonctions = [f.__name__ for f in liste_oper]
	Interface.config(text = f"{liste_num} {numero} | {', '.join(noms_fonctions)}")

def myButton(Parent, label, myLambda, row, column, width, height):
	frame1 = Frame(Parent, width=width, height=height, bg = "lightgrey")
	frame1.pack_propagate(False)
	frame1.grid(row = row, column = column)
	chiffre1 = Button(frame1, text = label, command = myLambda, wraplength= width-20,  justify="center", padx=10, pady=5)
	chiffre1.pack(fill="both", expand=True)

def calculer():
	global liste_num
	global liste_oper
	for calcul in liste_oper[:]:
		if len(inspect.signature(calcul).parameters) == 1:
			liste_num.append(calcul(liste_num.pop(-1)))

		elif len(inspect.signature(calcul).parameters) == 2:
			liste_num.append(calcul(liste_num.pop(-2), liste_num.pop(-1)))

		else:
			liste_num.append(calcul(liste_num.pop(-3), liste_num.pop(-2), liste_num.pop(-1)))
		liste_oper.remove(calcul)
		if len(liste_num) == 1 and (len(liste_oper) == 0 or len(inspect.signature(liste_oper[0]).parameters) != 1):
			break
	resultat.config(text = str(liste_num[-1]))

	Mise_a_Jour()

def Recommencer():
	global liste_num
	global numero
	global liste_oper
	liste_num = []
	liste_oper = []
	numero = 0
	resultat.config(text = "")
	Mise_a_Jour()


if __name__ == '__main__':
	try:
		calculatrice = Tk()
		calculatrice.geometry('760x600')
		calculatrice.title('calculatrice')
		calculatrice.resizable(height = False, width = False)
		print_welcome_message()

		noms_fonctions = [f.__name__ for f in liste_oper]
		Interface = Label(calculatrice, text = f"{liste_num} {numero} | {', '.join(noms_fonctions)}")
		Interface.pack()

		resultat = Label(calculatrice, text = "")
		resultat.pack()

		Entrée = Button(calculatrice, text = "entrée", width = 40, command = Enter)
		Entrée.pack()

		effacer = Button(calculatrice, text = "effacer", width = 40, command = Retirer_chiffre)
		effacer.pack()

		recommencer = Button(calculatrice, text = "supprimer", width = 40, command = Recommencer)
		recommencer.pack()

		btn_calculer = Button(calculatrice, text = "égal", width = 40, command = calculer)
		btn_calculer.pack()

		Chiffre = Frame(calculatrice, width=360, height=360, bg = "lightgrey")
		Chiffre.pack_propagate(False)
		Chiffre.pack(side = "left")

		Operation = Frame(calculatrice, width=360, height=360, bg = "lightgrey")
		Operation.pack_propagate(False)
		Operation.pack(side = "right")

		myButton(Chiffre, "1", lambda: Ajouter_Chiffre("1"), 0, 0, 120, 90)

		myButton(Chiffre, "2", lambda: Ajouter_Chiffre("2"), 0, 1, 120, 90)

		myButton(Chiffre, "3", lambda: Ajouter_Chiffre("3"), 0, 2, 120, 90)

		myButton(Chiffre, "4", lambda: Ajouter_Chiffre("4"), 1, 0, 120, 90)

		myButton(Chiffre, "5", lambda: Ajouter_Chiffre("5"), 1, 1, 120, 90)

		myButton(Chiffre, "6", lambda: Ajouter_Chiffre("6"), 1, 2, 120, 90)

		myButton(Chiffre, "7", lambda: Ajouter_Chiffre("7"), 2, 0, 120, 90)

		myButton(Chiffre, "8", lambda: Ajouter_Chiffre("8"), 2, 1, 120, 90)

		myButton(Chiffre, "9", lambda: Ajouter_Chiffre("9"), 2, 2, 120, 90)

		myButton(Chiffre, "-/+", lambda: Opposer_chiffre(), 3, 0, 120, 90)

		myButton(Chiffre, "0", lambda: Ajouter_Chiffre("0"), 3, 1, 120, 90)

		myButton(Chiffre, ".", lambda: Ajouter_Chiffre("."), 3, 2, 120, 90)


		myButton(Operation, "addition", lambda: ajouter_liste(calcul.addition), 0, 0, 90, 90)

		myButton(Operation, "soustraction", lambda: ajouter_liste(calcul.substraction), 0, 1, 90, 90)

		myButton(Operation, "multiplication", lambda: ajouter_liste(calcul.multiplication), 0, 2, 90, 90)

		myButton(Operation, "division", lambda: ajouter_liste(calcul.division), 0, 3, 90, 90)

		myButton(Operation, "racine", lambda: ajouter_liste(calcul.racine), 1, 0, 90, 90)

		myButton(Operation, "puissance", lambda: ajouter_liste(calcul.puissance), 1, 1, 90, 90)

		myButton(Operation, "factoriel", lambda: ajouter_liste(calcul.factoriel), 1, 2, 90, 90)

		myButton(Operation, "plus grand", lambda: ajouter_liste(calcul.plus_grand), 1, 3, 90, 90)

		myButton(Operation, "plus petit", lambda: ajouter_liste(calcul.plus_petit), 2, 0, 90, 90)

		myButton(Operation, "Pythagore", lambda: ajouter_liste(calcul.P_direct), 2, 1, 90, 90)

		myButton(Operation, "contraposé/récipropque", lambda: ajouter_liste(calcul.P_con_reci), 2, 2, 90, 90)

		myButton(Operation, "nombre premier", lambda: ajouter_liste(calcul.nombre_premier), 2, 3, 90, 90)

		myButton(Operation, "pgcd", lambda: ajouter_liste(calcul.pgcd), 3, 0, 90, 90)

		myButton(Operation, "ppcm", lambda: ajouter_liste(calcul.ppcm), 3, 1, 90, 90)

		myButton(Operation, "factorisation", lambda: ajouter_liste(calcul.factorisation), 3, 2, 90, 90)

		myButton(Operation, "nombre parfait", lambda: ajouter_liste(calcul.nombre_parfait), 3, 3, 90, 90)

		calculatrice.bind("1", lambda event : Ajouter_Chiffre("1"))
		calculatrice.bind("2", lambda event : Ajouter_Chiffre("2"))
		calculatrice.bind("3", lambda event : Ajouter_Chiffre("3"))
		calculatrice.bind("4", lambda event : Ajouter_Chiffre("4"))
		calculatrice.bind("5", lambda event : Ajouter_Chiffre("5"))
		calculatrice.bind("6", lambda event : Ajouter_Chiffre("6"))
		calculatrice.bind("7", lambda event : Ajouter_Chiffre("7"))
		calculatrice.bind("8", lambda event : Ajouter_Chiffre("8"))
		calculatrice.bind("9", lambda event : Ajouter_Chiffre("9"))
		calculatrice.bind("0", lambda event : Ajouter_Chiffre("0"))
		calculatrice.bind(".", lambda event : Ajouter_Chiffre("."))
		calculatrice.bind("<KP_Decimal>", lambda event : Ajouter_Chiffre("."))
		calculatrice.bind("<Return>", lambda event : Enter())
		calculatrice.bind("<KP_Enter>", lambda event : Enter())
		calculatrice.bind("=", lambda e: calculer())
		calculatrice.bind("<KP_Equal>", lambda e: calculer())
		calculatrice.bind("<Delete>", lambda e: Retirer_chiffre())

		calculatrice.mainloop()
	except KeyboardInterrupt:
		print("\nOK, je sors")
		exit()