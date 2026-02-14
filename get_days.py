from datetime import datetime

def get_days_from_today(date):
	try:
		received_day = datetime.strptime(date, "%Y-%m-%d").date()
		today = datetime.today().date()
		delta = received_day - today
		if delta.days < 0:
			print(f'После заданной даты прошло {delta.days} дней')
		else:
			print(f'До заданной даты осталось {delta.days} дней')
	except ValueError:
		raise ValueError("Ошибка: дата должна быть в формате - 'YYYY-MM-DD'")
	
get_days_from_today("2026-01-24")