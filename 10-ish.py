ism = input("Ismingizni kiriting: ")
oylik_maosh = float(input("Oylik maoshingizni kiriting: "))
qoshimcha_daromad = float(input("Qo‘shimcha daromadingizni kiriting: "))

jami_daromad = oylik_maosh + qoshimcha_daromad

print(f"\n--- Daromad ma'lumotlari ---")
print(f"Ism: {ism}")
print(f"Oylik maosh: {oylik_maosh:,.2f} so'm")
print(f"Qo‘shimcha daromad: {qoshimcha_daromad:,.2f} so'm")
print(f"Jami daromad: {jami_daromad:,.2f} so'm")
