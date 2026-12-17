import unittest
import logging

logging.basicConfig(level=logging.INFO)


def sum_numbers(a,b):
    logging.info('Программа запущена')
    result= a+b
    logging.info(f"Результат сложения: {result}")
    return result

sum_numbers(1,2)

class TestMultiply(unittest.TestCase):

    def test_multiply(self):
        logging.info("Начинаем тест test_multiply")

        result = 5* 3

        logging.info(f"Получили результат: {result}")

        self.assertEqual(result, 15)

        logging.info("Тест успешно пройден")


if __name__ == "__main__":
    unittest.main()



def find_user(users, name):
    logging.info('начало поиска пользователя')
    logging.info(f'{name} пользователя, которого ищем')
    for user in users:
        if user == name:
         logging.info(f'Пользователь найден: {user}')
         return user
    logging.warning(f'Пользователь {name} не найден')
    return None

users=['Liza', 'Ann', 'Max', 'Asya', 'Alex', 'Pavel']
name ='Asya'

find_user(users, name)