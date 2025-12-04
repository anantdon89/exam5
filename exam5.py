print("Welcome to Inventory List Analyzer!\n")

items = []
categories = set()
quantities = []

while True:
    name = input("Enter item name: ").strip().lower()
    category = input("Enter category: ").strip().lower()
    qty = int(input("Enter quantity: "))

    # store data
    items.append((name, category, qty))
    categories.add(category)
    quantities.append(qty)

    print()
    more = input("Do you want to add more items? (y/n): ").strip().lower()
    print()
    if more == "n":
        break

print("INVENTORY SUMMARY\n")

# Total items
total_items = len(items)
print("Total Different Items:", total_items)
names_list = [i[0].capitalize() for i in items]
print("Explanation: You entered", total_items, "different items:", ", ".join(names_list) + ".\n")

# Total quantity
total_qty = sum(quantities)
print("Total Quantity in Stock:", total_qty)
print("Explanation: Sum of all quantities:", " + ".join(str(q) for q in quantities), "=", total_qty, "\n")

# Average quantity
avg_qty = total_qty / total_items
print("Average Quantity per Item:", avg_qty)
print("Explanation: Average =", total_qty, "total /", total_items, "items\n")

# Most stocked item
most_item = max(items, key=lambda x: x[2])
print("Most Stocked Item:", most_item[0].capitalize(), f"({most_item[2]} units)")
print("Explanation:", most_item[0].capitalize(), "has the highest quantity among all items.\n")

# Least stocked item
least_item = min(items, key=lambda x: x[2])
print("Least Stocked Item:", least_item[0].capitalize(), f"({least_item[2]} units)")
print("Explanation:", least_item[0].capitalize(), "has the lowest quantity.\n")

# Unique categories
print("Unique Categories in Inventory:", categories)
print("Explanation: Categories are taken from user input and converted lowercase.")
print("No duplicates are shown here.\n")

# Sort by quantity (high to low)
sorted_items = sorted(items, key=lambda x: x[2], reverse=True)
print("Items Sorted by Quantity (High to Low):\n")
count = 1
for n, c, q in sorted_items:
    print(f"{count}. {n.capitalize()} - {q} units")
    count += 1
print("\nExplanation: Items are sorted using the quantity field from highest to lowest.\n")

# Sorted categories
sorted_cat = sorted(categories)
print("Categories in Alphabetical Order:\n")
c_no = 1
for c in sorted_cat:
    print(f"{c_no}. {c}")
    c_no += 1

print("\nExplanation: The set of unique categories was sorted alphabetically for display.\n")
print("END OF REPORT")
