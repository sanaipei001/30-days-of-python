# Day 8 - Weight conversion (kg <-> lbs)
def kg_to_lbs(kg): return kg * 2.20462
def lbs_to_kg(lbs): return lbs / 2.20462

mode = input("Convert (1) kg->lbs or (2) lbs->kg? ")
if mode == "1":
    kg = float(input("Kg: "))
    print(f"{kg} kg = {kg_to_lbs(kg):.2f} lbs")
else:
    lbs = float(input("Lbs: "))
    print(f"{lbs} lbs = {lbs_to_kg(lbs):.2f} kg")
