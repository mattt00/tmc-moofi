
tak = True
while tak:
    print("1 - add an entry, 2 - read entries, 0 - quit")

    user_input = input("Function:")
    if user_input == "1":
        diary_entry = input("Diary entry:")

        with open("diary.txt", "a") as diary:
            diary.write(f"{diary_entry}\n")
        print("Diary saved")
        
    
    if user_input == "2":
        print("Entries:")
        with open("diary.txt", "r") as diary:
            content = diary.read()
        print(content)




    if user_input == "0":

        print("Bye now!")
        tak = False


