# ارزیابی عملکرد رستوران‌ها
# یک سامانه سفارش آنلاین غذا با چهار رستوران همکاری می‌کند:
# restaurants = ["Pizza Land", "Burger House", "Food City", "Shiraz Food"]
# برنامه‌ای بنویسید که تعداد سفارش‌های روزانه و تعداد سفارش‌های لغوشده هر رستوران را از کاربر دریافت کند.
# اگر تعداد سفارش‌های لغوشده صفر باشد، وضعیت رستوران عالی است. اگر درصد لغو سفارش‌ها بیشتر از صفر و حداکثر ۱۰ درصد باشد، وضعیت قابل قبول است. اگر درصد لغو بیشتر از ۱۰ درصد باشد، وضعیت رستوران ضعیف است.
# نام رستوران‌ها در سه لیست excellent، normal و weak ذخیره شود.
# در پایان، نام رستورانی که بیشترین تعداد سفارش موفق را داشته است نمایش داده شود.
# فرض کنید تعداد سفارش‌ها مثبت است و تعداد لغوها از کل سفارش‌ها بیشتر نیست.

restaurants = ["Pizza Land", "Burger House", "Food City", "Shiraz Food"]
excellent = []
normal = []
weak = []
max_success_orders = -1
best_restaurant = ""
for i in restaurants:
    total_orders = int(input(f'enter the total orders for {i}:'))
    cancel_orders = int(input(f'enter the cancel orders for {i}:'))
    successful_orders = total_orders - cancel_orders
    cancel_percent = (cancel_orders / total_orders) * 100
    if cancel_orders == 0:
        excellent.append(i)
    elif cancel_orders <= 10:
        normal.append(i)
    else:
        weak.append(i)
    successful_orders > max_success_orders
    max_success_orders = successful_orders
    best_restaurant = i
print('excellent:',excellent)
print('normal:',normal)
print('weak:',weak)
print('the best restaurant with the most successful orders:' , best_restaurant)
