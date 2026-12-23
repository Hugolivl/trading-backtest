prices = []

with open("prices.txt") as file:
    for line in file:
        prices.append(float(line))

money = 1000
has_share = False

for day in range(30, len(prices)):

    longPrices = prices[day-30:day]
    average = sum(longPrices) / len(longPrices)
    shortPrices = prices[day-5:day]
    shortAverage = sum(shortPrices) / len(shortPrices)

    price = prices[day]

    if shortAverage > average and has_share == False:
        money = money - price
        has_share = True
    elif shortAverage < average and has_share == True:
        money = money + price
        has_share = False

if has_share == True:
    money = money + prices[-1]

print("Money at the end:", money)

first_price = prices[30]
buy_and_hold = 1000 - first_price + prices[-1]

print("Buy and hold:", round(buy_and_hold, 2))