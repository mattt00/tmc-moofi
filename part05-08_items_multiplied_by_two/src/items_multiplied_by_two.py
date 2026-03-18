def double_items(numbers):
    

    
    
    
    newList = numbers[:]
    d = [x * 2 for x in newList]  
    return d
    
    
    
    
    
    
    
if __name__ == "__main__":
    numbers = [2, 4, 5, 3, 11, -4]
    numbers_doubled = double_items(numbers)
    print("original:", numbers)
    print("doubled:", numbers_doubled)