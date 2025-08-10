def insertion_sort(array):
    # Durch alle Elemente des Arrays iterieren
    for i in range(1, len(array)):
        key = array[i]
        # Verschiebe die Elemente, die größer sind als key, nach rechts
        j = i - 1
        while j >= 0 and array[j] > key:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = key
    return array

# Übungsaufgabe für Insertion Sort:
array = [5755, 9956, 8889, 1234, 1077, 4321]
sorted_array = insertion_sort(array)
print(f"Sortierte Liste (Insertion Sort): {sorted_array}")


"""
Übungsaufgabe:

Schreibe den Insertion Sort Algorithmus und sortiere die Liste: [5755, 9956, 8889, 1234, 1077, 4321].

    Code: Implementiere den obigen Code.
    Aufgabe: Zeige alle Zwischenschritte nach jedem Durchgang.
"""