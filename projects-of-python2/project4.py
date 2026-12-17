stock = int(input("تعداد موجودی قطعه را وارد کنید:"))
minimum = int(input("حداقل موجودی مجاز را وارد کنید:"))
if stock == 0:
    print("توقف خط تولید")
elif stock < minimum:
    print("سفارش فوری")
elif stock <= minimum + 5:
    print("هشدار موجودی")
else:
    print("موجودی مناسب است")
