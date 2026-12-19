# محاسبه تخفیف سبد خرید
# یک فروشگاه اینترنتی محصولات زیر را ارائه می‌دهد:
# products = ["Phone", "Laptop", "Mouse", "Tablet"]prices = [15000, 40000, 800, 12000]
# تمام قیمت‌ها بر حسب هزار تومان هستند.
# برنامه‌ای بنویسید که تعداد خرید هر محصول را از کاربر دریافت کرده و مبلغ خرید آن محصول را محاسبه کند.
# اگر مبلغ خرید کمتر از ۵۰۰۰ باشد، تخفیفی اعمال نشود. اگر مبلغ خرید از ۵۰۰۰ تا کمتر از ۲۰۰۰۰ باشد، ۱۰ درصد تخفیف و اگر ۲۰۰۰۰ یا بیشتر باشد، ۲۰ درصد تخفیف اعمال شود.
# مبلغ نهایی هر محصول در لیست final_prices ذخیره شود و در پایان مجموع مبلغ قابل پرداخت مشتری نمایش داده شود.


products = ["Phone", "Laptop", "Mouse", "Tablet"]
prices = [15000, 40000, 800, 12000]

final_prices = []
total = 0

for i in range(len(products)):
    print('تعداد محصول', products[i], 'را وارد کنید:')
    count = int(input())

    amount = prices[i] * count

    if amount < 5000:
        discount = 0
    elif amount < 20000:
        discount = 0.10
    else:
        discount = 0.20

    final_price = amount * (1 - discount)

    final_prices.append(final_price)
    total = total + final_price

    print("مبلغ نهایی", products[i], ":", final_price)

print("قیمت نهایی محصولات:", final_prices)
print("مبلغ قابل پرداخت:", total, "هزار تومان")




