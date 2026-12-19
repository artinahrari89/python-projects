# مدیریت موجودی شعب
# یک فروشگاه زنجیره‌ای دارای چهار شعبه است:

# branches = ["Shiraz", "Tehran", "Isfahan", "Mashhad"]
# برنامه‌ای بنویسید که موجودی اولیه و تعداد محصولات فروخته‌شده هر شعبه را در یک هفته از کاربر دریافت کند.
# موجودی باقی‌مانده هر شعبه محاسبه و در یک لیست ذخیره شود. شعبه‌هایی که موجودی باقی‌مانده آن‌ها کمتر از ۱۰ محصول است، در لیست low_stock قرار بگیرند.
# در پایان، مجموع محصولات فروخته‌شده در تمام شعب و نام شعبه‌ای که بیشترین فروش را داشته است نمایش داده شود.
# فرض کنید تعداد فروش هر شعبه از موجودی اولیه آن بیشتر نیست.

branches = ["Shiraz", "Tehran", "Isfahan", "Mashhad"]
remaining_stock = []
low_stock = []
total_sales = 0
max_sales = 0
best_branch = ""
for i in branches:
    initial_stock = int(input(f'enter initial stock of {i}:'))
    sold = int(input(f'enter the sold products of {i}:'))
    remining = initial_stock - sold
    remaining_stock.append(remining)
    if remining < 10:
        low_stock.append(i)
        total_sales = total_sales + sold
    if sold > max_sales:
        max_sales = sold
        best_branch = i
print('remaining stock:',remaining_stock)
print('low stock branches:',low_stock)
print('total sales:',total_sales)
print('the best branch:',best_branch)

