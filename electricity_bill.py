def electricity_bill(units):
    if units<=100:
        return units*5.0
    elif units<=200:
        return 100*5.0+(units-100)*6.5
    elif units<=300:
        return 100*5.0+100*6.5+(units-200)*7.0
    else:
        return 100*5.0+100*6.5+100*7.0+(units-300)*8.5
print(electricity_bill(50))
print(electricity_bill(150))
print(electricity_bill(250))