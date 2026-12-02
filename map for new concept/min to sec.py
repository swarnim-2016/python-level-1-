list=[3,6,9,12]

def mintosec(min):
    return min*60

ls=[]
for i in range(4):
    ls.append(mintosec(list[i]))
print(ls)   
