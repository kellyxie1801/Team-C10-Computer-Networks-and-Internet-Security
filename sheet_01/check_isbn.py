
def check_isbn(isbn: str) -> bool:
    numbers = [int(c) for c in isbn]
    c = numbers[0] + 3*numbers[1] + numbers[2] + 3*numbers[3] + numbers[4] + 3*numbers[5] + numbers[6] + 3*numbers[7] + numbers[8] + 3*numbers[9] + numbers[10] + 3*numbers[11] + numbers[12]
    return c%10==0

