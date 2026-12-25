import json, os
from datetime import datetime

if os.path.exists("data.json"):
    with open("data.json") as f:
        data = json.load(f)
    stock = data["stock"]; prices = data["prices"]
    costs = data.get("costs", {})
    sales = data["sales"]; profit = data.get("profit", 0)
    debts = data.get("debts", {}); history = data.get("history", [])
    expenses = data.get("expenses", 0)
else:
    stock = {"Isukari": 20, "Umuceri": 15, "Amavuta": 10}
    prices = {"Isukari": 1500, "Umuceri": 1800, "Amavuta": 2500}
    costs = {"Isukari": 1200, "Umuceri": 1500, "Amavuta": 2000}
    sales = 0; profit = 0; debts = {}; history = []; expenses = 0

def save():
    with open("data.json", "w") as f:
        json.dump({"stock": stock, "prices": prices, "costs": costs,
                   "sales": sales, "profit": profit, "debts": debts,
                   "history": history, "expenses": expenses}, f)

while True:
    print("\n1. Reba stock\n2. Gurisha\n3. Amafaranga n'inyungu")
    print("4. Ongera igicuruzwa\n5. Ideni\n6. Reset y'umunsi")
    print("7. Siba igicuruzwa\n8. Amateka\n9. Shakisha")
    print("10. Hindura igiciro\n11. Amafaranga yasohotse\n12. Sohoka")
    choice = input("Hitamo: ")

    if choice == "1":
        total_value = 0
        for item, qty in stock.items():
            warn = "  <-- STOCK NKE!" if qty <= 5 else ""
            print(item, ":", qty, "-", prices[item], "RWF", warn)
            total_value += qty * costs.get(item, 0)
        print("Agaciro ka stock:", total_value, "RWF")
    elif choice == "2":
        item = input("Izina: ").title()
        qty = int(input("Umubare: "))
        if item in stock and stock[item] >= qty:
            stock[item] -= qty
            total = prices[item] * qty
            profit += (prices[item] - costs.get(item, 0)) * qty
            now = datetime.now().strftime("%d/%m %H:%M")
            history.append(f"{now} - {qty} {item} = {total} RWF")
            if input("Yishyuye? y/o: ").lower() == "y":
                sales += total
            else:
                name = input("Izina ry'umuguzi: ").title()
                debts[name] = debts.get(name, 0) + total
            save(); print("Byagurishijwe:", total, "RWF")
        else:
            print("Stock ntihagije")
    elif choice == "3":
        print("Yinjiye:", sales, "RWF")
        print("Yasohotse:", expenses, "RWF")
        print("Asigaye mu ntoki:", sales - expenses, "RWF")
        print("Inyungu:", profit, "RWF")
    elif choice == "4":
        item = input("Izina: ").title()
        qty = int(input("Umubare wongeyeho: "))
        stock[item] = stock.get(item, 0) + qty
        costs[item] = int(input("Waguzemo: "))
        prices[item] = int(input("Ugurishemo: "))
        save(); print(item, "ubu ni", stock[item])
    elif choice == "5":
        if not debts: print("Nta deni")
        for name, amount in debts.items():
            print(name, ":", amount, "RWF")
        name = input("Wishyuye (cyangwa Enter): ").title()
        if name in debts:
            paid = int(input("Amafaranga: "))
            debts[name] -= paid; sales += paid
            if debts[name] <= 0: del debts[name]
            save(); print("Byakiriwe")
    elif choice == "6":
        sales = 0; profit = 0; history = []; expenses = 0; save()
        print("Umunsi mushya watangiye")
    elif choice == "7":
        item = input("Izina: ").title()
        if item in stock:
            del stock[item]; del prices[item]; costs.pop(item, None); save()
            print("Byasibwe:", item)
    elif choice == "8":
        if not history: print("Nta byagurishijwe")
        for line in history:
            print("-", line)
    elif choice == "9":
        word = input("Shakisha: ").title()
        found = False
        for item, qty in stock.items():
            if word in item:
                print(item, ":", qty, "-", prices[item], "RWF")
                found = True
        if not found: print("Ntibibonetse")
    elif choice == "10":
        item = input("Izina: ").title()
        if item in stock:
            costs[item] = int(input("Waguzemo gishya: "))
            prices[item] = int(input("Ugurishemo gishya: "))
            save(); print("Igiciro cyahinduwe:", item)
        else:
            print("Ntibibonetse")
    elif choice == "11":
        amount = int(input("Amafaranga yasohotse: "))
        reason = input("Impamvu: ")
        expenses += amount
        history.append(f"Yasohotse: {amount} RWF - {reason}")
        save(); print("Byanditswe")
    elif choice == "12":
        break