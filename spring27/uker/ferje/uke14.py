rute = ["0000"]  # legg til én kode etter hver tur
for tur in range(1, len(rute)):
    print(tur, rute[tur - 1], "til", rute[tur])
print("Antall turer", len(rute) - 1)
