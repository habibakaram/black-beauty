import re
from datetime import datetime


class UserValidation:

    @staticmethod
    def validate_email(email: str) -> bool:
        if not email or not isinstance(email, str):
            return False
        pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        return bool(re.match(pattern, email.strip()))

    @staticmethod
    def validate_username(username: str) -> bool:
        if not username or not isinstance(username, str):
            return False
        pattern = r'^[A-Za-z0-9_]{3,20}$'
        return bool(re.match(pattern, username.strip()))

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if not phone or not isinstance(phone, str):
            return False
        pattern = r'^(?:\+?20)?(10|11|12|15)\d{8}$'
        return bool(re.match(pattern, phone.strip()))

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        if not national_id or not isinstance(national_id, str):
            return False
        if not re.fullmatch(r'\d{14}', national_id):
            return False
        century = national_id[0]
        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        governorate = int(national_id[7:9])
        if century not in ('2', '3'):
            return False
        try:
            datetime.strptime(f"{year:02d}-{month:02d}-{day:02d}", "%y-%m-%d")
        except ValueError:
            return False
        if not (1 <= governorate <= 88):
            return False
        return True
