# انتخاب بهترین آگهی خودرو
# یک کاربر قصد خرید خودرو دارد و چهار آگهی مشاهده کرده است:
# cars = ["Car A", "Car B", "Car C", "Car D"]
# برنامه‌ای بنویسید که قیمت هر خودرو را بر حسب میلیون تومان و میزان کارکرد آن را بر حسب کیلومتر دریافت کند.
# اگر قیمت خودرو حداکثر ۸۰۰ میلیون تومان و کارکرد آن حداکثر ۱۰۰ هزار کیلومتر باشد، نام خودرو در لیست accepted ذخیره شود.
# در پایان، از میان خودروهای واجد شرایط، خودرویی انتخاب شود که کمترین کارکرد را دارد. در صورت برابر بودن کارکرد، خودروی ارزان‌تر انتخاب شود.
# اگر هیچ خودرویی شرایط موردنظر را نداشت، پیام مناسبی نمایش داده شود.

cars = ["Car A", "Car B", "Car C", "Car D"]
accepted = []
best_car = ""
min_price = 0
min_km = 0
for i in cars:
    price = float(input(f'enter the price of {i}:'))
    car_km = int(input(f'enter the km of {i}:'))
    if price <= 800 and car_km <= 100000:
        accepted.append(i)
        if best_car == '':
            min_km = car_km
            min_price = price
            best_car = i
        elif car_km < min_km:
            min_km = car_km
            min_price = price
            best_car = i
        elif car_km == min_km and price < min_price:
            min_price = price
            best_car = i

print('accepted car:' , accepted)
if len(accepted) > 0:
    print('best car:',best_car)
else:
    print('no suitable car found')


