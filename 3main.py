try:
    son = input("Sonlarni xato bilan kiriting: ")
    price = son.split()
    num= map(int,price)
    katta = list(filter(lambda x: x > 10, num))

    print("10 Dan katta sonlar: ",katta)
except ValueError:
    print("Xatolik: Iltimos faqat butun sonlarni xatosiz kiriting.")