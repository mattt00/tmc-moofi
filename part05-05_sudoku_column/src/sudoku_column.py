def column_correct(sudoku: list, column_no: int):
    # checkedList = []
    
    # for i in range(len(sudoku)):
    #     number = sudoku[i][column_no]
        
    #     if number != 0:
    #         if number in checkedList:
    #             return False
            
    #         checkedList.append(number)
            
















            
    # return True

    checked_list = []

    for items in sudoku:
        if items[column_no] in checked_list and items != 0:
            return False
        else:
            checked_list.append(items)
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

    print(column_correct(sudoku, 0))
    print(column_correct(sudoku, 1))
        
        
        

