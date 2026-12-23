input("Build a bit mask with one 1 at exactly that position. Press Enter")
for k in range(4):
    mask = 1<<k
    print("Bit: ",k," Mask: ",mask," Binary: ",bin(mask)[2:])
n = int(input("Enter A Number"))
input("Check if the Nth bit is set - AND with mask. Press Enter.")
result = (n>>2)&1
if result:
    print("n = ",n," Binary: ",bin(n)[2:]," bit 2 is ON. Your Guess: ")
else:
    print("n = ",n," Binary: ",bin(n)[2:]," bit 2 is not ON. Your Guess: ")