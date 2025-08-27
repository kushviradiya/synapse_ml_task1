from collections import Counter


runes = list("LxUmabcOS")

target = "LUMOS"
need = Counter(target.upper())   
have = Counter()                 

earliest_step = -1

for i in range(len(runes)):
    rune = runes[i].upper()
    have[rune] += 1

    
    can_form = True
    for ch in need:
        if have[ch] < need[ch]:
            can_form = False
            break

    if can_form:
        earliest_step = i + 1   
        break

print(earliest_step)
