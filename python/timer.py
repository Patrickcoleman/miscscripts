def SecondstoFilled(row, seconds):
    minusvalue = 0

    for i in range(row + 1):
        minusvalue += 5 ** i

    ticktime = 5 ** row
    rowtime = 5 ** (row + 1)
    lit = 0
    rem = 0
    if seconds > 0:
        rem = seconds - minusvalue
        if rem < 0:
            lit = 0
        else:
            rem = rem // ticktime
            lit = rem + 1
            lit = lit % 5
            if lit == 0:
                lit = 5
    else:
        lit = 0
    print(f"Row {row} at second {seconds}, lit: {lit}, rem: {rem}, ")
    return lit




rows = [2]
seconds = list(range(160))

for i in rows:
    for j in seconds:
        answer = SecondstoFilled(i, j)