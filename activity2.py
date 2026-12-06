cost= float(input("How many dollars did it cost?"))
sale=float(input ("How many dollars did you sell it for?"))
profit=sale-cost
loss=cost-sale
if cost<sale:
    print ("You got some sweet profit of", profit)
elif cost>sale:
    print ("You lost", loss, "dollars bruh!")
else:
    print ("Zero profit by the way.")