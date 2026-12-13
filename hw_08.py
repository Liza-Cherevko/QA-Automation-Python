# 1
def multiplication_table(number):
    multiplier = 1
    while multiplier * number < 25:
        if number <= 0:
            break
        result = multiplier * number
        print(str(number) + 'x' + str(multiplier) + '=' + str(result))
        multiplier += 1


# 2
def sum_calculation(n1, n2):
    result = n1 + n2
    print(result)


# 3
num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]


def num_list_calc(test_list):
    result = sum(test_list) / len(test_list)
    print(result)


# 4
def revert_function(agr):
    result = str(agr)
    print(''.join(reversed(result)))


# 5
word_list = [
    'Liza', 'Test', 'Hello World!',
    'Some Text with ! ! !',
    'The Longest word in this List'
]


def longest_word(test_word_list):
    longest_word = test_word_list[0]
    for word in test_word_list:
        if len(longest_word) < len(word):
            longest_word = word
    print(longest_word)


# 6
str1 = "The quick brown fox jumps over the lazy dog"
str2 = "cat"


def find_substring(str1, str2):
    result = str1.find(str2)
    return result


# 7
def multiplication_table_01(number):
    multiplier = 1
    results = []

    while multiplier * number < 25:
        result = multiplier * number
        result = str(number) + 'x' + str(multiplier) + '=' + str(result)
        results.append(result)
        multiplier += 1

    return results


# 8
def sum_calculation_01(n1, n2):
    result = n1 + n2
    return result


# 9
def longest_word_01(test_word_list):
    longest_word = test_word_list[0]

    for word in test_word_list:
        if len(longest_word) < len(word):
            longest_word = word

    return longest_word


# 10
def num_list_calc_01(test_list):
    result = sum(test_list) / len(test_list)
    return result


# Вызовы функций только при непосредственном запуске файла
if __name__ == '__main__':
    multiplication_table(3)
    sum_calculation(3, 7)
    num_list_calc(num_list)

    revert_function('Test')
    revert_function(34678)

    longest_word(word_list)

    print(find_substring(str1, str2))
    print(multiplication_table_01(3))
    print(sum_calculation_01(1, 12))
    print(longest_word_01(word_list))
    print(num_list_calc_01(num_list))