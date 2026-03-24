import csv 

def rangeMaker(unorganizedFrames):
    unorganizedFrames = [int(n) for n in unorganizedFrames]
    listOfFrames = []
    startRange = unorganizedFrames[0]
    endRange = unorganizedFrames[0]
    for n in unorganizedFrames[1:]:
        if n == endRange + 1:
            endRange = n
        else:
            if startRange == endRange:
                listOfFrames.append(str(startRange))
            else:
                listOfFrames.append(f"{startRange}-{endRange}")
            startRange = n 
            endRange = n
    if startRange == endRange:
        listOfFrames.append(str(startRange))
    else:
        listOfFrames.append(f"{startRange}-{endRange}")
    return listOfFrames


def projectOne():
    fileLocation = set()

    with open("Xytech_fall2025.txt") as workorder:
        for line in workorder:
            line = line.strip()
            if line.startswith("/"):
                fileLocation.add(line)
    listOfFrames = []

    with open("Baselight_export_fall2025.txt", 'r') as baselight:
        for line in baselight:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            for i, part in enumerate(parts):
                if part.isdigit():
                    location = " ".join(parts[:i])
                    frames = parts[i:]
                    break
            else:
                continue
            foundInWO = None

            for locationFound in fileLocation:
                if location.endswith(locationFound.split("/production/")[-1]):
                    foundInWO = locationFound
                    break
            if not foundInWO:
                continue
            ranged = rangeMaker(frames)
            for frameRange in ranged:
                if '-' in frameRange:
                    startRange = int(frameRange.split('-')[0])
                else:
                    startRange = int(frameRange)
                listOfFrames.append([foundInWO, frameRange, startRange])

    with open("projectOne.csv", "w", newline='') as projectOne:
        writer = csv.writer(projectOne)
        writer.writerow(["Show Location", "Frames to Fix"])
        for row in listOfFrames:
            writer.writerow(row[:2])
projectOne()