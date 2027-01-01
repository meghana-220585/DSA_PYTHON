def centuryFromYear(year) :
    year+=99
    year//=100
    return str(year)
print(centuryFromYear(1705))