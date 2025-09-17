# doughnuts
doughnutCount = int(input("Enter the number of doughnuts: "))
events = int(input("Enter the number of events: "))

# we stop when no doughnut or no event
currentEvent = 1
while currentEvent <= events and doughnutCount >= 0:
    eventType = input("+ or -?: ")
    doughnutAmount = int(input("enter doughnut ammount"))
    if eventType == "+":
        doughnutCount = doughnutCount + doughnutAmount
    elif eventType == "-":
        doughnutCount = doughnutCount - doughnutAmount
#end of while
print(f"At the end of our events, we have {doughnutCount} doughnuts.")
