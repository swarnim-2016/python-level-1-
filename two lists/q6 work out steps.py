list1=[1,4,2,4,2,3,12,323]

def countsteps(block):
    return block*100

def reachgoal(blocks):
    if blocks>=23:
        return "you are fit"
    else:
        return "yeah you should work on that"
l2=[]
l3=[]
for i in range(8):
    l2.append(countsteps(list1[i]))
    l3.append(reachgoal(list1[i]))
print(l2)
print(l3) 

r=int(input("enter a number"))
if r ==1+1:
    print("good")
else:
    print("no") 