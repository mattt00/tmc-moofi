def histogram(word):
    letters = []
    for i in word:
        letters.append(i)
    dict1 = {}
    for j in letters:
        if j not in dict1:
            dict1[j] = 0
        dict1[j] += 1
    for x in dict1:
        print(x, dict1[x] * "*")       
    

# for word in my_list:
#         # if the word is not yet in the dictionary, initialize the value to zero
#         if word not in words:
#             words[word] = 0
#         # increment the value
#         words[word] += 1
#     return words
if __name__ == "__main__":

    histogram("statistically")