import random
def get_numbers_ticket(min, max, quantity):
	if not (1 <= min <= max <= 1000):
		return []
	if not (1 <= quantity <= max - min + 1):
		return []
	numbers = random.sample(range(min, max), quantity)
  
	return sorted(numbers)

winning_numbers = get_numbers_ticket(10, 20, 5)

print("Выигрышые числа:", winning_numbers)

# К этому заданию следующая претензия:
# 2. Майже правильно. Але Ви трохи неправильно зрозуміли умову.“quantity - кількість чисел, які потрібно вибрати (значення між min і max).”Це числа мають бути між min і max, а не quantity. Наприклад, 10, 20, 5 - це коректні вхідні дані.
# Претензия ясна, так как была одна лишняя проверка ломавшая код
