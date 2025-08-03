# numbers_list = [1,2,3,4,5,3,3,3,3,3] TODO >>for hardcoded list

numbers_list = []
print("Enter numbers (type 'done' when finished):")
while True:
    user_input = input("> ")
    if user_input.lower() == 'done':
        break
    try:
        num = int(user_input)
        numbers_list.append(num)
    except ValueError:
        print("Invalid input. Please enter a number or 'done'.")
print("The list of numbers is:", numbers_list)


def most_common(lst):
    return max(set(lst), key=lst.count)

print(most_common(numbers_list))