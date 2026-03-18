def largest():
    with open("numbers.txt") as new_file:
        largest_number = 0

        for number in new_file:
            int_number = int(number)
            if int_number > largest_number:
                    largest_number = int_number
        return largest_number  



if __name__ == "__main__":
    print(largest())