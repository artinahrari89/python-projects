inventory = [12,2,15,4,18]
i = 0
while i < len(inventory):
    if inventory[i] < 5:
        print(f"product{i + 1}(stock:{inventory[i]}):need to reorder")
    else:
        print(f"product{i + 1}(stock:{inventory[i]}):Sufficient stock")
    i = i + 1
