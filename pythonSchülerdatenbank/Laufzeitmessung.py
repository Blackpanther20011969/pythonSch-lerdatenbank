import time
import math

# Funktion zum Einlesen der Datei
def lese_datei():
    einlesen = []
    with open( "data.txt") as file:
        for line in file:
            einlesen.append( line.strip())  # Entferne Leerzeichen und \n
    return einlesen


# Funktion zum Speichern der Liste in die Datei
def schreibe_datei(Schuelerlist):
    with open("data.txt", "w") as file:
        for nummer in Schuelerlist:
            file.write(nummer + "\n" )


# Funktion, um zu prüfen, ob eine bestimmte Schülernummer in der Liste vorhanden ist
def suche_nummer(Schuelerlist,nummer):
    start_time = time.time() # Zeitmessung beginnt
    if str ( nummer ) in Schuelerlist :
        end_time = time.time ()  # Zeitmessung endet
        print ( f"Schülernummer {nummer} gefunden. Suchzeit: {end_time - start_time:.6f} Sekunden." )
    else :
        end_time = time.time ()
        print ( f"Schülernummer {nummer} nicht gefunden. Suchzeit: {end_time - start_time:.6f} Sekunden." )


# Funktion zum Hinzufügen einer neuen Schülernummer
def hinzufuegen_nummer (Schuelerlist, nummer) :
    if str ( nummer ) not in Schuelerlist :
        Schuelerlist.append ( str ( nummer ) )
        print ( f"Schülernummer {nummer} wurde hinzugefügt." )
        schreibe_datei ( Schuelerlist )  # Aktualisiere die Datei
    else :
        print ( f"Schülernummer {nummer} existiert bereits." )


# Funktion zum Löschen einer Schülernummer
def loesche_nummer (Schuelerlist, nummer) :
    if str ( nummer ) in Schuelerlist :
        Schuelerlist.remove ( str ( nummer ) )
        print ( f"Schülernummer {nummer} wurde gelöscht." )
        schreibe_datei ( Schuelerlist )  # Aktualisiere die Datei
    else :
        print ( f"Schülernummer {nummer} nicht gefunden, daher nicht gelöscht." )

# Funktion für die binäre Suche
def binaereSuche(Schuelerlist, nummer, low=0, high=None):
    # Initialisiere 'high' beim ersten Aufruf
    if high is None:
        high = len(Schuelerlist) - 1

    # Wenn die Liste leer ist oder der Bereich erschöpft, Zahl nicht gefunden
    if low > high:
        print(f"Schülernummer {nummer} nicht gefunden.")
        return None

    # Berechne das mittlere Element
    mid = (low + high) // 2

    # Wenn das mittlere Element die gesuchte Nummer ist
    if Schuelerlist[mid] == str(nummer):
        print(f"Schülernummer {nummer} gefunden an Position {mid}.")
        return mid

    # Wenn die gesuchte Nummer kleiner ist als das mittlere Element, links weitersuchen
    elif nummer < int(Schuelerlist[mid]):
        return binaereSuche(Schuelerlist, nummer, low, mid - 1)

    # Wenn die gesuchte Nummer größer ist, rechts weitersuchen
    else:
        return binaereSuche(Schuelerlist, nummer, mid + 1, high)

# Hauptfunktion
def main():
    # Datei einlesen
    Schuelerlist = lese_datei()

    # Wandle alle Nummern der Liste in Integer um und sortiere sie
    Schuelerlist.sort(key=int)

    # Beispielsuche: Suche nach Schülernummern mit binärer Suche
    suchnummern = [8889, 5755, 9956, 1077]
    for nummer in suchnummern:
        binaereSuche(Schuelerlist, nummer)

# Aufruf der Hauptfunktion (dieser Aufruf wird im Notebook auskommentiert)
main()
