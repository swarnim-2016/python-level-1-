list1=[1,2,4,6,8]
def kmtom(km):
    return km*1000

def lage(km):
    if km<=5:
        return"long"
    else:
        return"short"
l2=[]
l3=[]
for i in range(5):
    l2.append(kmtom(list1[i]))
    l3.append(lage(list1[i]))
print(l2) 
print(l3) 
