# سیستم هوشمند کنترل مخزن آب حوزه کاری: اتوماسیون صنعتی و IoT
# یک کارخانه دارای مخزن آب ۱۰۰۰ لیتری است. در ابتدای کار ۱۵۰ لیتر آب داخل مخزن وجود دارد.
# پمپ در هر دقیقه ۱۲۰ لیتر آب وارد مخزن می‌کند و کارخانه هم‌زمان در هر دقیقه ۳۵ لیتر آب مصرف می‌کند.
# سیستم باید تا رسیدن حجم آب به حداقل ۹۰۰ لیتر، پمپ را روشن نگه دارد. سپس پمپ را خاموش کند.
# اگر حجم آب کمتر از ۳۰۰ لیتر بود، پیام هشدار نمایش داده شود.
# در پایان مدت کارکرد پمپ، میزان آب مصرف‌شده و حجم نهایی مخزن را نمایش دهید.
tank = 150
capacity = 1000
pump_input = 120
consum = 35
time = 0
total_consum = 0
while tank < 900:
    tank = tank + pump_input
    tank = tank - consum
    total_consum = total_consum + consum
    time = time + 1
    if tank > capacity:
        tank = capacity
if tank < 300:
    print('warning')

print('time of pump:' , time)
print('total consum:' , total_consum)
print('tank:' , tank)