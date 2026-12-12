list_1= ['1,2,3,4', '1,2,3,4,50', 'qwerty1,2,3']




def func_2(list_num):
    result = []

    for i in list_num:
        numbers = i.split(',')
        total = 0
        try:
            for num in numbers:
                total += int(num)
            result.append(total)
        except ValueError:
            result.append('Не можу це зробити!')
          
    return result


print(func_2(list_1))