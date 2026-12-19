# سیستم مدیریت آسانسور هوشمندحوزه کاری: هوشمندسازی ساختمان و سیستم‌های کنترلی
# یک ساختمان ۱۵ طبقه دارای آسانسور هوشمند است. آسانسور در طبقه صفر قرار دارد و درخواست‌های مقصد به ترتیب زیر ثبت شده‌اند:
# requests = [5, 12, 3, 9, 0, 14, 6, 2]
# آسانسور باید درخواست‌ها را به ترتیب انجام دهد. حرکت بین هر دو طبقه ۲ ثانیه و باز و بسته شدن درب در هر مقصد ۵ ثانیه طول می‌کشد.
# در هر حرکت شماره طبقه فعلی و جهت حرکت آسانسور را نمایش دهید.
# در پایان تعداد کل طبقات طی‌شده، مدت کارکرد آسانسور و تعداد توقف‌ها را محاسبه کنید.

requests = [5, 12, 3, 9, 0, 14, 6, 2]
i = 0
current_floor = 0
total_floors = 0
total_time = 0
stops = 0
while i < len(requests):
    destination = requests[i]
    if destination > current_floor:
        direction = 'up'
    elif destination < current_floor:
        direction = 'down'
    else:
        direction = 'stay'
    distance = destination - current_floor
    while current_floor != destination:
        if destination > current_floor:
            current_floor += 1
        else:
            current_floor -= 1
            total_floors += 1
            total_time += 2
            print('current floor' , current_floor)
            print('direction' , direction)
            total_time += 5
            stops += 1
            i = i + 1

print('total floors:' , total_floors)
print('total time:' , total_time)
print('total stops:' , stops)


