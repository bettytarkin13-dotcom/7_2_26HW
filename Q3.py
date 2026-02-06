time=int(input('enter the time it took to get the meal(in minutes):'))
price=int(input('enter the price of the meal(in shekels):'))


is_quick_service=bool(time<15)
is_expensive_meal=bool(price>100)


if is_quick_service and not is_expensive_meal:
    print("recommended")
else:
    print("not recommended")