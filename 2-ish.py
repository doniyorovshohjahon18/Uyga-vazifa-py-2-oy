daftar_narxi = float(input("Daftar narxini kiriting: "))
ruchka_narxi = float(input("Ruchka narxini kiriting: "))
daftar_soni = int(input("Nechta daftar sotib oldingiz: "))
ruchka_soni = int(input("Nechta ruchka sotib oldingiz: "))

jami_daftar_narxi = daftar_narxi * daftar_soni
jami_ruchka_narxi = ruchka_narxi * ruchka_soni
jami_jadval = jami_daftar_narxi + jami_ruchka_narxi
print(f"Jami daftar narxi: {jami_daftar_narxi} \nJami ruchka narxi: {jami_ruchka_narxi} \nJami xarajat: {jami_jadval}")