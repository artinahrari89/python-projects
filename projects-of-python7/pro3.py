# سیستم تخصیص سفر به رانندگان اسنپ  حوزه کاری: نرم‌افزارهای حمل‌ونقل
# یک راننده تاکسی اینترنتی ۲۰ لیتر بنزین دارد. درخواست‌های سفر بر اساس مسافت به ترتیب زیر هستند:
# distances = [12, 45, 80, 25, 60, 15, 90, 30]
# ماشین در هر کیلومتر ۰٫۱ لیتر بنزین مصرف می‌کند. کرایه هر کیلومتر ۸۰۰۰ تومان است.
# راننده باید درخواست‌ها را به ترتیب بررسی کند. اگر برای سفر بنزین کافی نداشت، آن سفر را رد کند. راننده باید همیشه حداقل ۳ لیتر بنزین ذخیره داشته باشد.
# تعداد سفرهای موفق، سفرهای ردشده، مسافت طی‌شده، بنزین باقی‌مانده و درآمد راننده را محاسبه کنید.
distances = [12, 45, 80, 25, 60, 15, 90, 30]
fuel = 20
price = 8000
consum = 0.1
reserve = 3
successful = 0
failed = 0
total_distance = 0
income = 0
i = 0
while i < len(distances):
    require_fuel = distances[i] * consum
    if fuel - require_fuel >=  reserve:
        fuel = fuel - require_fuel
        successful = successful + 1
        total_distance = total_distance + distances[i]
        income = income + distances[i] * price
    else:
        failed = failed + 1
        
    i = i + 1
print('successful' , successful)
print('failed:' , failed)
print('income:' , income)
print('total_distance' , total_distance)
print('final fuel:' , round(fuel , 2))
        






