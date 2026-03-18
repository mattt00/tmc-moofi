name = input("Whom should I sign this to:")

location = input("Where shall I save it:")

to_print = (f"Hi {name}, we hope you enjoy learning Python with us! Best, Mooc.fi Team")

with open(f"{location}", "w") as my_file:
    my_file.write(to_print)
