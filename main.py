LINE = 'Give me a bounty and a deadline; I will ship the code, beat the board, and bring home the USDC.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
