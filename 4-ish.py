telefon_nomi = input("Telefoningiz nomini kiriting: ")
telefon_narxi = float(input("Telefoningiz narxini kiriting (dollarda): "))
telefon_soni = int(input("Nechta telefon sotib olmoqchisiz: "))

umimiy_narx = telefon_narxi * telefon_soni

print(f"========== Telefon profili ==========\nTelefon nomi: {telefon_nomi} \nTelefon narxi: {telefon_narxi} so'm \nSotib olinadigan telefonlar soni: {telefon_soni} \nUmumiy narx: {umimiy_narx} so'm\n=====================================")