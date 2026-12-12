list_1 = ['10', '20', 'hello', '30', 'world']

def convert_numbers():
    convert_list=[]
    for i in list_1:
        try:
            convert_list.append(int(i))
        except ValueError: convert_list.append('Не можу перетворити в число!')
    return convert_list

#print(convert_numbers())


def divide_numbers(a,b):
    try: 
        return a/b
    except ZeroDivisionError:
        return 'Ділення на нуль неможливе!'
    except TypeError:
        return 'Неможливо виконати ділення, оскільки один з аргументів не є числом!'


    
#print(divide_numbers(10,2))
#print(divide_numbers(10,0))
#print(divide_numbers(10,'a'))



list_2 = [
    '10,20,30',
    '5,abc,10',
    '1,2,3,4',
    'hello,world'
]


def calculate_sum():
    my_list = []

    for i in list_2:
        numbers = i.split(',')
        total = 0

        try:
            for n in numbers:
                total += int(n)

            my_list.append(total)

        except ValueError:
            my_list.append('Error')

    return my_list

print(calculate_sum())