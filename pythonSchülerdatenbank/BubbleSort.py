"""
Bubble Sort vergleicht benachbarte Elemente und vertauscht sie, wenn sie in der falschen Reihenfolge sind.
Dieser Vorgang wiederholt sich für alle Elemente, bis die Liste vollständig sortiert ist.
Übungsaufgabe:

Schreibe den Bubble Sort Algorithmus und sortiere die Liste: [8889, 5755, 9956, 1077, 1234, 4321].

    Code: Implementiere den obigen Code.
    Aufgabe: Zeige alle Zwischenschritte nach jedem Durchgang.
"""
def bubble_sort(array):
    n = len(array)
    # Durch alle Elemente des Arrays iterieren
    for i in range(n):  # i für jeden Durchlauf von 0 bis n-1
        swapped = False
        for j in range(0, n-i-1):  # n-i-1, weil die letzten i Elemente schon sortiert sind
            if array[j] > array[j+1]:
                # Wenn das aktuelle Element größer ist als das nächste, tauschen
                array[j], array[j+1] = array[j+1], array[j]
                swapped = True
        # Zeige die Liste nach jedem Durchlauf
        print(f"Zwischenschritt nach Durchlauf {i + 1}: {array}")
        # Wenn in einem Durchgang keine Vertauschung stattfand, ist die Liste sortiert
        if not swapped:
            break
    return array

# Übungsaufgabe für Bubble Sort:
array = [8889, 5755, 9956, 1077, 1234, 4321]
sorted_array = bubble_sort(array)
print(f"Sortierte Liste (Bubble Sort): {sorted_array}")

""""""


