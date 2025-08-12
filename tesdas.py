def tobinary(numb):
    while numb != 0:
        Rem = numb % 2
        tot += str(Rem)
        numb = numb // 2
    return tot