donor_blood = input("Введите группу крови донора (A, B, AB или O): ").upper()
patient_blood = input("Введите группу крови пациента (A, B, AB или O): ").upper()
if donor_blood == patient_blood:
    print(f"✅ Переливание возможно: группа крови донора {donor_blood} совпадает с группой крови пациента {patient_blood}")
elif donor_blood == "O":
    print(f"✅ Переливание возможно: донор с нулевой группой крови (O) является универсальным донором для пациента с группой {patient_blood}")
else:
    print(f"❌ Переливание НЕВОЗМОЖНО: группа крови донора {donor_blood} несовместима с группой крови пациента {patient_blood}")