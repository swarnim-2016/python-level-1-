def r(num):
    return num**0.5
print(r(2))

r=lambda num:num**0.5
print(r(2))

def hot(temp):
    if temp>=30:
        return "hot"
    else:
        return "cold"
print(hot(35))
r=lambda n:"hot" if n>=30 else "cold"   
print(r(35))  