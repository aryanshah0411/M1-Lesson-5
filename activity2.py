cost_price = int(input("What is the cost price?"))
selling_price = int(input("What is the selling price?"))
if cost_price > selling_price:
    print("There is a loss of",cost_price - selling_price)
else:
    print("There is a profit of",selling_price - cost_price)
