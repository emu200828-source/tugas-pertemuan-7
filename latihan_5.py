# Latihan 5: Konverter Suhu

def fahrenheit_ke_celsius(temp_f):
    temp_c = (temp_f - 32) * 5 / 9
    return temp_c

# Memanggil fungsi dengan nilai 98.6
hasil = fahrenheit_ke_celsius(98.6)
print(f"98.6 derajat Fahrenheit = {hasil} derajat Celsius")
