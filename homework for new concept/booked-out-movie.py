def movie(book):
    if book==20:
        return"the theather is full"
    else:
        return"you can still book"
print(movie(12))
a=lambda b:"the theather is full" if b==20 else "you can still wach"
print(movie(12))    