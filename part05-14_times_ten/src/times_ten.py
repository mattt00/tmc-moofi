def times_ten(start_index,end_index):
    myDict = {}
    while start_index <= end_index:
        myDict[start_index] = (start_index*10)
        start_index +=1
    
    return myDict





if __name__ == "__main__":
    d = times_ten(3, 6)
    print(d)
