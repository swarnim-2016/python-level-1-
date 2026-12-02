list1=[1,2,3,4,5]

def addfive(num):
    return num+5

ls2=[]
for i in range(5):
    ls2.append(addfive(list1[i]))
print(ls2)