import pyotp


def generate_toptp(unic_code):
    if unic_code:
        totp = pyotp.TOTP(unic_code)

        return totp.now()
    else:
        return "000000"
