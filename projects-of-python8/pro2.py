records = [    "P01,38",    "P02,52",    "P03,67",    "P04,44",    "P05,60",    "P06,45"]
normal = []
yellow_warning = []
red_warning = []
temps = []
for r in records:
    parts = r.split(',')
    pane1_id = parts[0]
    temp = int(parts[1])
    temps.append(temp)

    if temp < 45:
        normal.append(pane1_id)
    elif temp < 60:
        yellow_warning.append(pane1_id)
    else:
        red_warning.append(pane1_id)

print('normal and count:' , normal , len(normal))
print('yellow warning and count:' , yellow_warning , len(yellow_warning))
print('red warning and count:' , red_warning , len(red_warning))

avg = sum(temps) / len(temps)
minimum = min(temps)
maximum = max(temps)

print('average:' , avg)
print('minimum:' , minimum)
print('maximum:' , maximum)