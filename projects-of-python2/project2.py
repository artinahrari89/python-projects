time = input("ساعت ورود را وارد کنید:")
card = input("کارت ورود دارید(بله/خیر)?:")
hour, minute = map(int, time.split(":"))
entry_time = hour * 60 + minute
if card == "خیر":
    print("به حراست مراجعه کنید")
elif entry_time < 510:
    print("ورود عادی دارید")
elif entry_time <= 540:
    print("شما تاخیر دارید")
else:
    print("شما تاخیر جدی دارید")

