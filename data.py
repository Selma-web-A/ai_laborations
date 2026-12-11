import random
from unicodedata import name

def create_data(amount):
    listOfData = []

    for i in range(amount):
        number = random.randint(1, 50)
        listOfData.append(number)

    return listOfData

def datalista ():
    data = [10, 10, 20, 30, 30, 30, 40]
    return data


def fruktlista (name):
    frukt = ["Äpple, Apelsin, Kiwi"]
    
    for i in(name):
        number = random.randint(1, 10)
        frukt.append(number)

    return frukt

def create_säng_pris():
    säng_pris = [1000, 25000, 15, 10007]
    return säng_pris

import numpy as np
def get_gaming_hours():
    gaming_hours = np.random.randint(0, 26, 100)
    return gaming_hours