# سیستم مدیریت مصرف انرژی ساختمان هوشمندحوزه کاری: Smart Home و مدیریت انرژی
# در یک ساختمان هوشمند، مصرف برق در ساعات مختلف شبانه‌روز به وات ثبت شده است:
# power = [800, 950, 1200, 3100, 4200, 2800,3500, 4500, 3900, 1500, 900, 700]
# هر مقدار مربوط به یک ساعت است.
# حداکثر توان مصرفی مجاز ۳۰۰۰ وات است. سیستم هوشمند می‌تواند سه وسیله غیرضروری را به ترتیب اولویت خاموش کند:
# devices = ["Decorative Lights", "Water Heater", "AC"]device_power = [300, 1200, 1800]
# فرض کنید در ابتدای هر ساعت هر سه دستگاه روشن هستند و مصرف آن‌ها در مقدار ثبت‌شده لحاظ شده است.
# اگر مصرف بیشتر از ۳۰۰۰ وات باشد، سیستم باید دستگاه‌ها را به ترتیب خاموش کند تا مصرف به حد مجاز برسد یا همه دستگاه‌های قابل کنترل خاموش شوند.
# مصرف اولیه و نهایی هر ساعت، تجهیزات خاموش‌شده، تعداد ساعات اضافه‌بار و میزان انرژی صرفه‌جویی‌شده را نمایش دهید.
power = [800, 950, 1200, 3100, 4200, 2800, 3500, 4500, 3900, 1500, 900, 700]
devices = ["Decorative Lights", "Water Heater", "AC"]
device_power = [300, 1200, 1800]
max_power = 3000
i = 0
overload_hours = 0
total_saving = 0
while i < len(power):
    initital_power = power[i]
    current_power = initital_power
    turned_off = []
    j = 0
    if current_power > max_power:
        overload_hours += 1
    while current_power > max_power and j < len(devices):
        current_power = current_power - device_power[j]
        turned_off.append(devices[j])
        j += 1
    saving = initital_power - current_power
    total_saving += saving
    print('hour:' , i + 1)
    print('initial power:' , initital_power)
    print('final power:' , current_power)
    print('turned off devices:' , turned_off)
    print('-'*20)
    i += 1
print('overload hours:' , overload_hours)
print('total watt saved:' , total_saving)
