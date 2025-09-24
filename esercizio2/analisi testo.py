# Funzione per contare le parole
def contaParole(testo):
    parole = testo.split()
    return len(parole)

# Funzione per contare le occorrenze di un carattere specifico
def contaOccorrenze(testo, carattere):
    return testo.count(carattere)

# Funzione per stampare la frequenza di ogni lettera dell'alfabeto
def stampaFrequenzaLettere(testo):
    testo = testo.lower()  # Converte tutto in minuscolo
    frequenza = {}
    for lettera in testo:
        if lettera.isalpha():  # Considera solo le lettere
            if lettera in frequenza:
                frequenza[lettera] += 1
            else:
                frequenza[lettera] = 1
    print("Frequenza delle lettere:")
    for lettera in sorted(frequenza):
        print(f"{lettera}: {frequenza[lettera]}")

# Funzione per trovare la parola più lunga
def parolaPiuLunga(testo):
    parole = testo.split()
    if not parole:
        return ""
    parola_lunga = max(parole, key=len)
    return parola_lunga

# Programma principale
def main():
    testo = input("Inserisci una frase o un breve testo: ")
    
    print("\nStatistiche del testo:")
    print(f"Numero di parole: {contaParole(testo)}")

    carattere = input("Inserisci un carattere per contare le occorrenze: ")
    if len(carattere) == 1:
        print(f"Occorrenze del carattere '{carattere}': {contaOccorrenze(testo, carattere)}")
    else:
        print("Hai inserito più di un carattere. Salto il conteggio.")

    stampaFrequenzaLettere(testo)
    
    print(f"Parola più lunga: {parolaPiuLunga(testo)}")

# Esecuzione del programma
if __name__ == "__main__":
    main()
