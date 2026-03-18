import math as m

def student_points():
    exam_and_exercises_list = []
    while True:

        exam_and_exercises = input("Exam points and exercises completed:")
        if exam_and_exercises == "":
            return exam_and_exercises_list

        else:
            exam_and_exercises = exam_and_exercises.split()
            exam_and_exercises_list.append(exam_and_exercises)




    


def transform_exercise_points(lista):
    lista_punktow = []
    for i in lista:
        jebac_psa =     lista[0][i]
        print(jebac_psa)
# tutaj dziala juz cos XD teraz trzeba ta liczbe przerobic na cyfry od 0-10, w taki sposob ze np 12 to 1pkt, 28 to 2pkt, 83 to 8pkt
        
        podzielona_juz = float(jebac_psa) / 10 
        podzielona_juz = m.floor(podzielona_juz)
        lista_punktow.append(podzielona_juz)
    return lista_punktow

print(transform_exercise_points(student_points()))

