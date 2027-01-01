#!/usr/bin/python3
for i in range(99):
    ilk = i // 16
    son = i % 16
    if son == 10:
        son = "a"
    elif son == 11:
        son = 'b'
    elif son == 12:
        son = "c"
    elif son == 13:
        son = "d"
    elif son == 14:
        son = "e"
    elif son == 15:
        son = "f"
    else:
        son = son
    if ilk != 0:
        hex_hisse = "{}{}".format(ilk, son)
    else:
        hex_hisse = "{}".format(son)
    print("{} = 0x{}".format(i, hex_hisse))
