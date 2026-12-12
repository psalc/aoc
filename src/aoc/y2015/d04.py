from hashlib import md5

def validate_key(hash: str, leading_zeroes: int = 5) -> bool:
    if hash.startswith("0" * leading_zeroes):
        return True
    return False

def get_hex_value(secret_key: str, number: int) -> str:
    concat = secret_key + str(number)
    return md5(concat.encode('utf-8')).hexdigest()

def part_one(text: str) -> int:
    secret_key = text
    num = 1

    while True:
        hex = get_hex_value(secret_key, num)
        if validate_key(hex):
            return num
        num += 1
