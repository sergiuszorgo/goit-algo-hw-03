from datetime import datetime

def get_days_from_today(date: str) -> int:
	try:
		received_day = datetime.strptime(date, "%Y-%m-%d").date()
		today = datetime.today().date()
		delta = (received_day - today).days
		return delta
	except ValueError:
		raise ValueError("Ошибка: дата должна быть в формате - 'YYYY-MM-DD'")
	
delta_days = get_days_from_today("2026-01-24")
print(delta_days)
