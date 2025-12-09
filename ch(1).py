mylist = [40, 50,60]
print(id(mylist))
mylist.append(70)
print(id(mylist))

print("#" * 50)

def square(x) :
    return x*x
import dis 
dis.dis(square)
def multiply(a,b) :
    return a*b
dis.dis(multiply)

print("#" * 50)

data = 39
print(type(data))

data = [50,50,40]
print(type(data))

data = "khaled " 
print(type(data))





