
class Train:
  def __init__(self):
    self.train=[Wagon(is_locomotive=True)]

class Wagon:
  def __init__(self, is_locomotive:bool=False):
    self.is_locomotive = is_locomotive


train_1=Train()
print(train_1.train[0].is_locomotive)