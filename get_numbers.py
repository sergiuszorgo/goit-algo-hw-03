import random
def get_numbers_ticket(min, max, quantity):
	if not (1 <= min <= 1000 and 1 <= max <= 1000):
		return []
	if min > max:
		return []
	if not (min <= quantity <= max - min + 1):
		return []
	passwinnings = []
	while len(passwinnings) < quantity:
		rand_item = random.randint(min, max)
		if rand_item not in passwinnings:
			passwinnings.append(rand_item)
	return sorted(passwinnings)

winning_numbers = get_numbers_ticket(1, 10, 3)

print("Выигрышые числа:", winning_numbers)