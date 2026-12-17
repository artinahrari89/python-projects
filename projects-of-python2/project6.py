temp = float(input("enter temp:"))
fan = input("is fan on or off(yse/no):")
if temp < 40:
    print("temp is normal")
elif temp < 60 :
    print("temp is warm")
elif temp <= 80:
    print("Warning")
if temp > 70 and fan == "no":
    print("turn on the fan please")
