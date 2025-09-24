class Libro:
    def __init__(self, titolo, autore, annoPubblicazione, ISBN):
        self.titolo = titolo
        self.autore = autore
        self.annoPubblicazione = annoPubblicazione
        self.ISBN = ISBN

    def mostraDettagli(self):
        print(f"Titolo: {self.titolo}")
        print(f"Autore: {self.autore}")
        print(f"Anno di Pubblicazione: {self.annoPubblicazione}")
        print(f"ISBN: {self.ISBN}")
        print("-" * 30)


class Libreria:
    def __init__(self, nomeLibreria):
        self.nomeLibreria = nomeLibreria
        self.inventario = []

    def aggiungiLibro(self, nuovoLibro):
        self.inventario.append(nuovoLibro)

    def cercaPerISBN(self, isbn):
        for libro in self.inventario:
            if libro.ISBN == isbn:
                return libro
        return None  # o potresti sollevare un'eccezione

    def stampaInventario(self):
        print(f"Inventario della libreria '{self.nomeLibreria}':")
        if not self.inventario:
            print("L'inventario è vuoto.")
            return
        for libro in self.inventario:
            libro.mostraDettagli()


def main():
    libreria = Libreria("Libreria Centrale")

    # Creazione di alcuni libri
    libro1 = Libro("Il nome della rosa", "Umberto Eco", 1980, "978-8804325154")
    libro2 = Libro("1984", "George Orwell", 1949, "978-0451524935")
    libro3 = Libro("La coscienza di Zeno", "Italo Svevo", 1923, "978-8806220015")

    # Aggiunta libri alla libreria
    libreria.aggiungiLibro(libro1)
    libreria.aggiungiLibro(libro2)
    libreria.aggiungiLibro(libro3)

    # Stampa inventario
    libreria.stampaInventario()

    # Ricerca per ISBN
    isbn_da_cercare = "978-0451524935"
    print(f"\nRicerca libro con ISBN: {isbn_da_cercare}")
    libro_trovato = libreria.cercaPerISBN(isbn_da_cercare)
    if libro_trovato:
        libro_trovato.mostraDettagli()
    else:
        print("Libro non trovato.")


if __name__ == "__main__":
    main()
