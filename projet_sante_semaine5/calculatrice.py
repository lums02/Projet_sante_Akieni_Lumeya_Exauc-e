def saisir_nombre(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Valeur invalide. Veuillez saisir un nombre.")


def addition():
    a = saisir_nombre("Entrez le premier nombre : ")
    b = saisir_nombre("Entrez le deuxième nombre : ")
    resultat = a + b
    print(f"Résultat : {a} + {b} = {resultat}")


def soustraction():
    a = saisir_nombre("Entrez le premier nombre : ")
    b = saisir_nombre("Entrez le deuxième nombre : ")
    resultat = a - b
    print(f"Résultat : {a} - {b} = {resultat}")


def multiplication():
    a = saisir_nombre("Entrez le premier nombre : ")
    b = saisir_nombre("Entrez le deuxième nombre : ")
    resultat = a * b
    print(f"Résultat : {a} * {b} = {resultat}")


def division():
    a = saisir_nombre("Entrez le premier nombre : ")
    b = saisir_nombre("Entrez le deuxième nombre : ")
    if b == 0:
        print("Erreur : division par zéro impossible.")
    else:
        resultat = a / b
        print(f"Résultat : {a} / {b} = {resultat}")


def puissance():
    a = saisir_nombre("Entrez la base : ")
    b = saisir_nombre("Entrez l'exposant : ")
    resultat = a ** b
    print(f"Résultat : {a} ^ {b} = {resultat}")


def afficher_menu():
    print("\n=== CALCULATRICE CONSOLE ===")
    print("1. Addition")
    print("2. Soustraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Puissance")
    print("0. Quitter")



while True:
    afficher_menu()
    choix = input("Choisissez une opération : ")

    if choix == "0":
        print("Au revoir !")
        break

    if choix == "1":
        addition()
    elif choix == "2":
        soustraction()
    elif choix == "3":
        multiplication()
    elif choix == "4":
        division()
    elif choix == "5":
        puissance()
    else:
        print("Choix invalide. Veuillez réessayer.")



