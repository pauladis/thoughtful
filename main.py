import pandas as pd
import math

def sort(width,  height, length, mass):

    try:    
        width = int(width)
        height = int(height)
        length = int(length)
        mass = int(mass)
    except:
        return "INVALID", 0, 0

    if min(width,  height, length, mass) <= 0:
        return "INVALID", 0, 0

    def is_heavy(mass):
        return mass >= 20

    def is_bulky(width,  height, length):
        if max(width,  height, length) >= 150:
            return True
        return (width * height * length) >= 1000000

    heavy = is_heavy(mass)
    bulk = is_bulky(width,  height, length)

    size = width * height * length

    if heavy and bulk:
        return "REJECTED", size, mass
    elif heavy or bulk:
        return "SPECIAL", size, mass
    else:
        return "STANDARD", size, mass
    

packages = pd.read_csv("packages.csv", usecols=["Width","Height","Length","Mass"])

SPE = 0
INV = 0
STA = 0
REJ = 0
size_sta = 0
size_spe = 0
size_rej = 0
mass_sta = 0
mass_spe = 0
mass_rej = 0
total = 0
max_size_sta = 0
max_size_spe = 0
max_size_rej = 0
max_mass_sta = 0
max_mass_spe = 0
max_mass_rej = 0
min_size_sta = 99999999999999999
min_size_spe = 99999999999999999
min_size_rej = 99999999999999999
min_mass_sta = 99999999999999999
min_mass_spe = 99999999999999999
min_mass_rej = 99999999999999999

for index, package in packages.iterrows():
    total += 1
    width, height, length, mass = package

    result, size, mass = sort(width, height, length, mass)
    if result == "STANDARD":
        STA += 1
        size_sta += size
        mass_sta += mass
        max_mass_sta = max(max_mass_sta, mass)
        min_mass_sta = min(min_mass_sta, mass)
        max_size_sta = max(max_size_sta, size)
        min_size_sta = min(min_size_sta, size)
    elif result == "SPECIAL":
        SPE += 1
        size_spe += size
        mass_spe += mass
        max_mass_spe = max(max_mass_spe, mass)
        min_mass_spe = min(min_mass_spe, mass)
        max_size_spe = max(max_size_spe, size)
        min_size_spe = min(min_size_spe, size)
    elif result == "INVALID":
        INV += 1
    elif result == "REJECTED":
        REJ += 1
        size_rej += size
        mass_rej += mass
        max_mass_rej = max(max_mass_rej, mass)
        min_mass_rej = min(min_mass_rej, mass)
        max_size_rej = max(max_size_rej, size)
        min_size_rej = min(min_size_rej, size)


print("The average size and mass by category:\n")

# avoid division by zero
def avg(total, val):
    return val / total if total else 0

print(f"{'Category':<10} | {'Count':<6} | {'Avg Size':<10} | {'Avg Mass':<10} | {'max Mass':<10} | {'min Mass':<10} | {'max size':<10} | {'min size':<10}")
print("-" * 46)
print(f"{'STANDARD':<10} | {STA:<6} | {avg(STA, size_sta):<10.2f} | {avg(STA, mass_sta):<10.2f} | {max_mass_sta:<10.2f} | {min_mass_sta:<10.2f} | {max_size_sta:<10.2f} | {min_size_sta:<10.2f}")
print(f"{'SPECIAL':<10} | {SPE:<6} | {avg(SPE, size_spe):<10.2f} | {avg(SPE, mass_spe):<10.2f} | {max_mass_spe:<10.2f} | {min_mass_spe:<10.2f} | {max_size_spe:<10.2f} | {min_size_spe:<10.2f}")
print(f"{'REJECTED':<10} | {REJ:<6} | {avg(REJ, size_rej):<10.2f} | {avg(REJ, mass_rej):<10.2f} | {max_mass_rej:<10.2f} | {min_mass_rej:<10.2f} | {max_size_rej:<10.2f} | {min_size_rej:<10.2f}")
print(f"{'INVALID':<10} | {INV:<6} | {'-':<10} | {'-':<10} | {'-':<10} | {'-':<10} | {'-':<10} | {'-':<10}")
