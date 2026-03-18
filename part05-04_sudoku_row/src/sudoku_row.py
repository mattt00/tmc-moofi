def row_correct(sudoku, row_no):
    # checkedList = []
    
    # selected_row = sudoku[row_no]

    # for number in selected_row:
    #     if number != 0:
    #         if number in checkedList:
    #             return False  
            
    #         checkedList.append(number)
            
    # return True
    


    checked_items = []

    selected_row = sudoku[row_no]
    
    for number in selected_row:
        if number in checked_items and number != 0:
            return False
        else:
            checked_items.append(number)
    return True







if __name__ == "__main__":
    sudoku = [
    [9, 0, 0, 0, 8, 0, 3, 0, 0],
    [2, 0, 0, 2, 5, 0, 7, 0, 0],
    [0, 2, 0, 3, 0, 0, 0, 0, 4],
    [2, 9, 4, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 7, 3, 0, 5, 6, 0],
    [7, 0, 5, 0, 6, 0, 4, 0, 0],
    [0, 0, 7, 8, 0, 3, 9, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 2]
    ]

    print(row_correct(sudoku, 0))
    print(row_correct(sudoku, 1))