EggModel = {
    "Fragile": 0,
    "Fall": 0,
    "Liquid": 0,
    "Spoiled": 0,
    "Breaks": 0,
    "Mess": 0,
    "Smell": 0
}

EggClauses = [
    (['Fragile', 'Fall'], 'Breaks'),
    (['Breaks', 'Liquid'], 'Mess'),
    (['Spoiled', 'Breaks'], 'Smell')
]

def change_states(a):
    i = 0
    EggModel["Breaks"] = 0
    EggModel["Mess"] = 0
    EggModel["Smell"] = 0
    for egg in EggModel:
        if i < 4:  # Only update the first four (Fragile, Fall, Liquid, Spoiled)
            EggModel[egg] = int(a[i])
            i += 1
        else:
            break

def print_current():
    print("Fragile | Fall | Liquid | Spoiled || Breaks | Mess | Smell")
    print("--------|------|--------|---------||--------|------|------")
    print(f"   {EggModel['Fragile']}    |  {EggModel['Fall']}   |   {EggModel['Liquid']}   |    {EggModel['Spoiled']}    ||   {EggModel['Breaks']}    |  {EggModel['Mess']}   |  {EggModel['Smell']}")

def check():
    for clause in range(len(EggClauses)):
        body, head = EggClauses[clause]
        j = 0
        for item in body:
            if EggModel[item] == 1:
                j += 1
        if j == len(body):  # If all premises are true
            EggModel[head] = 1

print("Evaluating all combinations of Fragile, Fall, Liquid, and Spoiled...\n")
for i in range(16):  # 16 combinations of 4 binary digits
    a = bin(i)[2:].zfill(4)  # Convert to binary and pad to 4 digits
    change_states(a)
    check()
    print(f"Combination {i + 1}: {a}")
    print_current()
    print("\n")
