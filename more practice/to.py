def div(n):
    if n%5==0:
        return "divby5"
    else:
        return "notdivbyfive"
print(div(25))
a=lambda n:"divby5"if n%5==0 else "notdivbyfive"
print(a(25))    
