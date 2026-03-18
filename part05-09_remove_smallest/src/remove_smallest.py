def remove_smallest(numbers):
    if not numbers:          # gdy lista jest pusta, nic nie rób
        return

    smallest = min(numbers)  # znajdź najmniejszą wartość [web:8]
    numbers.remove(smallest) # usuń pierwsze wystąpienie tej wartości z list
    


if __name__ == "__main__":
    numbers = [2, 4, 6, 1, 3, 5]
    remove_smallest(numbers)
    print(numbers)
