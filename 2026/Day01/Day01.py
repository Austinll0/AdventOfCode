with open("Day01in.txt") as f:
    data = f.read()

lines = data.strip().splitlines();

numbers = [int(x) for x in lines]

counts = {};

for i in range(len(numbers)):
    if numbers[i] in counts:
        counts[numbers[i]] = counts[numbers[i]] + 1;
    else:
        counts[numbers[i]] = 1;
val = 1;
for i in range(3):
    top = max(counts.values());
    print(top)
    for k in counts.keys():
        if counts[k] == top:
            val *= k
            counts.pop(k)
            break;

print(val)


val = 1;
for i in range(3):
    bot = min(counts.values());
    print(bot)
    for k in counts.keys():
        if counts[k] == bot:
            val *= k
            counts.pop(k)
            break;
print(val)
