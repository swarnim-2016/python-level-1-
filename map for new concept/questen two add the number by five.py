list1=[1,2,3,4,5]

def addfive(num):
    return num+5

def evenorodd(n):
    return"even"if n%2==0 else "odd"
ls2=[]
ls3=[]
for i in range(5):
    ls2.append(addfive(list1[i]))
    ls3.append(evenorodd(list1[i]))
print(ls2)
print(ls3)