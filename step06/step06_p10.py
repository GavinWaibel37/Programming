# Name: Gavin
# Date: 14 Dec 2026
# Program: Keep adding until done

packing_list = []
item = input("Item (done to stop): ")

while item.lower() != "done":
    packing_list.append(item)
    item = input("Item (done to stop): ")

print(f"You packed {len(packing_list)} items:")
for packed_item in packing_list:
    print("-", packed_item)
