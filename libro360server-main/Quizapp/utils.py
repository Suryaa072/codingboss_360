# utils.py
import random
import string

def generate_otp(length=6):
    """Generate a random OTP of the specified length."""
    otp = ''.join(random.choices(string.digits, k=length))
    return otp
