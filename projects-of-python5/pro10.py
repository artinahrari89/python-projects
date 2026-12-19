# پیش‌بینی قهرمان مسابقات
# چهار تیم در یک لیگ فوتبال حضور دارند:
# teams = ["Fajr Shiraz", "Persepolis", "Esteghlal", "Sepahan"]
# فرض کنید فصل مسابقات شامل ۳۰ بازی برای هر تیم است.
# برنامه‌ای بنویسید که تعداد بازی‌های انجام‌شده و امتیاز فعلی هر تیم را از کاربر دریافت کند.
# تعداد بازی‌های انجام‌شده باید بین ۱ تا ۱۹ باشد و امتیاز هر تیم نباید از سه برابر تعداد بازی‌های انجام‌شده بیشتر باشد.
# برنامه باید با استفاده از میانگین امتیاز هر تیم در بازی‌های گذشته، امتیاز احتمالی آن تیم را پس از ۳۰ بازی محاسبه کند.
# امتیازات پیش‌بینی‌شده در لیست predicted_points ذخیره شوند.
# در پایان، امتیاز پیش‌بینی‌شده هر چهار تیم، نام قهرمان احتمالی و نام تیم دوم نمایش داده شود.

teams = ["Fajr Shiraz", "Persepolis", "Esteghlal", "Sepahan"]
predicted_points = []
champion = ""
second_team = ""
max_points = -1
second_points = -1
for i in teams:
    played = int(input(f'enter played games of {i}:'))
    points = int(input(f'enter current points of {i}:'))
    if played >= 1 and played <= 19 and points <= played * 3:
        average = points / played
        predicted = average * 30
        predicted_points.append(predicted)
        if predicted > max_points:
            second_points = max_points
            second_team = champion
            max_points = predicted
            champion = i
        elif predicted > second_points:
            second_points = predicted
            second_team = i
        else:
            print('invalid input for' , i)
    print('predicted points:' , predicted_points)
    print('champion:' , champion)
    print('second team:' , second_team)

