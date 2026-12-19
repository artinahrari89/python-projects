# یک فروشگاه اینترنتی ۵۰ عدد هدفون در انبار دارد. مشتریان به ترتیب تعداد زیر درخواست خرید دارند:
# orders = [4, 8, 12, 3, 15, 10, 2, 6]
# تا زمانی که سفارش‌ها باقی مانده‌اند و موجودی صفر نشده است، سفارش‌ها بررسی شوند. اگر موجودی کافی نبود، سفارش رد شود و سفارش مشتری بعدی بررسی شود.
# قیمت هر هدفون ۸۵۰ هزار تومان است.
# در پایان تعداد سفارش‌های موفق، ناموفق، موجودی باقی‌مانده و درآمد کل را نمایش دهید.

orders = [4, 8, 12, 3, 15, 10, 2, 6]
stock = 50
price = 850000

successful = 0
failed = 0
income = 0
i = 0

while i < len(orders) and stock > 0:
    if orders[i] <= stock:
        stock = stock - orders[i]
        successful += 1
        income = income + orders[i] * price
    else:
        failed += 1
        i += 1
print('successful orders:' , successful)
print('failed orders:' , failed)
print('stock:' , stock)
print('total income:' , income)
