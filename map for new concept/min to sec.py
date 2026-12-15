list=[3,6,9,12]

def mintosec(min):
    return min*60
def evenorodd(m):
    return"even"if m%2==0 else "odd"

ls=[]
ls3=[]
for i in range(4):
    ls.append(mintosec(list[i]))
    ls3.append(evenorodd(list[i]))
print(ls) 
print(ls3) 
 
