bubblegum = 202
toffee = 118
ice_cream = 2250
milk_chocolate = 1680
doughnut = 1075
pancake = 80

income = pancake + doughnut + milk_chocolate + ice_cream + toffee + bubblegum

print("Earned amount:")
print(f"Bubblegum: ${bubblegum}")
print(f"Toffee: ${toffee}")
print(f"Ice cream: ${ice_cream}")
print(f"Milk chocolate: ${milk_chocolate}")
print(f"Doughnut: ${doughnut}")
print(f"Pancake: ${pancake}")
print()
print(f"Income: ${income}")

print("Staff expenses:")
staffExp = int(input())

print("Other expenses:")
otherExp = int(input())

print(f"Net income: ${income - staffExp - otherExp}")