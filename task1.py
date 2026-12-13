from datetime import datetime


def get_days_from_today(date_str: str) -> int:
    try:
        given_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return 0  

    today = datetime.today().date()
    return (today - given_date).days