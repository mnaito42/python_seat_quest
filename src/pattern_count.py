#!/usr/bin/env python3

from itertools import permutations

people = ['Nit', 'Uchi', 'Key', 'Black', 'Name', 'Win', 'Miya', 'Mayu', 'Lake', 'Julia']

uchisei = {'Nit', 'Uchi'}
women = {'Mayu', 'Lake', 'Julia'}
rice = {'Miya', 'Lake', 'Julia'}
ma = {'Uchi', 'Mayu'}
k_start = {'Key', 'Win'}
first_ski = {'Win', 'Black'}
old = {'Name', 'Key', 'Nit', 'Lake'}
kentei2 = {'Julia', 'Key'}
nurse = {'Uchi', 'Julia'}
chiba = {'Black'}

solutions = []

for order in permutations(people):
	pos = {person: i for i, person in enumerate(order)}

	if order[0] not in uchisei:
		continue

	if order[1] not in women:
		continue

	if order[2] not in rice:
		continue

	if order[3] not in ma:
		continue

	if order[4] not in k_start:
		continue

	if order[5] not in first_ski:
		continue

	if order[6] not in old:
		continue

	if order[7] not in kentei2:
		continue

	if order[8] not in nurse:
		continue

	if order[9] not in chiba:
		continue

	solutions.append(order)

print(f"Total valid arrangements: {len(solutions)}")

if len(solutions) == 1:
	print(f"Unique arrangement: {solutions[0]}")
elif len(solutions) == 0:
	print("No valid arrangements found.")
else:
	print("Multiple valid arrangements found.")

if solutions:
	print("All valid patterns:")
	for number, pattern in enumerate(solutions, start=1):
		print(f"{number}. {' -> '.join(pattern)}")