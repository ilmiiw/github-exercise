def getArea(wd, lt):
    ar = wd * lt
    return ar
# with a function
    
width= 10
lenght= 5
area= width * lenght
# no function

print(area, 'no function')
print(getArea(10, 10), 'is a return from getArea function') 
#print no 1 itu yang g pake function, jdi yang bagian ke dua
#print no 2 itu bagian nya yang def

# EXERCISE 2
import math
def getArea(wd, lt):
    ar = wd * lt
    return ar

def getName(nm):
    print('hello', nm)

def sayHello():
    print('hello good morning')

width= 10
lenght= 5
area= width * lenght

print(area, 'no function')
print(getArea(10, 10), 'is a return from getArea function') 
# kalo g ada kata print nya g akan ke print, soalnya function cuma return the value, kalo g ada printah print g akan ke print
getName('ilmi')
sayHello()

#NEW MATERIAL
#kalo mau manggil dari beda file, trs di masukin ke file kita pake nya 'IMPORT' tp harus di palig atas
# pyhton math

import math
print(math.factorial(5))
import math 
print(math.fma(5, 7, 6))

import random
print(random.randint(1, 10))
print(random.randrange(0,50,5))

a= 1
b= 3
bet = 1000
x = 1

if bet > 1000000:
    b = 100
if x == random.randint(a, b):
        print('you won', bet*2)
else:
        print('you lose')






