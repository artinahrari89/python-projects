amount = int(input("مبلغ سفارش به تومن): "))
stock = int(input("موجودی کالا: "))
payment = input("آیا پرداخت موفق است؟ (بله/خیر): ")

if payment == "بله" and stock > 0:
    print("سفارش تأیید شد")

elif payment == "بله" and stock == 0:
    print("بازگشت وجه")

elif payment == "خیر" and stock > 0:
    print("در انتظار پرداخت")

else:
    print("سفارش قابل انجام نیست")

if amount > 10000000:
    print("نیاز به تأیید مدیریت")