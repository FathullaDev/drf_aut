import re

from rest_framework.exceptions import ValidationError

email_regex=re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
phone_regex=re.compile(r"^(?:\+998|00998|998)?[ -]?(\d{2})[ -]?(\d{3})[ -]?(\d{4})$")

def email_or_phone_number(email_phone_number):
    if re.fullmatch(email_regex,email_phone_number):
        email_or_phone='email'
    elif re.fullmatch(phone_regex,email_phone_number):
        email_or_phone='phone'
    else:
        data={
            'success':False,
            'message':'Telefon raqm yoki email xato kirtildi'
        }

        raise ValidationError(data)
    return email_or_phone