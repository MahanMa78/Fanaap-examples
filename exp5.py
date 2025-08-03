# TODO: for give strings from users---> strings = input("please enter some words: ")
strings = "machin learning is fun"


def revesed_words(string):
    reversed = ' '.join(string.split()[::-1])
    return reversed


print(revesed_words(strings))