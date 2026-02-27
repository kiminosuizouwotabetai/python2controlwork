def create_phone_number(lst: list) -> str:
    if not list:
        return 0
    else:
        return f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"
    

def duplicate_encode(text: str) -> str:
    """Решение для Задачи 2"""
    our_text = text.lower()
    symbols = list(our_text)
    result = []
    for i in range(len(symbols)):
        count = 0
        for k in range(len(symbols)):
            if symbols[k] == symbols[i]:
                count += 1
        if count == 1:
            result.append('(')
        else:
            result.append(')')
    return ''.join(result)
        

def is_valid_walk(walk: list) -> bool:
    if len(walk) != 10:
        return False
    n = 0
    w = 0
    s = 0
    e = 0
    for napravlenie in walk:
        if napravlenie == 'n':
            n += 1
        if napravlenie == 's':
            s += 1
        if napravlenie == 'w':
            w += 1
        if napravlenie == 'e':
            e += 1
    if n == s and w == e:
            return True
    else:
            return False
        
def move_zeros(lst: list) -> list:
    """Решение для Задачи 4"""
    pass

def find_uniq(lst: list):
    """Решение для Задачи 5"""
    pass
