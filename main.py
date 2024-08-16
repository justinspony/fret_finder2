# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import re

notes = ["A", "B", "C", "D", "E", "F", "G"]

def selectTuning(tuning):
    intervaldict = {}

    #tuning = list(tuning[::-1])
    #tuning.pop()

    for i in range(len(tuning) - 1, 0, -1):
        curr_note = notes.index(tuning[i])
        next_note = notes.index(tuning[i - 1])

        if next_note < curr_note:
            print(notes[next_note:curr_note])
        else:
            print(notes[next_note:] + notes[:curr_note])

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


def find_roots(strng, frt):

    root_note = fb[strng][frt]
    print(f'Starting root is: {root_note}: {fb[strng][0]} string, fret: {frt}')

    # get interval different of each note on the 0th fret. use that to reference string jumps
    for i, j in enumerate(fb):
        print(i, j[0])


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    tuning = "EADGBE"
    # selectTuning(tuning)
    fb = selectTuning2(tuning)

    root_strng = 1
    root_frt = 8

    find_roots(root_strng, root_frt)

    for z in range(len(fb)):
        print(fb[z])

