# دسته‌بندی محصولات بر اساس قیمت
# یک فروشگاه اینترنتی دارای پنج محصول است:
# products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphone"]
# برنامه‌ای بنویسید که قیمت هر محصول را به تومان از کاربر دریافت کرده و محصولات را به سه دسته تقسیم کند:
# محصولات با قیمت کمتر از ۵۰۰ هزار تومان در لیست cheap
# محصولات با قیمت ۵۰۰ هزار تا کمتر از ۲ میلیون تومان در لیست normal
# محصولات با قیمت ۲ میلیون تومان و بیشتر در لیست expensive
# در پایان، نام محصولات موجود در هر لیست نمایش داده شود.


products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphone"]
cheap = []
normal = []
expensive = []
for i in products:
    price = float(input(f'enter the price of {i} in toman :'))
    if price < 500000:
        cheap.append(i)
    elif price < 2000000:
        normal.append(i)
    elif price >= 2000000:
        expensive.append(i)

print('cheap products:', cheap) 
print('normal products:' , normal)
print('expensive products:' , expensive)