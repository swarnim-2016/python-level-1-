list=[12,23,3,2324,131]

def check(w):
    return w%3
def evenorodd(n):
    return"even"if n%2==0 else"odd"


l2=[]
l3=[]
for i in range(5):
    l2.append(check(list(i)))
    l3.append(evenorodd(list[i]))
print(l2)    
print(l3)