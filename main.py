from db import init_db, SessionLocal, Book
from sqlalchemy import func
import datetime

def eingabe_buch():
    title = input("Titel des Buches: ").strip()
    author = input("Autor: ").strip()
    while True:
        try:
            pages = int(input("Seitenzahl: ").strip())
            break
        except ValueError:
            print("Bitte eine ganze Zahl für die Seitenzahl eingeben.")
    while True:
        date_str = input("Fertigstellungsdatum (YYYY-MM-DD, leer lassen für heute): ").strip()
        if date_str == "":
            finished_date = datetime.date.today()
            break
        try:
            finished_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            break
        except ValueError:
            print("Datum ungültig. Format muss YYYY-MM-DD sein.")
    return Book(title=title, author=author, pages=pages, finished_date=finished_date)
def suche_buch(session):
    suchbegriff = input("Suchbegriff (Titel oder Autor): ").strip()
    ergebnisse = session.query(Book).filter(
        (Book.title.ilike(f"%{suchbegriff}%")) | (Book.author.ilike(f"%{suchbegriff}%"))
    ).all()

    if not ergebnisse:
        print("Keine Bücher gefunden.")
    else:
        print(f"\nGefundene Bücher für '{suchbegriff}':")
        for book in ergebnisse:
            print(f"{book.id}: {book.title} von {book.author}, {book.pages} Seiten, beendet am {book.finished_date}")

def buch_aendern(session):
    try:
        buch_id = int(input("ID des Buches, das geändert werden soll: ").strip())
    except ValueError:
        print("Ungültige ID.")
        return

    buch = session.query(Book).filter_by(id=buch_id).first()
    if not buch:
        print("Kein Buch mit dieser ID gefunden.")
        return

    print(f"Aktuelle Werte: Titel='{buch.title}', Autor='{buch.author}', Seiten={buch.pages}, Datum={buch.finished_date}")

    neuer_titel = input("Neuer Titel (leer lassen = unverändert): ").strip()
    neuer_autor = input("Neuer Autor (leer lassen = unverändert): ").strip()
    neuer_pages = input("Neue Seitenzahl (leer lassen = unverändert): ").strip()
    neuer_date = input("Neues Fertigstellungsdatum (YYYY-MM-DD, leer lassen = unverändert): ").strip()

    if neuer_titel:
        buch.title = neuer_titel
    if neuer_autor:
        buch.author = neuer_autor
    if neuer_pages:
        try:
            buch.pages = int(neuer_pages)
        except ValueError:
            print("Seitenzahl ungültig, bleibt unverändert.")
    if neuer_date:
        try:
            buch.finished_date = datetime.datetime.strptime(neuer_date, "%Y-%m-%d").date()
        except ValueError:
            print("Datum ungültig, bleibt unverändert.")

    session.commit()
    print(f"Buch-ID {buch.id} wurde aktualisiert.")
def buch_aendern_mit_suche(session):
    suchbegriff = input("Suchbegriff für das zu ändernde Buch (Titel oder Autor): ").strip()
    ergebnisse = session.query(Book).filter(
        (Book.title.ilike(f"%{suchbegriff}%")) | (Book.author.ilike(f"%{suchbegriff}%"))
    ).all()

    if not ergebnisse:
        print("Keine Bücher gefunden.")
        return

    print("\nGefundene Bücher:")
    for book in ergebnisse:
        print(f"{book.id}: {book.title} von {book.author}, {book.pages} Seiten, beendet am {book.finished_date}")

    try:
        buch_id = int(input("ID des Buches, das geändert werden soll: ").strip())
    except ValueError:
        print("Ungültige ID.")
        return

    buch = session.query(Book).filter_by(id=buch_id).first()
    if not buch:
        print("Keine Buch mit dieser ID gefunden.")
        return

    print(f"Aktuelle Werte: Titel='{buch.title}', Autor='{buch.author}', Seiten={buch.pages}, Datum={buch.finished_date}")

    neuer_titel = input("Neuer Titel (leer lassen = unverändert): ").strip()
    neuer_autor = input("Neuer Autor (leer lassen = unverändert): ").strip()
    neuer_pages = input("Neue Seitenzahl (leer lassen = unverändert): ").strip()
    neuer_date = input("Neues Fertigstellungsdatum (YYYY-MM-DD, leer lassen = unverändert): ").strip()

    if neuer_titel:
        buch.title = neuer_titel
    if neuer_autor:
        buch.author = neuer_autor
    if neuer_pages:
        try:
            buch.pages = int(neuer_pages)
        except ValueError:
            print("Seitenzahl ungültig, bleibt unverändert.")
    if neuer_date:
        try:
            buch.finished_date = datetime.datetime.strptime(neuer_date, "%Y-%m-%d").date()
        except ValueError:
            print("Datum ungültig, bleibt unverändert.")

    session.commit()
    print(f"Buch-ID {buch.id} wurde aktualisiert.")

def gesamtseiten_anzeigen(session):
    gesamt_seiten = session.query(func.sum(Book.pages)).scalar()
    if gesamt_seiten is None:
        gesamt_seiten = 0
    print(f"\nGesamtanzahl der gelesenen Seiten: {gesamt_seiten}")

def main():
    init_db()
    session = SessionLocal()

    while True:
        print("\nOptionen:")
        print("1 - Neues Buch hinzufügen")
        print("2 - Alle Bücher anzeigen")
        print("3 - Buch suchen")
        print("4 - Buch aendern")
        print("5 - Gesamtseitenzahl anzeigen")
        print("6 - Beenden")
        auswahl = input("Auswahl: ").strip()

        if auswahl == "1":
            buch = eingabe_buch()
            session.add(buch)
            session.commit()
            print(f"Buch '{buch.title}' hinzugefügt!")
        elif auswahl == "2":
            print("\nBisher gespeicherte Bücher:")
            for book in session.query(Book).all():
                print(f"{book.id}: {book.title} von {book.author}, {book.pages} Seiten, beendet am {book.finished_date}")
        elif auswahl == "3":
            suche_buch(session)
        elif auswahl == "4":
            buch_aendern_mit_suche(session)
        elif auswahl == "5":
            gesamtseiten_anzeigen(session)
        elif auswahl == "6":
            print("Programm beendet.")
            break
        else:
            print("Ungültige Auswahl, bitte 1, 2 oder 3 eingeben.")

    session.close()

if __name__ == "__main__":
    main()
