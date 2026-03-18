def read_fruits():
    with open("fruits.csv") as fruits_csv:
        fruits_dict = {}
        for fruit in fruits_csv:
            fruit = fruit.replace("\n", "")
            parts = fruit.split(";")
            # print(parts[0])
            # print(parts[1])
            fruits_dict[parts[0]] = float(parts[1])
        print("test")
    return fruits_dict






if __name__ == "__main__":
    print(read_fruits())