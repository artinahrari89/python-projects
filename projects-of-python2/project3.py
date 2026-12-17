distance = float(input("مسافت چند کیلومتر است؟"))
hour = int(input("شروع سفر در چه ساعتی است؟"))
kerayeh = 120000
if distance >5:
    kerayeh = kerayeh + (distance - 5 ) * 20000
if (hour >= 7 and hour < 9) or (hour >= 17 and hour < 20):
    kerayeh = kerayeh * 1.2
if distance > 30:
    kerayeh = kerayeh * 0.9
print("کرایه نهایی شما:" , kerayeh)