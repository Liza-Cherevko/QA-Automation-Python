import unittest
from lesson_13.homeworks import func_2, Rhombus, Student, find_car, sum_calculation_01

class TestFunc2(unittest.TestCase):

    # Позитивный тест: обычные целые числа
    def test_positive_numbers(self):
        self.assertEqual(
            func_2(['1,2,3,4']),
            [10]
        )

    # Проверка нескольких строк
    def test_multiple_strings(self):
        self.assertEqual(
            func_2(['1,2,3', '4,5,6']),
            [6, 15]
        )

    # Проверка отрицательных чисел
    def test_negative_numbers(self):
        self.assertEqual(
            func_2(['-1,-2,-3']),
            [-6]
        )

    # Проверка нулей
    def test_zeros(self):
        self.assertEqual(
            func_2(['0,0,0']),
            [0]
        )

    # Проверка некорректных символов
    def test_invalid_values(self):
        self.assertEqual(
            func_2(['qwerty1,2,3']),
            ['Не можу це зробити!']
        )

    # Проверка смешанного списка
    def test_mixed_values(self):
        self.assertEqual(
            func_2(['1,2,3', 'hello,world', '4,5']),
            [6, 'Не можу це зробити!', 9]
        )

class TestRhombus(unittest.TestCase):

    # 1. Сторона больше нуля — объект создаётся
    def test_valid_side(self):
        rhombus = Rhombus(5, 60)
        self.assertEqual(rhombus.side_a, 5)

    # 2. Сторона равна нулю — ошибка
    def test_side_zero(self):
        with self.assertRaises(ValueError):
            Rhombus(0, 60)

    # 3. Сторона меньше нуля — ошибка
    def test_negative_side(self):
        with self.assertRaises(ValueError):
            Rhombus(-5, 60)

    # 4. Угол corner_a равен нулю — ошибка
    def test_corner_a_zero(self):
        with self.assertRaises(ValueError):
            Rhombus(5, 0)

    # 5. Угол corner_a равен 180 — ошибка
    def test_corner_a_180(self):
        with self.assertRaises(ValueError):
            Rhombus(5, 180)

    # 6. Угол corner_b равен нулю — ошибка
    def test_corner_b_zero(self):
        rhombus = Rhombus(5, 60)

        with self.assertRaises(ValueError):
            rhombus.corner_b = 0

    # 7. Угол corner_b равен 180 — ошибка
    def test_corner_b_180(self):
        rhombus = Rhombus(5, 60)

        with self.assertRaises(ValueError):
            rhombus.corner_b = 180

class TestStudent(unittest.TestCase):

    # 1. Проверяем создание объекта
    def test_create_student(self):
        student = Student()
        self.assertIsInstance(student, Student)

    # 2. Проверяем установку имени
    def test_set_student_name(self):
        student = Student()
        student.set_student_data('Liza', 'Cherevko', 26, 95)

        self.assertEqual(student.name, 'Liza')

    # 3. Проверяем установку фамилии
    def test_set_student_surname(self):
        student = Student()
        student.set_student_data('Liza', 'Cherevko', 26, 95)

        self.assertEqual(student.surname, 'Cherevko')

    # 4. Проверяем установку возраста
    def test_set_student_age(self):
        student = Student()
        student.set_student_data('Liza', 'Cherevko', 26, 95)

        self.assertEqual(student.age, 26)

    # 5. Проверяем установку средней оценки
    def test_set_average_score(self):
        student = Student()
        student.set_student_data('Liza', 'Cherevko', 26, 95)

        self.assertEqual(student.average_score, 95)

    # 6. Проверяем изменение средней оценки
    def test_new_average_score(self):
        student = Student()
        student.set_student_data('Liza', 'Cherevko', 26, 95)
        student.new_average_score(100)

        self.assertEqual(student.average_score, 100)

    # 7. Проверяем повторное изменение оценки
    def test_update_average_score(self):
        student = Student()
        student.set_student_data('Liza', 'Cherevko', 26, 95)

        student.new_average_score(90)
        student.new_average_score(85)

        self.assertEqual(student.average_score, 85)

class TestFindCar(unittest.TestCase):

    # 1. Проверяем, что функция возвращает список
    def test_result_is_list(self):
        result = find_car(2016, 1.5, 30000)
        self.assertIsInstance(result, list)

    # 2. Проверяем, что автомобилей не больше 5
    def test_max_five_cars(self):
        result = find_car(2016, 1.5, 30000)
        self.assertLessEqual(len(result), 5)

    # 3. Проверяем сортировку по цене
    def test_sort_by_price(self):
        result = find_car(2016, 1.5, 30000)
        prices = [car[1][4] for car in result]

        self.assertEqual(prices, sorted(prices))

    # 4. Проверяем, что функция не находит автомобили,
    # если год выпуска больше всех доступных
    def test_no_cars_found(self):
        result = find_car(3000, 1.5, 30000)

        self.assertEqual(result, [])    

class TestSumCalculation(unittest.TestCase):

    # 1. Сложение положительных чисел
    def test_positive_numbers(self):
        self.assertEqual(sum_calculation_01(5, 10), 15)

    # 2. Сложение отрицательных чисел
    def test_negative_numbers(self):
        self.assertEqual(sum_calculation_01(-5, -10), -15)

    # 3. Сложение с нулём
    def test_zero(self):
        self.assertEqual(sum_calculation_01(5, 0), 5)

    # 4. Сложение положительного и отрицательного числа
    def test_positive_and_negative(self):
        self.assertEqual(sum_calculation_01(10, -5), 5)

    # 5. Сложение дробных чисел
    def test_float_numbers(self):
        self.assertAlmostEqual(sum_calculation_01(2.5, 3.5), 6.0)


if __name__ == '__main__':
    unittest.main()










