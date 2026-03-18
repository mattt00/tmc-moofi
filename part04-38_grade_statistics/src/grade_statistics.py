import math as m

def student_points():
    exam_and_exercises_list = []
    while True:
        exam_and_exercises = input("Exam points and exercises completed: ")
        if exam_and_exercises == "":
            return exam_and_exercises_list

        parts = exam_and_exercises.split()

        if len(parts) != 2:
            print("Podaj dokładnie dwie liczby.")
            continue

        if not parts[0].isdigit() or not parts[1].isdigit():
            print("Podaj tylko liczby.")
            continue

        exam_and_exercises_list.append(parts)

def get_exercise_points(lista):
    lista_punktow = []

    for i in lista:
        liczba_zadan = int(i[1])
        punkty_z_cwiczen = liczba_zadan // 10
        lista_punktow.append(punkty_z_cwiczen)

    return lista_punktow



def get_exam_points(lista):
    lista_exam = []

    for i in lista:
        liczba_zadan = int(i[0])
        lista_exam.append(liczba_zadan)

    return lista_exam



def add_points(exam_lista, exercise_lista):
    wynikson = []

    for i in range(len(exam_lista)):
        wynikson.append(exam_lista[i] + exercise_lista[i])

    return wynikson
def ocena(wynik, exam_points):
    lista_ocen = []

    for i in range(len(wynik)):
        if exam_points[i] < 10:
            lista_ocen.append(0)
        elif 0 <= wynik[i] <= 14:
            lista_ocen.append(0)
        elif 15 <= wynik[i] <= 17:
            lista_ocen.append(1)
        elif 18 <= wynik[i] <= 20:
            lista_ocen.append(2)
        elif 21 <= wynik[i] <= 23:
            lista_ocen.append(3)
        elif 24 <= wynik[i] <= 27:
            lista_ocen.append(4)
        elif 28 <= wynik[i] <= 30:
            lista_ocen.append(5)

    return lista_ocen
    

def print_out_grades(grade_list):
    grade5 = 0
    grade4 = 0
    grade3 = 0
    grade2 = 0
    grade1 = 0
    grade0 = 0

    for i in grade_list:
        if i == 0:
            grade0 += 1
        if i == 1:
            grade1 += 1
        if i == 2:
            grade2 += 1
        if i == 3:
            grade3 += 1
        if i == 4:
            grade4 += 1
        if i == 5:
            grade5 += 1
    print("Grade distribution:")
    print("5: "+"*"*grade5)
    print("4: "+"*"*grade4)
    print("3: "+"*"*grade3)
    print("2: "+"*"*grade2)
    print("1: "+"*"*grade1)
    print("0: "+"*"*grade0)
    
def points_average(average_points_list):
    srednia = 0 
    for i in average_points_list:
        srednia = i + srednia
    srednia = srednia / len(average_points_list)
    return srednia

def pass_percentage(student_grade_list):
    student_passed = 0
    student_failed = 0
    for i in student_grade_list:
        if i == 0:
            student_failed = student_failed + 1
        else:
            student_passed = student_passed + 1

    amount_of_students = student_passed +  student_failed
    how_many_pass = (student_passed / amount_of_students) * 100
     
    print(f"Pass percentage: {how_many_pass:.1f}")
data = student_points()
exercise_points = get_exercise_points(data)
exam_points = get_exam_points(data)
student_points_list = add_points(exercise_points,exam_points)
grade_list = ocena(student_points_list, exam_points)
srednia = points_average(student_points_list)




print("Statistics:")
print(f"Points average:",points_average(student_points_list))
pass_percentage(grade_list)
print_out_grades(grade_list)

