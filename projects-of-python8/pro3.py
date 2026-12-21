sales = [    3200000,    5400000,    4800000,    7100000,    5000000,    2900000,    6200000]
total = sum(sales)
avg = total / len(sales)
success_days = []

for i in range(len(sales)):
    if sales[i] >= 5000000:
        success_days.append(sales[i])
top_sales = sorted(sales , reverse=True)[:3]
success_count = len(success_days)

print('total sales:' , total)
print('daily average:' , avg)
print('successful days:' , success_days)
print('successful counts:' , success_count)
print('top 3 sales:' , top_sales)
print('original sales:' , sales)