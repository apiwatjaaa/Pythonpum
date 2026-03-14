number = input()
symbol = input()

num_reverse = number[::-1]

if symbol == '+':
    result = int(number) + int(num_reverse)
    print(f'{number} + {int(num_reverse)} = {result}')
elif symbol == '*':
    result = int(number) * int(num_reverse)
    print(f'{number} * {int(num_reverse)} = {result}')


