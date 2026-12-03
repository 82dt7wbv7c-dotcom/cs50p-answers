coin = int(input("Insert Coin: "))

if coin == 5 or coin == 10 or coin == 25:
    while coin < 50:
        print(f"Amount Due: {50 - coin}")
        coins = int(input("Insert Coin: "))
        coin += coins
else:
    print("Amount Due: 50")
    coin = int(input("Insert Coin: "))
        

print(f"Change Owed: {coin - 50}")