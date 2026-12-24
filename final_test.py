numbers = [15, 25, 40, 10, 50]


def function_for_numbers(numbers):
    print(numbers[0])
    print(numbers[-1])
    print(len(numbers))
    for num in numbers:
        print(num)


# function_for_numbers(numbers)

user = {"name": "Anna", "age": 25, "city": "Kyiv", "is_active": True}


def function_for_users(user):
    print(user["name"], user["age"])
    if "email" in user:
        print(True)
    else:
        print(False)
    for key, value in user.items():
        print(key, value)


# function_for_users(user)

products = [
    {"name": "iPhone", "price": 40000, "in_stock": True},
    {"name": "Samsung", "price": 25000, "in_stock": False},
    {"name": "MacBook", "price": 60000, "in_stock": True},
    {"name": "iPad", "price": 20000, "in_stock": True},
]


def analyze_products(products):
    in_stock_list = []
    in_stock_count = 0
    in_stock_total_amount = 0
    for product in products:
        if product["in_stock"] == True:
            in_stock_list.append(product)
    in_stock_count = len(in_stock_list)
    in_stock_total_amount = sum(product["price"] for product in in_stock_list)
    long_name_prooduct = max(products, key=lambda product: product["price"])

    return (in_stock_count, in_stock_total_amount, long_name_prooduct["name"])


# print(analyze_products(products))


employees = [
    {"name": "Anna", "salary": 1500, "department": "QA"},
    {"name": "John", "salary": 2500, "department": "Dev"},
    {"name": "Kate", "salary": 3000, "department": "QA"},
    {"name": "Peter", "salary": 2800, "department": "Dev"},
    {"name": "Maria", "salary": 2200, "department": "QA"},
]


def function_for_employees(employees):
    qa_list = []
    dev_list = []
    average_dev_salary = 0
    qa_count = 0
    for employee in employees:
        if employee["department"] == "QA":
            qa_list.append(employee)
        if employee["department"] == "Dev":
            dev_list.append(employee)

    qa_count = len(qa_list)
    average_dev_salary = sum(employee["salary"] for employee in dev_list) / len(
        dev_list
    )
    employee_with_max_salary = max(employees, key=lambda employee: employee["salary"])

    return (qa_count, average_dev_salary, employee_with_max_salary["name"])


# print(function_for_employees(employees))

users = [
    {"name": "Anna", "age": 25},
    {"name": "John", "age": 16},
    {"name": "Kate", "age": 30},
    {"name": "Peter", "age": 15},
]


def delete_users(users):
    for user in users:
        if user["age"] < 18:
            users.pop()
    return users


# print(delete_users(users))


class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category
