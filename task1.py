''' task 1
def check(z):
  if z % 2 == 0:
    return True
  else:
    return False
x = int(input("Enter x"))
summ = 0
while x != -1:
  summ += x
  x = int(input("Enter x"))
if check(summ):
  print("Cut eded")
else:
  print("Tek eded")
  '''
''' Task 2
def check(a , b):
  if (a // b) % 2 == 0:
    return True
  else:
    return False
a = int(input("Enter a:"))
b = int(input("Enter b:"))
print( check(a,b))
'''
''' Task 3
def f(n,k):
    return True if k ** k == n else False
n = int(input("Enter the number: "))
k = int(input("Enter the number: "))
print(f(n,k))
'''
''' Task 4
def check(p):
    for i in range (1, p // 2 +1):
        hasil = i * (i + 1)
        if p == hasil :
            return f"{p} pronic ededdir"
    return f"{p} heteromecic ededdir"
p = int(input("Enter the number: "))
print(check(p))
'''
''' Task 5
def length(n):
    s = 0
    copy_n = n
    n = abs(n)
    while n > 0:
        n = n // 10
        s = s + 1
    return f"{copy_n} reqemlerinin sayi: {s}"
num = float(input("Enter the number: "))
print(length(num))
'''
''' Task 6
def length(x):
    s = 0
    while x > 0:
        x = x // 10
        s = s + 1
    return s
eded = int(input("eded daxil edin: "))
l = length(eded)
def dis(n):
    k = 0
    pre_n = n
    global leng
    while n > 0:
        k = k + (n % 10) ** leng
        l = l - 1
        n = n // 10
    return f"{pre_n} disariumdur" if pre_n == k else f"{pre_n} disarium deyil"
print(dis(eded))
'''
''' Task 7
def f(x):
    return f"{x} curzondur" if (2 ** x + 1) % (2 * x + 1) == 0 else f"{x} curzon deyil"
eded = int(input("eded daxil edin: "))
print(f(eded))
'''
''' Task 8
def kempner(n):
    f = 1
    m = 1
    while True:
        f *= m
        if f % n == 0:
            return m
        m +=  1
number = int(input("eded daxil edin: "))
print(kempner(number))
'''
''' Task 9
def sum_digit(x):
    s = 0
    while x > 0:
        s = s + x % 10
        x = x // 10
    return s
def sade(n):
    s = 0
    for i in range (1,n):
        if n % i == 0:
            s = s + 1
    return True if s == 1 else False
eded = int(input("eded daxil edin: "))
if sade(eded // sum_digit(eded)):
    print(f"{eded} morandir")
else:
    print(f"{eded} non-morandir")
'''
''' Task 10
def digits_sum(x):
    last = x % 10  
    while x > 0:
        first = x % 10
        x //= 10
    return last + first
x = int(input("Enter x:"))
if digits_sum(x)**(1/2) > 3:
    print("True")
else:
    print("False")
'''
''' Task 11
def check(x,y):   #42 16 
    while x != y:
        if x > y:
            x = x - y
        else:
            y = y - x
    return True if x == 1 else False 
x = int(input("Enter x:"))
y = int(input("Enter y:"))
if  check(x , y):
    print(f"{x} ve {y} qarsiliqli sade ededdir")
else:
    print(f"{x} ve {y} qarsiliqli sade eded deyil")
'''
''' Task 12
def sade(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
def f(n):
    say = 0
    uzunluq = 0
    pre_n = n
    while n > 0:
        if sade(n // 10):
            say = say + 1
        uzunluq = uzunluq + 1
        n = n // 10
    return f"{pre_n} hiper-sadedir" if (uzunluq - 1) == say and sade(eded)==True else f"{pre_n} hiper-sade deyil"
eded = int(input("eded daxil edin: "))
print(f(eded))
'''
''' Task 13
def ebob(a , b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a 
    return a
def ekob(a , b ):
    return a * b // ebob(a , b)
a = int(input("Enter a:"))
b= int(input("Enter b:"))
print(f"EBOB({a},{b})={ebob(a,b)} EKOB({a},{b})={ekob(a,b)}")  
'''
''' Task 14
def placement(a , b , c):
    if a > b and a > c:
        if b > c:
            return f"{c} {b} {a}"
        else:
            return f"{b} {c} {a}"
    elif c > b and c > a:
        if b > a:
            return f"{a} {b} {c}"
        else:
            return f"{b} {a} {c }"
    else:
        if a > c:
            return f"{c} {a} {b}"
        else:
            return f"{a} {c} {b}"
a = int(input("Enter a:"))
b = int(input("Enter b:"))
c = int(input("Enter c:"))
print(placement(a,b,c))
'''
''' Task 15
def check(m,n):
    copy_m, copy_n = m, n
    while m != n:
        if m > n:
            m = m - n
        else:
            n = n - m
    ebob = m
    return f"{copy_m // ebob}/{copy_n // ebob}"
m = int(input("suret daxil edin: "))
n = int(input("mexrec daxil edin: "))
print(check(m,n))
'''
''' Task 16
def reverse(x):
    revers = 0
    while x > 0:
        k = x % 10
        revers = revers * 10 + k 
        x //= 10
    return revers
x = int(input("Enter x:"))
print(reverse(x))
'''
