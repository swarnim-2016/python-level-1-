def travel(dis,speed):
    return dis/speed
print(travel(200,10))

x=lambda n,r:n/r
print(x(23232323233232243251,675))


def total(price,delivery,quanty):
    return price*quanty+delivery
print(total(12,23,45))

x=lambda n,m,b:n*m+b
print(x(12,23,45))








def m(t,tot):
    return t*tot
print(m(23,123))

w=lambda n,m:n*m
print(w(23,45))



def b(w,e):
    return w*e/2
print(b(6,4))

w=lambda w,e:w*e/2
print(w(6,4))

def oe(n):
    if n%2==0:
        return "even"
    else:
        return "odd"
print(oe(10))
x=lambda n:"even" if n%2==0 else "odd"    
print(x(10))
def f(n):
    if n>=60:
        return"pass"
    else:
        return"fail"
print(f(3))    
a=lambda n:"pass"if n>=60 else "fail"    
print(a(3))

def a(t):
    if t>=50:
        return "free"
    else:
        return"pay100000000000000000"
print(a(1529483))
w=lambda n:"free" if n>=50 else "pay"
print(w(23))     