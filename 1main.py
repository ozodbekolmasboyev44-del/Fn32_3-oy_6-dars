numbers = [12, 7, 8, 15, 20, 31, 44, 9, 16, 25]

def juft(son):
        if son %2 == 0:
                return son

now_numbers = list(filter(juft, numbers))
print(now_numbers)