try:
    num1 = float(input("Son kiriting: "))
    operator = input("Belgi kiriting (+, -, *, /): ").strip()
    num2 = float(input("Son kiriting: "))

    if operator == "+":
        natija = num1 + num2
    elif operator == "-":
        natija = num1 - num2
    elif operator == "*":
        natija = num1 * num2
    elif operator == "/":
        natija = num1 / num2
    else:
        raise ValueError("Noto'g'ri belgi kiritildi.")

except ValueError as e:
    print("Xatolik (ValueError): Son yoki belgi nato'g'ri kiritildi.", e)

except ZeroDivisionError:
    print("Xatolik (ZeroDivisionError): Nolga bo'lish mumkin emas!")

else:
    print(f"Natija: {natija}")

finally:
    print("Kalkulyator yakunlandi")