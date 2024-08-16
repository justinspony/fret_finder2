# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import re

notes = ["A", "B", "C", "D", "E", "F", "G"]

def sharp_flat():
    tmp_note = "_#|b_"
    return tmp_note

def selectTuning2(tuning):
    fb = {}

    for i in set(tuning):

        fb[i] = []
        k = notes.index(i)  # index number

        fret = 0
        while fret < 22:
            fb[i].append(notes[k])

            if not re.search("E|B", notes[k]):
                # tmp_note = sharp_flat()
                tmp_note = " "
                fb[i].append(tmp_note)  # add a function to specify the appropriate labelings of the sharps/flats
                fret += 1

            fret += 1
            k += 1

            if k == len(notes):  # when at end of notes list, reset to zero (essentially looping thru the note list A-G)
                k = 0

    fretboard = [[fret for fret in fb[string]] for string in tuning[::-1]]

    return fretboard

def isRoot(strng, frt, rootnte):

    if fb[strng][frt] == rootnte:
        return True
    else:
        return False

def find_roots(strng, frt):

    rootLocations = {}
    root_note = fb[strng][frt]
    numOfFrets = len(fb[strng]) - 1

    rootLocations[strng] = []
    rootLocations[strng].append(frt)

    print(f'Starting root is: {root_note}. Located on string: {fb[strng][0]}, fret: {frt}\n'
          f'Let\'s find the closest roots.')

    frtCounter = frt
    rootLocations[strng] = []
        # print(f'string is {strng}')
        # [rootLocations[strng].append(frtCounter) if isRoot(strng, frtCounter, root_note) for frtCounter in range(numOfFrets)]

    for i in range(strng, -1, -1):
        for j in range(frtCounter, numOfFrets):
            if isRoot(i, j, root_note):
                rootLocations[i] = []
                rootLocations[i].append(j)

    for i in range(strng + 1, 6):
        for j in range(frtCounter, -1, -1):
            if isRoot(i, j, root_note):
                rootLocations[i] = []
                rootLocations[i].append(j)
        """
        
        for frtCounter in range(frtCounter, 0, -1):
            if isRoot(strng, frtCounter, root_note):
                rootLocations[strng].append(frtCounter)
       
        while frtCounter <= numOfFrets:
            # print(f'fret is {frtCounter}')
            # rootLocations[strng].append(frtCounter) if isRoot(strng, frtCounter, root_note) else frtCounter = frtCounter + 1

            if isRoot(strng, frtCounter, root_note):
                rootLocations[strng].append(frtCounter)
                frtCounter += 1
            else:
                frtCounter += 1
        """


    return rootLocations


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    tuning = "EADGBE"
    # tuning = "DADGAD"
    # selectTuning(tuning)
    fb = selectTuning2(tuning)

    root_strng = 2
    root_frt = 12

    for z in range(len(fb)):
        print(fb[z])

    print(f'\n')

    rootLocs = find_roots(root_strng, root_frt)

    for i in sorted(rootLocs.keys()):
        print(i, rootLocs[i])