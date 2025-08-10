import time
import random
def bubble_sort (unsorted_list) :
    for i in range ( len ( unsorted_list ) ) :
        for j in range ( 0,
                         len (
                             unsorted_list ) - 1 - i ) :  # n ist länge der liste - 1 bedeutet, ein kürzer als die liste laufen, ansonsten Fehler
            if unsorted_list[j + 1] :  # wenn an der stelle j ie unsortierte liste größer ist als dann
                unsorted_list[j], unsorted_list[j + 1] = unsorted_list[j + 1], unsorted_list[j]
    return unsorted_list


# Hauptprogramm
if __name__ == "__main__" :
    # Erzeuge eine zufällige Liste mit 10 Zahlen zwischen 0 und 999
    l = [random.randint ( 0, 999 ) for i in range ( 50 )]
    print ( f"Unsortierte Liste: {l}")

    # Zeitmessung starten
    start = time.time()

    # Sortiere die Liste mit Bubble Sort
    sorted_list = bubble_sort(l)

    # Zeitmessung beenden
    end = time.time ()

    # Zeige die sortierte Liste und die benötigte Zeit
    print ( f"Sortierte Liste: {sorted_list}" )
    print ( f"Sortierzeit: {end - start} Sekunden")

