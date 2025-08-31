def Octal(numb):
    list = ""
    while numb > 0:
        remainder = numb % 8
        numb = numb // 8
        list = list + str(remainder)
    reversedlist = list[::-1]
    return reversedlist