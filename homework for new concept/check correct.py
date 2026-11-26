def correct(answer):
    if answer==24:
        return"correct"
    else:
        return"wrong"
print(correct(23))
correct=lambda ans:"correct"if ans==24 else "wrong" 
print(correct(23))   