import sys

colors = { "r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5 }
distances = {}

for colorA in colors:
    for colorB in colors:
        indexA = colors[colorA]
        indexB = colors[colorB]
        if indexA < indexB:
            distance = indexB - indexA
        elif indexA == indexB:
            distance = len(colors)
        else:
            distance = len(colors) - indexA + indexB
        distances[f"{colorA}{colorB}"] = distance

for (colorA, colorB) in distances:
    print(f"{colorA} -> {colorB}: {distances[colorA + colorB]}")

if (len(sys.argv) > 1):
    instructions = sys.argv[1]
else:
    with open("2/a.txt", 'r') as f:
        instructions = f.readline().strip()


travel = 0;
lastColor = "r"
print("--- PATH ---")
for color in instructions:
    travel += distances[lastColor + color]
    print(f"{lastColor} -> {color}: {distances[lastColor + color]}")
    lastColor = color


print(travel)