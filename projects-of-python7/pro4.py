#  سیستم کنترل کیفیت خط تولید حوزه کاری: کنترل کیفیت و مهندسی صنایع
# یک کارخانه تولید قطعات الکترونیکی دارای دستگاه اندازه‌گیری ولتاژ است.
# ولتاژ استاندارد محصولات باید بین ۴٫۸ تا ۵٫۲ ولت باشد.
# اطلاعات اندازه‌گیری‌شده:
# voltages = [5.1, 4.9, 5.4, 5.0, 4.6, 5.1,            5.8, 4.5, 5.6, 5.0, 4.9, 5.1]
# اگر دستگاه سه محصول معیوب پشت سر هم تشخیص دهد، خط تولید باید فوراً متوقف شود.
# تعداد محصولات بررسی‌شده، محصولات سالم، معیوب، درصد خرابی و شماره محصولی که باعث توقف خط تولید شده است را نمایش دهید.

voltages = [5.1, 4.9, 5.4, 5.0, 4.6, 5.1, 5.8, 4.5, 5.6, 5.0, 4.9, 5.1]
i = 0
checked = 0
healthy = 0
defective = 0
consecutive_defective = 0
stop_product = 0
while i < len(voltages):
    checked += 1
    if 4.8 <= voltages[i] <= 5.2:
        healthy += 1
        consecutive_defective = 0
    else:
        defective += 1
        consecutive_defective += 1
    if consecutive_defective == 3:
        stop_product = i + 1
        break
    i = i + 1
    defective_percent = defective / checked * 100

print('checked product:' , checked)
print('healthy product:' , healthy)
print('defective product:' , defective)
print("defective percentage:" , round(defective_percent , 2), '%')
print('production stopped at product:' , stop_product)



    


