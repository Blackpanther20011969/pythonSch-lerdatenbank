def selection_sort(array):
    n = len(array)
    # Durch alle Elemente des Arrays iterieren
    for i in range(n):
        # Das kleinste Element im unsortierten Teil finden
        min_index = i
        for j in range(i+1, n):
            if array[j] < array[min_index]:
                min_index = j
        # Tausche das gefundene minimale Element mit dem ersten Element
        array[i], array[min_index] = array[min_index], array[i]
    return array

# Übungsaufgabe für Selection Sort:
array = [4321, 8889, 1077, 5755, 9956, 1234]
sorted_array = selection_sort(array)
print(f"Sortierte Liste (Selection Sort): {sorted_array}")

"""
Übungsaufgabe:

Schreibe den Selection Sort Algorithmus und sortiere die Liste: [4321, 8889, 1077, 5755, 9956, 1234].

    Code: Implementiere den obigen Code.
    Aufgabe: Zeige alle Zwischenschritte nach jedem Durchgang.
"""