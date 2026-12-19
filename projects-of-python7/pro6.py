# سیستم بسته‌بندی سفارش‌های فروشگاه اینترنتی حوزه کاری: انبارداری و لجستیک
# یک فروشگاه اینترنتی برای ارسال محصولات از کارتن‌هایی با ظرفیت حداکثر ۱۵ کیلوگرم استفاده می‌کند.
# وزن محصولات آماده ارسال:
# products = [4, 7, 3, 8, 2, 6, 5, 9, 1, 4, 7, 2]
# محصولات باید به ترتیب داخل کارتن‌ها قرار بگیرند. اگر محصول بعدی در کارتن جا نشد، کارتن بسته شده و کارتن جدیدی استفاده شود.
# هزینه هر کارتن ۴۰ هزار تومان و هزینه ارسال هر کیلوگرم ۱۲ هزار تومان است.
# تعداد کارتن‌ها، محصولات داخل هر کارتن، فضای خالی هر کارتن و هزینه نهایی بسته‌بندی و ارسال را محاسبه کنید.

products = [4, 7, 3, 8, 2, 6, 5, 9, 1, 4, 7, 2]
capacity = 15
carton_price = 40000
send_price = 12000
i = 0
cartons = []
current_cartons = []
current_weight = 0
while i < len(products):
    if current_weight + products[i] <= capacity:
        current_cartons.append(products[i])
        current_weight += products[i]
    else:
        cartons.append(current_cartons)
        current_cartons = [products[i]]
        current_weight = products[i]
    i = i + 1
if current_cartons:
    cartons.append(current_cartons)
total_weight = 0
empty_space = 0
print('number of cartons:' , len(cartons))
for j in cartons:
    weight = sum(j)
    total_weight += weight
    empty = capacity - weight
    empty_space += empty
    print('products:' , j)
    print('carton weight:' , weight)
    print('empty space:' , empty)
    print('-*20')
total_cost = (len(cartons) * carton_price) + (total_weight * send_price)
print('total weight:',total_weight)
print('total empty space:' , empty_space)
print('final cost:' , total_cost)

