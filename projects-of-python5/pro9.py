# انتخاب بهترین پیک
# یک شرکت ارسال سفارش دارای پنج پیک است:
# couriers = ["Ali", "Reza", "Sara", "Amir", "Nima"]
# برنامه‌ای بنویسید که فاصله هر پیک تا مشتری و تعداد سفارش‌های فعالی را که در حال تحویل دارد دریافت کند.
# اگر فاصله پیک حداکثر ۵ کیلومتر و تعداد سفارش‌های فعال او کمتر از ۳ باشد، نام پیک در لیست available ذخیره شود.
# در پایان، از میان پیک‌های واجد شرایط، پیکی که کمترین فاصله را دارد انتخاب شود. اگر دو پیک فاصله یکسانی داشتند، پیکی انتخاب شود که تعداد سفارش‌های فعال کمتری دارد.
# اگر هیچ پیکی شرایط لازم را نداشت، پیام No courier available نمایش داده شود.


couriers = ["Ali", "Reza", "Sara", "Amir", "Nima"]
available = []
best_courier = ""
min_distance = 0
min_orders = 0
for i in couriers:
    distance = float(input(f'enter distance of {i}:'))
    active_orders = int(input(f'enter active orders of {i}:'))
    if distance <= 5 and active_orders < 3:
        available.append(i)
        if best_courier == "":
            min_distance = distance
            min_orders = active_orders
            best_courier = {i}
        elif distance < min_distance:
            min_distance = distance
            min_orders = active_orders
            best_courier = {i}
        elif distance == min_distance and active_orders < min_orders:
            min_orders == active_orders
            best_courier == {i}
print('available couriers',available)
if len(available) > 0:
    print('best couriers' , best_courier)
else:
    print('no courier available')

