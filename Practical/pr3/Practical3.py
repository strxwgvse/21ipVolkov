#task 1

a=42
b=3.14159
c="Hello,Python!"
d=True
e=[1,2,3]
f=(4,5,6)
g={"name":"Alice","age":30}
h={7,8,9}
i=None
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))

#task2

my_list=[1,2,3]
print(my_list)
my_tuple=(1,2,3)
print(my_tuple)
my_string="cat"
print(my_string)
my_list[0]=100
print(my_list)

# my_tuple[0]=100   <- TypeError
# print(my_tuple)   
# my_string[0]="b"  <- TypeError
# print(my_string)  

#task3

try:
    num1=int(input('Enter first num: '))
    num2=int(input('Enter second num: '))
except ValueError:
    print('ValueError: Try to enter valid integer numbers')
else:
    print(f'{num1+num2} is sum')

#task4

type1=int()     # classic integer numbers
type2=float()   # for float numbers, if need in more accurate values (ex.- Physics)
type3=str()     # for text
type4=bool()    # boolean type (if need in only 2 answers - true and false)
type5=list()    # always can change
type6=tuple()   # X and Y coordinates are in fixed positions
type7=dict()    # unique ID similar as key in dictionary system 
type8=dict()    # list with key before value

#task5

shopping_list=['rice','apple','banana','meat']
shopping_list.append('eggs')
unique_items=shopping_list # due to similar items in both lists
