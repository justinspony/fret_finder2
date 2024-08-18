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

def get_next_starting_fret(strng, frt, nextnote, ascend):

    if fb[strng][frt] == nextnote:
        return frt
    elif ascend == True:
        for i in range(frt, 0, -1):  # start at fret, count backwards to 0
            if fb[strng][i] == nextnote: # if notes match
                frt = i  # assign i to frt, so we can start counting from frt
                break
    elif ascend == False:
        print()

        # until next note is found
            #count backwards

    # every time you count up you equally subtract on the next string
    # no, you should automatically know the starting spot then count up
    # just to make it simple, start on same fret on next string, count up/back until next note is found. keep going

    return frt


def find_roots(strng, frt):

    rootLocations = {}
    root_note = fb[strng][frt]
    numOfFrets = len(fb[strng]) - 1
    frtCounter = frt
    # ascend = True

    print(f'Starting root is: {root_note}. Located on string: {fb[strng][0]}, fret: {frt}\n'
          f'Let\'s find the closest roots.')

    notes_asc = notes[notes.index(root_note):] + notes[:notes.index(root_note) + 1]
    print(notes_asc)
    for i in range(strng, -1, -1):
        rootLocations[i] = []
        ascend = True
        nextnote = notes_asc.pop(0)
        frtCounter = get_next_starting_fret(i, frt, nextnote, ascend)

        for j in range(frtCounter, numOfFrets):
            if isRoot(i, j, root_note):
                rootLocations[i].append(j)
                if j != root_frt:
                    break

    nextnote = notes.index(root_note)
    for i in range(strng + 1, 6):
        rootLocations[i] = []
        for j in range(frtCounter, -1, -1):
            if isRoot(i, j, root_note):
                rootLocations[i].append(j)
                if j != root_frt:
                    break

    return rootLocations


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    tuning = "EADGBE"
    # tuning = "DADGAD"
    # selectTuning(tuning)
    fb = selectTuning2(tuning)

    root_strng = 3
    root_frt = 10

    for z in range(len(fb)):
        print(fb[z])

    print(f'\n')

    rootLocs = find_roots(root_strng, root_frt)

    for i in sorted(rootLocs.keys()):
        print(i, rootLocs[i])