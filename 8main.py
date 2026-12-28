try:
    kiritish = input("Baholarni vergul va xato bilan kiriting: ")
    baholar = list(map(int, kiritish.split(", ")))

    for baho in baholar:
        if baho < 1 or baho > 5:
            raise ValueError("Baho 1 dan 5 gacha bo'lishi kerak!")

    yaxshi_baholar = list(filter(lambda b: b in (4, 5), baholar))
    print(yaxshi_baholar)

except ValueError as xato:
    print("Xatolik:", xato)