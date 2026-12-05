snack_box_1={"juice","apple","chocolate_milk","chocolate_milk"}
snack_box_2={"juice","carrot","lemon_slices","lemon_slices"}
print("this is snack_boxe_1:",snack_box_1 ,f"\nthis is snack_boxe_2:{snack_box_2}")

snack_box_1.add("banana")
print("this is updated snack_box_1:\n",snack_box_1)

common_snacks=snack_box_1.intersection(snack_box_2)
print("common snack/s:\n",common_snacks)

import array as arr
snack_counter=arr.array('i',[7,8,3,2])
snack_counter.insert(0,7)
print(snack_counter)
snack_counter.count(5)
print(snack_counter)
snack_counter.insert(7,3)
print(snack_counter)
snack_counter.append(21)
print(snack_counter)
snack_counter.reverse()
print(snack_counter)

print("="*30)
print("CODE_SUMMARY")
snack_counter.insert(0,7)
print("this is the snack_counter inserted 7 in the 1st place:\n",snack_counter)
snack_counter.count(5)
print("this is the snack_counter's count:\n",snack_counter)
snack_counter.insert(3,3)
print("this is the snack_counter adding 3 in the 4rth place:\n",snack_counter)
snack_counter.append(21)
print("this is the snack_counter added 21:\n",snack_counter)
snack_counter.reverse()
print("this is the snack_counter reversed:\n",snack_counter)
print("="*30)