def pattern(string):
    low = len(set(string) - {"?"})
    high = len(string)
    if low <= 1: return 1;
    for i in range(low,high):
        guess = ["?"] * i;
        valid = True;
        for j in range(high):
            if string[j] == "?": continue;
            k = j % i
            if guess[k] == "?": guess[k] = string[j]
            if guess[k] != string[j]:
                valid = False;
                break;
        if valid:
            return i;
    return high


with open("Day04in.txt") as f:
    data = f.read().strip().split()

count = 0;
for line in data:
    num = pattern(line)
    print(line," ", num)
    count += pattern(line)

print(count)
print(pattern("".join(data)))
