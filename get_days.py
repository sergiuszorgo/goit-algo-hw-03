from datetime import datetime

def get_days_from_today(date):
	try:
		received_day = datetime.strptime(date, "%Y-%m-%d").date()
		today = datetime.today().date()
		delta = received_day - today
		if delta.days < 0:
			print(type(delta.days)) 
			print(f'После заданной даты прошло {delta.days} дней')
		else:
			print(type(delta.days)) 
			print(f'До заданной даты осталось {delta.days} дней')
	except ValueError:
		raise ValueError("Ошибка: дата должна быть в формате - 'YYYY-MM-DD'")
	
get_days_from_today("2026-01-24")

# к данному заданию была претензия:
# 1. Функція рахує правильно, але повертає рядок, а має повертати число.
# в строках 9 и 12 - сделал проверку возвращаемых данных. Результат - <class 'int'>. Насколько я понимаю int - и есть число))