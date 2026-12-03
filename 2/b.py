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
        distances[(colorA, colorB)] = distance

for (colorA, colorB) in distances:
    print(f"{colorA} -> {colorB}: {distances[(colorA, colorB)]}")

if (len(sys.argv) > 1):
    instructions = sys.argv[1]
else:
    with open("2/a.txt", 'r') as f:
        instructions = f.readline().strip()

counts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
for color in instructions:
    counts[color] += 1

def get_next_color(currentColor, counts):
    nextColor = None
    for color in colors:
        if counts[color] == 0:
            continue
        if nextColor is None:
            nextColor = color
        if distances[(currentColor, color)] > distances[(currentColor, nextColor)]:
            print(f"Comparing {currentColor} -> {color} (distance: {distances[(currentColor, color)]}) with {currentColor} -> {nextColor} (distance: {distances[(currentColor, nextColor)]})")
            nextColor = color
    if nextColor is None:
        raise Exception("No next color found")
    print(f"Next color: {nextColor} from {currentColor} (distance: {distances[(currentColor, nextColor)]})")
    return nextColor

currentColor = "r"
modified_instructions = ""
while sum(counts.values()) > 0:
    nextColor = get_next_color(currentColor, counts)
    modified_instructions += nextColor*counts[nextColor]
    counts[nextColor] = 0

print(f"Modified instructions: {modified_instructions}")

travel = 0;
lastColor = "r"
print("--- PATH ---")
for color in modified_instructions:
    travel += distances[(lastColor, color)]
    print(f"{lastColor} -> {color}: {distances[(lastColor, color)]}")
    lastColor = color


print(travel)