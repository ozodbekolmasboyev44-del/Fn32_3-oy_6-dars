users = [
    "ali:ali@gmail.com",
    "vali:valigmail.com",
    "sobir:sobir@yahoo.com",
    "bakir:bakirgmail.com",
    "jalil:jalil@gmail.com"
]

togri_foydalanuvchilar = []

for user in users:
    ism, email = user.split(":")
    try:
        if "@" not in email or "." not in email:
            raise ValueError(f"{ism}ning emaili noto'g'ri: {email}")
        togri_foydalanuvchilar.append((ism, email))
    except ValueError as xato:
        print("Xatolik:", xato)

print("To'g'ri emailga ega foydalanuvchilar:", togri_foydalanuvchilar)