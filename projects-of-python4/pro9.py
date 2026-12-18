battery = [1 , 1 , 0 , 1 , -1 , 1]
screen = [1 , 0 , 1 , 1 , 1 , 1]
for i in range(len(battery)):
    if battery[i] == -1 or screen == -1:
        print('critical error')
        break
    if battery[i] == 0 or screen[i] == 0:
        print(f'product {i + 1}: rejected')
        continue
    if battery[i] == 1 and screen[i] == 1:
        print(f'product {i + 1}: approved')
