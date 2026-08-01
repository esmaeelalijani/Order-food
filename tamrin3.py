import datetime as dt
class Food:
    def __init__(self, name, price, number):
        self.name = name
        self.price = price
        self.number = number
    def __str__(self):
        return self.name

class Order:
    def __init__(self, item, numfood):
        self.numfood = numfood
        self.item = item
        if self.numfood <= self.item.number:
            self.moshname = input('enter your name: ')
            self.call = input('enter your phone number: ')
            self.add = input('enter your address: ')
            item.number -= self.numfood
            self.date = dt.datetime.now()
            print("sefaresh sabt shod.")
        else:
            print('mojudi ghaza kafi nist.')
    def __str__(self):
        return '***** faktor ****** ' + "nam: "+ self.moshname + " ghaza: "+ self.item.name + 'gheymat vahed: ' + str(self.item.price) + " jam  kol: " + str(self.numfood * self.item.price) +" zman: " + str(self.date)
        

item1 = Food("pizza", 300, 2)
order1= Order(item1 , 2)
print(order1)
print('__________________________________________')
order2 = Order(item1, 1)

