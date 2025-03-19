# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import re

notes = ["A", "B", "C", "D", "E", "F", "G"]
string_intervals = {}
def sharp_flat():
    tmp_note = "_#|b_"
    return tmp_note

def selectTuning2(tuning):
    fb = {}

    for i in set(tuning): # gets individual note (removes duplicates)

        fb[i] = []
        k = notes.index(i)  # index location of default notes list

        fret = 0 # start at fret zero
        while fret < 22:
            fb[i].append(notes[k]) # append note to string

            if not re.search("E|B", notes[k]):
                # tmp_note = sharp_flat()
                tmp_note = " "
                fb[i].append(tmp_note)  # add a function to specify the appropriate labelings of the sharps/flats
                fret += 1

            fret += 1
            k += 1

            if k == len(notes):  # when at end of notes list, reset to zero (essentially looping thru the note list A-G)
                k = 0

    fretboard = [[fret for fret in fb[string]] for string in tuning[::-1]]  # tuning[::-1] is the tuning list backwards

    return fretboard

def isRoot(strng, frt, rootnte):
    if fb[strng][frt] == rootnte:
        return True
    else:
        return False

def get_next_starting_fret(strng, frt, nextnote, ascend):
    numOfFrets = len(fb[strng])

    if fb[strng][frt] == nextnote:
        #print(f'{nextnote} was found on fret {frt}, string {strng}' )
        return frt
    elif ascend == True:
        for i in range(frt, -1, -1):  # start at fret, count backwards to 0
            # print(f'i is {i}')
            if fb[strng][i] == nextnote or i == 0:  # if notes match or hit fret 0
                frt = i  # assign i to frt, so we can start counting from frt
                break
    elif ascend == False:
        for i in range(frt, numOfFrets, 1):
            if fb[strng][i] == nextnote or i == numOfFrets:
                frt = i
                break

    return frt


def find_roots(strng, frt):

    rootLocations = {}
    root_note = fb[strng][frt]
    numOfFrets = len(fb[strng])
    frtCounter = frt
    # ascend = True

    print(f'Starting root is: {root_note}.\n'
          f'String: {fb[strng][0]}, fret: {frt}\n'
          f'Let\'s find the closest roots.')

    notes_asc = notes[notes.index(root_note):] + notes[:notes.index(root_note) + 1]
    for i in range(strng, -1, -1): # count strings backwards (towards high-e)
        rootLocations[i] = []
        ascend = True
        nextnote = notes_asc.pop(0) # remove first element
        frtCounter = get_next_starting_fret(i, frtCounter, nextnote, ascend) # find fret to start counting from

        for j in range(frtCounter, numOfFrets):
            if isRoot(i, j, root_note):
                rootLocations[i].append(j)
                if j != root_frt:
                    break

    frtCounter = frt
    notes_rev = notes[::-1]
    notes_desc = notes_rev[notes_rev.index(root_note):] + notes_rev[:notes_rev.index(root_note) + 1]
    # print(notes_desc)
    for i in range(strng, 6): # count string forwards (towards low-e) | for future changes, enable the 6 to be a custom low string number (i.e 7 or 8)
        if i not in rootLocations.keys():
            rootLocations[i] = [] # this will be problematic since it's already there. it might be overwritten

        ascend = False
        nextnote = notes_desc.pop(0)
        frtCounter = get_next_starting_fret(i, frtCounter, nextnote, ascend)  # find fret to start counting from

        for j in range(frtCounter, -1, -1):
            if isRoot(i, j, root_note):
                if j not in rootLocations[i]:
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

    root_strng = 5
    root_frt = 1

    for z in range(len(fb)):
        print(fb[z])

    rootLocs = find_roots(root_strng, root_frt)

    for i in sorted(rootLocs.keys()):
        print(i, rootLocs[i])