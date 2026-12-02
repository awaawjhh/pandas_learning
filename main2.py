# Введение в анализ данных
import pandas as pd
from pandas import date_range

data1 = pd.read_csv("data.csv", delimiter=";")
choose = int(input("1 если хотите вывести список\n"
                   "2 если хотите добавить в ячейку значение\n"
                   "3 если хотите удалить значение из ячейки\n"))

def add():
    column = int(input("введите столбец в который вы хотите добавить значение (отсчёт с нуля)\n"))
    row = int(input("введите строку(отсчёт с нуля)\n"))
    file = int(input("введите что вы хотите добавить\n"))
    data1.iat[row, column] = file
if choose == 1:
    print(data1)
elif choose == 2:
    add()