MAX_PERSONE = 100
nomi = []
eta = []

def inserisci_persona():
    if len(nomi) >= MAX_PERSONE:
        print("Raggiunto il numero massimo di persone.")
        return
    nome = input("Inserisci il nome: ")
    try:
        eta_input = int(input("Inserisci l'età: "))
    except ValueError:
        print("Età non valida.")
        return
    nomi.append(nome)
    eta.append(eta_input)
    print("Persona aggiunta con successo.")

def cerca_persona():
    nome_da_cercare = input("Inserisci il nome da cercare: ")
    if nome_da_cercare in nomi:
        indice = nomi.index(nome_da_cercare)
        print(f"Nome: {nomi[indice]}, Età: {eta[indice]}")
    else:
        print("Persona non trovata.")

def stampa_tutte_le_persone():
    if not nomi:
        print("Nessuna persona registrata.")
    else:
        print("Elenco delle persone:")
        for i in range(len(nomi)):
            print(f"{i+1}. Nome: {nomi[i]}, Età: {eta[i]}")

def calcola_eta_media():
    if not eta:
        print("Nessuna età da calcolare.")
    else:
        media = sum(eta) / len(eta)
        print(f"Età media: {media:.2f}")

def menu():
    while True:
        print("\n--- Menu Anagrafica ---")
        print("1. Inserisci Persona")
        print("2. Cerca Persona")
        print("3. Stampa Tutte le Persone")
        print("4. Calcola Età Media")
        print("5. Esci")

        scelta = input("Scegli un'opzione (1-5): ")

        if scelta == "1":
            inserisci_persona()
        elif scelta == "2":
            cerca_persona()
        elif scelta == "3":
            stampa_tutte_le_persone()
        elif scelta == "4":
            calcola_eta_media()
        elif scelta == "5":
            print("Uscita dal programma.")
            break
        else:
            print("Scelta non valida. Riprova.")

menu()
