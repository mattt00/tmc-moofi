def filter_solutions():
    with open("solutions.csv") as new_file:
        correct = []
        incorrect = []
        for line in new_file:
            line = line.replace("\n", "")
            parts = line.split(";")
            name = parts[0]
            calculations = parts[1]
            final = parts[2]
            final = int(final)

            if eval(calculations) == final:
                # with open("correct.csv","w") as correct:
                #     correct.write(f"{name};{calculations};{final}")
                correct.append((f"{name};{calculations};{final}"))
            else:
                # with open("incorrect.csv","w") as incorrect:
                #     incorrect.write(f"{name};{calculations};{final}")
                incorrect.append((f"{name};{calculations};{final}"))

    with open("correct.csv","w") as correct_file:
        correct_file.writelines(correct)

    with open("incorrect.csv","w") as incorrect_file:
        incorrect_file.writelines(incorrect)
    
          



filter_solutions()