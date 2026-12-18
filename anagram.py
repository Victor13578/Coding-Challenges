def isAnagram(first_word, second_word):
    first_word = first_word.lower()
    second_word = second_word.lower()
    if first_word != second_word and sorted(first_word) == sorted(second_word): # el sorted() ordena las letras de cada palabra alfabéticamente.
        return True
    else:
        return False
        
first_word = input("Enter first word: ")
second_word = input("Enter second word: ")
print(isAnagram(first_word, second_word)) 
# en el print se pone first_word y second_word porque son parametros de entrada, para poder ser comparadas en la funcion isAnagram.