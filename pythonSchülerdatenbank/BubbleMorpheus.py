import random
import time

# Beispielhafte Datei-Einlesefunktion
def lese_schuelernummern ( ):
    Schuelerlist = []
    with open ( "data.txt" ) as read :
        for line in read :
            nummer = int ( line.strip () )  # Entferne \n und konvertiere in Integer
            Schuelerlist.append ( nummer )
    return Schuelerlist


# Suchfunktion für eine Schülernummer
def suche_nummer (Schuelerlist, nummer) :
    for i in range ( len ( Schuelerlist ) ) :
        if Schuelerlist[i] == nummer :
            return True
    return False


# Bestimme die Laufzeit für 30 Suchen
def bestimme_laufzeit (Schuelerlist, suchnummern) :
    for nummer in suchnummern :
        start_time = time.time ()
        for _ in range ( 30 ) :  # 20 Mal nach jeder Nummer suchen
            suche_nummer ( Schuelerlist, nummer )
        end_time = time.time ()
        print ( f"Zeit für 20 Suchen der Nummer {nummer}: {end_time - start_time:.5f} Sekunden" )

    # Funktion zum Einlesen der Datei


"""

Übung 1: Verarbeitung von Schülernummern aus einer Datei

1. Aufgabe: Schreibe eine Funktion, die eine Datei einliest, in der Schülernummern zeilenweise gespeichert sind. 
Die Funktion soll die Datei zeilenweise verarbeiten, die Schülernummern extrahieren und in einer Liste speichern.
 Achte darauf, Leerzeichen und Zeilenumbrüche korrekt zu entfernen.
"""
def lese_datei():
    einlesen = []
    with open("data.txt") as file:
        for line in file:
            einlesen.append(line.strip())  # Entferne Leerzeichen und \n
    return einlesen

# Funktion, um zu prüfen, ob eine bestimmte Schülernummer in der Liste vorhanden ist


 # Hauptfunktion

"""
2. Erweiterung: Implementiere eine Funktion, die prüft, ob eine bestimmte Schülernummer in der Liste vorhanden ist.
 Gib "Gefunden" oder "Nicht gefunden" aus.
"""
def suche_nummer(Schuelerlist, nummer):
    # Konvertiere nummer zu String, um sicherzustellen, dass der Vergleich korrekt ist
    if str(nummer) in Schuelerlist:
        print(f"Schülernummer {nummer} gefunden.")
    else:
        print(f"Schülernummer {nummer} nicht gefunden.")


def main ( ) :
    Schuelerlist = lese_datei ()  # Datei einlesen und in Liste speichern
    print ( "Eingelesene Schülernummern:", Schuelerlist )
    # Liste der Schülernummern, nach denen gesucht werden soll
    suchnummern = [8889, 5755, 9956, 1077]

    # Suche jede Nummer in der Liste und gib das Ergebnis aus
    for nummer in suchnummern :
        suche_nummer ( Schuelerlist, nummer )

main ()


"""
Du könntest z. B. die Leistung für sehr große Listen testen, indem du die Laufzeiten für das 
Suchen der Schülernummern misst, oder du könntest das Programm erweitern,
 um zusätzliche Funktionen wie das Hinzufügen oder Löschen von Schülernummern zu integrieren.

https://schuljahr.inf-schule.de/2019-20/algorithmen/suchbaeume/objektsuche/eigenesuche

"""




