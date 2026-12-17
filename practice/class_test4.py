import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


class BankAccount:
    def __init__(self, name, balance, status):
        self.name = name
        self.__balance = balance
        self.status = status

    def deposit(self, dep_sum):
        if dep_sum < 0:
            logging.error(f"Сумма депозита не может быть меньше 0")
            return "Error"
        elif dep_sum == 0:
            logging.warning(f"Сумма депозита не может быть меньше 0")
            return "WARNING"
        elif dep_sum > 0:
            logging.info(f"На дипозит положили такую сумму:{dep_sum}")
            self.__balance = dep_sum + self.__balance
            logging.info(f"Новая сумма депозита:{self.__balance}")
            return self.__balance

    def withdraw(self, removal_sum):
        if removal_sum <= 0:
            logging.error(f" депозита нельзя снять сумму равную 0")
            return "ERROR"
        elif removal_sum > self.__balance:
            logging.warning(f"Недостаточно денег на депозите")
            return "WARNING"
        elif removal_sum <= self.__balance:
            self.__balance = self.__balance - removal_sum
            logging.info(f"Новая сумма депозита:{self.__balance}")
            return self.__balance

    def get_balance(self):
        logging.info(f"Cумма депозита:{self.__balance}")
        return self.__balance


account = BankAccount("Liza", 1000, "active")

account.deposit(500)
account.deposit(200)
account.withdraw(300)
account.withdraw(0)
account.withdraw(40000)

account.get_balance()
