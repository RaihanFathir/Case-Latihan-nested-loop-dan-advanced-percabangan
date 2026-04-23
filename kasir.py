print()
print("---Sistem Cashback---")
harga = int(input("Masukan total harga pembelian: Rp. "))
ongkir = int(input("Masukan total ongkir: Rp. "))
member = input("Apakah anda member(Yes/No): ")
hari = input("Hari transaksi: ").lower()

print()
print("---Hasil---")

#ongkir
if (ongkir >= 400000):
    print("Gratis ongkir 100%")

elif(ongkir >=250000):
    diskon_ongkir = (ongkir*75)/100
    total_ongkir = ongkir - diskon_ongkir
    print("Anda mendapat potongan ongkir sebesar 75%")
    print(f"Total ongkir:Rp.{total_ongkir}")
      
elif(ongkir >=150000):
    diskon_ongkir = (ongkir*50)/100
    total_ongkir = ongkir - diskon_ongkir
    print("Anda mendapat potongan ongkir sebesar 50%")
    print(f"Total ongkir:Rp.{total_ongkir}")

else:
      print(f"Total ongkir:Rp.{ongkir}")

#cashback
if (harga >= 300000):
    cashback_harga_belanja = 10/100
elif(harga >= 200000):
    cashback_harga_belanja = 7/100
elif(harga >= 100000):
  cashback_harga_belanja = 5/100
else:
    cashback_harga_belanja = 0

if (member == "Yes"):
    cashback_mamber = 5/100
    print("Anda mendapat tambahan cashback, anggota mamber premium")
else:
    cashback_mamber = 0

if(hari == "sabtu"):
    cashback_hari = 3/100
    print("Anda mendapat tambahan cashback karena berbelanja di hari sabtu")
else:
    cashback_hari = 0

#total cash back 15%
total_cashback = (cashback_harga_belanja + cashback_mamber + cashback_hari)
if (total_cashback >= 15/100):
    total_cashback = (15/100)*harga
    print(f"Anda mendapat cashback sebanyak: Rp.{total_cashback}")
else:
    back = total_cashback * harga
    print(f"Anda mendapat cashback sebanyak: Rp.{back}")

print()
    