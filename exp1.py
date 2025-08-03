name = input("please enter a name:")


def change_name(name):
    """"
        a function to reverse a name
    """
    reverse_name = name[::-1]
    return reverse_name


print(change_name(name))   