user_pressed_3 = True
phone_book = {}

while user_pressed_3 == True:
    user_menu_option = input("command (1 search, 2 add, 3 quit):")
    
    
    if user_menu_option == "1":
        # phone_name = input("name: ")
        # for i in phone_book:
        #     if i == phone_name:
        #         print(phone_number)
        #     else:
        #         print("F")

        phone_name = input("name: ")
        if phone_name in phone_book:
            print(phone_book[phone_name])
        else:
            print("no number")


    if user_menu_option == "2":
        phone_name = input("name: ")
        phone_number = input("number: ")
        print("ok!")
        phone_book[phone_name] = phone_number

        # phone_book[phone_name] = 
        #adding number
    # if phone_name == phone_book[phone_name]:
    #     print("pies cie jebal")
    # phone_book[phone_name] = phone_number
    # print(phone_book)


    if user_menu_option == "3":
        print("quitting...")
        user_pressed_3 = False


    if user_menu_option =="4":
        print(phone_book)