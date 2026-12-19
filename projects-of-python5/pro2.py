# انتخاب نزدیک‌ترین راننده
# یک سامانه تاکسی اینترنتی دارای پنج راننده است:
# drivers = ["Ali", "Reza", "Sara", "Amir", "Nima"]
# برنامه‌ای بنویسید که فاصله هر راننده تا مسافر را بر حسب کیلومتر از کاربر دریافت کند.
# رانندگان با فاصله حداکثر ۲ کیلومتر در لیست very_near، رانندگان با فاصله بیشتر از ۲ تا ۵ کیلومتر در لیست near و رانندگان با فاصله بیشتر از ۵ کیلومتر در لیست far ذخیره شوند.
# در پایان، علاوه بر نمایش سه لیست، نام نزدیک‌ترین راننده و فاصله او تا مسافر نیز نمایش داده شود.
# فرض کنید تمام فاصله‌های واردشده مثبت هستند.


drivers = ["Ali", "Reza", "Sara", "Amir", "Nima"]
very_near = []
near = []
far = []
min_distance =float('inf')
nearest_driver = ""
for i in drivers:
    distance = float(input(f'enter the distance of {i}:'))
    if distance <= 2:
        very_near.append(i)
    elif distance <= 5:
        near.append(i)
    elif distance > 5:
        far.append(i)
    if distance < min_distance:
        min_distance = distance
        nearest_driver = i

print('very_near driver:', very_near)
print('near driver:' , near )
print('far driver:' , far)

print('nearest driver =>' ,nearest_driver)
print('distance =>' , min_distance)