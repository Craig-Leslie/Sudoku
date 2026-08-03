import tkinter as tk
from tkinter import *
from tkinter import filedialog as fd
from tkinter.messagebox import showinfo

rows = 9

completeRow = [1, 2, 3, 4, 5, 6, 7, 8, 9]


puzzle1 = [[0,7,0,5,8,3,0,2,0], 
          [0,5,9,2,0,0,3,0,0], 
          [3,4,0,0,0,6,5,0,7], 
          [7,9,5,0,0,0,6,3,2], 
          [0,0,3,6,9,7,1,0,0], 
          [6,8,0,0,0,2,7,0,0], 
          [9,1,4,8,3,5,0,7,6], 
          [0,3,0,7,0,1,4,9,5], 
          [5,6,7,4,2,9,0,1,3]
          ]

puzzle2 = [[8,1,0,5,0,7,4,0,0],
          [9,5,7,3,0,2,0,1,8],
          [4,0,2,6,1,0,5,0,9],
          [5,0,8,9,0,0,1,6,0],
          [0,6,9,8,7,0,2,0,0],
          [3,2,4,1,6,0,9,0,7],
          [7,0,0,4,0,6,0,2,0],
          [2,4,5,7,8,0,0,9,6],
          [6,0,0,2,0,9,7,5,0]]

# Assign puzzle
puzzle3 = [[6,1,9,0,0,5,0,0,3],
          [0,0,7,1,6,0,0,2,0],
          [0,0,0,9,7,0,5,0,1],
          [1,7,0,0,8,6,0,0,0],
          [4,9,0,0,0,0,6,7,0],
          [2,8,0,0,9,4,3,0,0],
          [3,5,0,0,0,7,0,0,9],
          [0,0,0,8,0,9,0,0,0],
          [0,0,0,3,0,2,1,0,7]]

puzzle = [[4,0,0,2,0,0,0,0,0],
          [0,5,0,0,6,0,0,0,0],
          [0,2,0,9,0,0,0,0,0],
          [0,4,5,0,0,0,0,7,0],
          [0,3,0,0,4,0,0,0,0],
          [9,0,0,0,0,8,2,1,0],
          [0,0,0,0,0,0,1,0,3],
          [2,8,7,5,1,0,0,9,6],
          [0,6,0,0,8,0,0,0,0]]

puzzle5 =  [[0,0,8,1,4,0,0,6,0],
           [1,0,3,2,0,0,5,0,0],
           [0,0,7,0,0,6,0,0,0],
           [0,3,0,0,0,0,1,0,6],
           [0,5,0,6,3,0,0,7,0],
           [9,0,6,0,0,0,0,4,0],
           [0,0,5,8,0,0,0,3,0],
           [0,0,0,0,6,1,0,5,8],
           [6,0,0,0,2,0,0,1,0]]

# Check that the puzzle has the same number of rows as columns
def checkPuzzleSquare(puzzle):
    for counter in range(len(puzzle)):
        if(len(puzzle[counter]) != len(puzzle)):
            return False
    return True

def solveEntryPuzzle():
    for row in range(len(puzzle)):
        for col in range(len(puzzle[row])):
            entryPuzzle[row][col].delete(0,END)
            entryPuzzle[row][col].insert(0,puzzle[row][col])
            checkEntryPuzzle()

def checkEntryPuzzle():
    correctCounter = 0
    for row in range(len(puzzle)):
        for col in range(len(puzzle[row])):
            try: 
                (int(entryPuzzle[row][col].get()))
            except:
                print("Error while casting, cell probably empty, continuing.")
                
            else:
                if (int(entryPuzzle[row][col].get()) == puzzle[row][col]):
                    entryPuzzle[row][col].configure(foreground="green")
                    correctCounter += 1
                else:
                    entryPuzzle[row][col].configure(foreground="red")
    #if correctCounter == 81:
    #    tk.messagebox.showinfo("Game Status Message",  "Game Won, Congratulations!")

# Print the puzzle in a readable way
def printPuzzle():
    for counter in range(len(puzzle)):
        print(puzzle[counter])
    #print("\n")
    return

# Cycle through the puzzle array to create a columns puzzle, where the rows are now columns
def getCols():
    puzzleCols = []
    # For every row in the puzzle
    for row in range(len(puzzle)):
        puzzleColArray = []
        # For the length of a row
        for inner in range(len(puzzle[0])):
            # Append a new array with the xth column value of each row
            puzzleColArray.append(puzzle[inner][row])
        # Add the new array to the puzzle column array
        puzzleCols.append(puzzleColArray)
    return puzzleCols


# Get an array containing the number of filled cells for each row
def getSum(puzzle):
    arraySums = []
    for counter in range(len(puzzle)):
        rowCount = 0
        for value in range(len(puzzle[counter])):
            if(isinstance(puzzle[counter][value], int)):
                if (puzzle[counter][value] > 0):
                    rowCount += 1
            # If the cell is an array of possible values we have to count it as filled
            else:
                rowCount += 1
        arraySums.append(rowCount)
    #print(arraySums)
    return arraySums

# Get the index of the most filled row of a puzzle, that isn't completely full.
def pickRow(rowSums):
    mostPopulatedRowIndex =- 1
    # Cycle through the array to find the largest number that is less than 9
    for counter in range(len(rowSums)):
        if (rowSums[counter] > mostPopulatedRowIndex and rowSums[counter] < 9):
            mostPopulatedRowIndex = counter
    return mostPopulatedRowIndex

# Based on the number of filled rows and columns, determine the optimal cell to look at
def chooseCell(rowSums, colSums, puzzleCols):
    # Print the index of the most filled row and column
    #print("Row: ", pickRow(rowSums))
    #print("Col: ", pickRow(colSums))

    # Use the largest row or column index
    # Then use this index to find the first row/column cell index containing a 0
    if pickRow(colSums) > pickRow(rowSums):
        optimalCell = [puzzleCols[pickRow(colSums)].index(0), pickRow(colSums)]

    else:
   #     return [puzzleCols[max(pickRow(colSums)].index(0)]
        optimalCell = [pickRow(rowSums), puzzle[pickRow(rowSums)].index(0)]
    # Use the maximum row/column index, and the row/column index of the associated 0 cell to create the optimal cell variable
    #print("Cell: ",optimalCell)
    return optimalCell

# Get an array containing the used values in the row, column and region of the optimal cell
def getUsedValues(curCell, puzzleCols):
    usedValuesArray = []

    # For every cell in the row/column of associated cell:
    for counter in range(len(puzzle[curCell[0]])):
        # If the chosen cell is a number
        if(isinstance(puzzle[curCell[0]][counter], int)):
            # If the number is greater than 0 and not already in the usedValueArray, add it to that array
            if(puzzle[curCell[0]][counter] > 0 and puzzle[curCell[0]][counter] not in usedValuesArray):
                usedValuesArray.append(puzzle[curCell[0]][counter])

        # We do the same as above except use puzzleCols to get the colum cells associated with the optimal cell
        if(isinstance(puzzleCols[curCell[1]][counter], int)):
            if(puzzleCols[curCell[1]][counter] > 0 and puzzleCols[curCell[1]][counter] not in usedValuesArray):
                usedValuesArray.append(puzzleCols[curCell[1]][counter])
            
    # Now we have to find the used values in the region 
    # Get the region index for the columns and rows (1-3)
    curRegionRowIndex = (curCell[0]//3) * 3
    curRegionColIndex = (curCell[1]//3) * 3

    # For each row/column in the region of the optimal cell
    for checkedRow in range(3):
        for checkedCol in range(3):
            # If the current selected cell in the region is an int (not a list of possible values)
            if(isinstance(puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol], int)):
                # If the current selected cell is greater than 0, and it's not already in the array then add it
                if(puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol] > 0 and puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol] not in usedValuesArray):
                    usedValuesArray.append(puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol])
    
    # Determine the unused values and put them in a list
    unusedValues = list(set(usedValuesArray) ^ set(completeRow))
    print("Unused values: ", unusedValues)

    # If there is only one unused value then it can be added to the puzzle
    if(len(unusedValues)== 1):
        insertValue(curCell, unusedValues, puzzleCols)

    # Otherwise we have to add the array to the puzzle
    else:
        insertArray(curCell, unusedValues)
        duplicativeArrayCheck(curCell)

    # Print the puzzle and repeat the passthrough
    printPuzzle()
    passthrough()

# Insert a value into optimal puzzle cell, then update corresponding region, row and column arrays
def insertValue(curCell, unusedValuesArray, puzzleCols):
    # Set the current cell to the only possible value
    #print("curCell: ",curCell)
    #print("unusedValuesArray: ", unusedValuesArray)
    puzzle[curCell[0]][curCell[1]] = unusedValuesArray[0]
    
    # For every cell in the current row
    for counter in range(len(puzzle[curCell[0]])):
        print(counter, curCell[1])

        # Check if possible values for each cell array contains new cell value
        if(isinstance(puzzle[curCell[0]][counter], list)):
            if((unusedValuesArray[0] in puzzle[curCell[0]][counter]) and counter != curCell[1]):
                # If so, remove it, as it is no longer a posssible value
                puzzle[curCell[0]][counter].remove(unusedValuesArray[0])
                # If this causes the possible values for this cell to be one, then it's the only possible value, run insertValue
                if(len(puzzle[curCell[0]][counter]) == 1):
                    #print("Recursive Route 1")
                    printPuzzle()
                    insertValue([curCell[0],counter], puzzle[curCell[0]][counter], puzzleCols)

        if(isinstance(puzzleCols[curCell[1]][counter], list)):
            if(unusedValuesArray[0] in puzzleCols[curCell[1]][counter] and counter != curCell[0]):
                # If so, remove it, as it is no longer a posssible value
                puzzleCols[curCell[1]][counter].remove(unusedValuesArray[0])
                # If this causes the possible values for this cell to be one, then it's the only possible value, run insertValue
                if(len(puzzleCols[curCell[1]][counter]) == 1):
                    #print("Recursive Route 2")
                    printPuzzle()
                    insertValue([counter,curCell[1]], puzzle[counter][curCell[1]], puzzleCols)

    # Now we check the region arrays
    # Get the region index again
    curRegionRowIndex = (curCell[0]//3) * 3
    curRegionColIndex = (curCell[1]//3) * 3

    # For every cell in the region
    for checkedRow in range(3):
        for checkedCol in range(3):
            # Check if the cell contains a list
            if(isinstance(puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol], list)):

                # If the new value is contained in that list (and the current cell is not the optimal cell)
                if(unusedValuesArray[0] in puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol] and curRegionRowIndex+checkedRow != curCell[0] and curRegionColIndex+checkedCol != curCell[1]):
                    # Remove the new value from the current cell list
                    puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol].remove(unusedValuesArray[0])
                    # If this causes the possible values for this cell to be one, then it's the only possible value, run insertValue
                    if(len(puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol]) == 1):
                        #print("Recursive Route 3")
                        printPuzzle()
                        insertValue([curRegionRowIndex+checkedRow,curRegionColIndex+checkedCol], puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol], puzzleCols)
    return

# If the optimal cell has multiple possible unused values, replace the empty cell with the array of possible unused values
def insertArray(curCell, unusedValuesArray):
    puzzle[curCell[0]][curCell[1]] = unusedValuesArray

def duplicativeArrayCheck(curCell):
# When adding an array to a cell, check if there are any identical arrays in the region, column or rows (seperately, e.g. identical arrays in a column and a row don't count)
    puzzleCols = getCols()

    # Check for dupes on row
    dupeCheckDrop(puzzle, curCell[0], False)

    # Check for dupes on col
    dupeCheckDrop(puzzleCols, curCell[1], True)

    # Check for dupes in region
    
    return


def dupeCheckDrop(curPuzzle, curCellValue, isCols):
    print("T1")
    identicalArrays=[]
    for row in range(len(curPuzzle[curCellValue])):
        if(isinstance(curPuzzle[curCellValue][row], list)):
            for innerRow in range(len(curPuzzle[curCellValue])):
                if(curPuzzle[curCellValue][row] == curPuzzle[curCellValue][innerRow] and row != innerRow):
                    identicalArrays.append(curPuzzle[curCellValue][innerRow])
    if(len(identicalArrays)>0):
        print("T2")

        for counter in range(len(identicalArrays)):
            # If the number of identical arrays equal the length of the array:
            if(len(identicalArrays[counter]) == identicalArrays.count(identicalArrays[counter])):
                # For each element in the identical array:
                for idenArrayCount in range(len(identicalArrays[counter])):
                    # Check every other array in the current row/column/region
                    for row in range(len(curPuzzle[curCellValue])):
                        # If an element in another array exists in the identical array
                        if(isinstance(curPuzzle[curCellValue][row], list)):
                            if(identicalArrays[counter][idenArrayCount] in curPuzzle[curCellValue][row] and identicalArrays[counter] != curPuzzle[curCellValue][row]):
                                # This element can be removed from that array
                                print("> ", identicalArrays[idenArrayCount])
                                print(row)
                                if(isCols):
                                    puzzle[row][curCellValue].remove(identicalArrays[counter][idenArrayCount])

                                else:
                                    puzzle[curCellValue][row].remove(identicalArrays[counter][idenArrayCount])
    return
    
# def getRowEmpties(curRow):
#     missingValues = []
#     missingValues = set(completeRow) ^ set(curRow)
#     missingValues = list(missingValues)
#     if 0 in missingValues:
#         missingValues.remove(0)
#     return missingValues

# def getZeroIndex(curRow):
#     zeroIndexes = []
#     for counter in range(len(curRow)):
#         if(curRow[counter] == 0):
#             zeroIndexes.append(counter)
#     return zeroIndexes

# def colCheck(curValue, curColIndex):
#     for counter in range(rows):
#         if puzzle[counter][curColIndex] == curValue:
#             print("We want to insert a ", curValue, " but there is already one in row ",counter+1,", column ",curColIndex+1)
#             return False
#     return True

# def regionCheck(curValue, curColIndex, curRowIndex):
#     curRegionRowIndex = (curRowIndex//3) * 3
#     curRegionColIndex = (curColIndex//3) * 3
#     for checkedRow in range(3):
#         for checkedCol in range(3):
#             if(puzzle[curRegionRowIndex+checkedRow][curRegionColIndex+checkedCol] == curValue):
#                 print("We cannot insert ",curValue," as there is already one in the region")
#                 return False
#     return True

def passthrough():
    print(checkPuzzleSquare(puzzle))
    puzzleCols = getCols()
    #print(set(completeRow) ^ set([1,2,3,4,5,6]))
    rowSums = getSum(puzzle)
    colSums = getSum(puzzleCols)

    if(sum(rowSums) == 81 and sum(colSums) == 81):
        print("Game won")
        
        printPuzzle()
        return

    curCell = chooseCell(rowSums, colSums, puzzleCols)
    getUsedValues(curCell, puzzleCols)

def genNewPuzzle(entryPuzzle):
    puzzleArray = puzzle

    for row in range(len(puzzleArray)):
        for col in range(len(puzzleArray[row])):
            entryPuzzle[row][col].delete(0,END)
            entryPuzzle[row][col].insert(0,puzzleArray[row][col])
    passthrough()



def inputVal(input_text):
    if (len(input_text) > 1) or (input_text not in ["","1","2","3","4","5","6","7","8","9"]):
        return False
    else:
        return True

def interfaceInit():
    
    root = tk.Tk()
    root.geometry('1920x1080')
    filename = "Initial"

    label_widget = Label(root)
    label_widget.pack()

    sudokuInput = tk.Frame(root, width=1700, bg='red')

    vcmd = root.register(inputVal)

    entryRows = []
    global entryPuzzle
    entryPuzzle = []

    for setupRow in range(9):
        entryRows = []
        for setupCol in range (9):
            inputCell = tk.Entry(sudokuInput, validate="key", validatecommand=(vcmd, "%P"), width=3, font=('calibre',25), justify="center")
            inputCell.grid(row=setupRow, column=setupCol)
            entryRows.append(inputCell)
        entryPuzzle.append(entryRows)
    sudokuInput.pack(side=tk.LEFT, fill=tk.Y)

    generatePuzzle = Button(root, text="Generate A Puzzle", command=lambda: genNewPuzzle(entryPuzzle))
    generatePuzzle.pack()

    checkPuzzle = Button(root, text="Check Puzzle", command=checkEntryPuzzle)
    checkPuzzle.pack()

    solvePuzzle = Button(root, text="Solve Puzzle", command=solveEntryPuzzle)
    solvePuzzle.pack()
    root.mainloop()

interfaceInit()
#passthrough()
print([1,2,3]==[1,2,3])
# curRowIndex = pickRow(rowSums)
# print("curRow: ", curRowIndex)
# missingValues = getRowEmpties(puzzle[curRowIndex])
# print("missingValues: ", missingValues)
# zeroIndexes = getZeroIndex(puzzle[curRowIndex])
# print("zeroIndexes: ", zeroIndexes)
# for curColPos in range(len(zeroIndexes)):
#     for curMissingValue in range(len(missingValues)):
#         print(curMissingValue, curColPos)
#         if(not(colCheck(missingValues[curMissingValue], zeroIndexes[0])) or not(regionCheck(missingValues[curMissingValue], zeroIndexes[0], curRowIndex))):
#             missingValues.remove(curMissingValue)

# print(puzzle[curRowIndex])

# Only add a value to the puzzle if all other missing values are invalid for that cell, otherwise we need a way to move onto another row. 
# zeroIndexes list also needs tweaking

# Program is getting stuck with harder puzzles, I think I know why:
#   Imagine a row that has the following cells containing possible value arrays: [1,2],[1,2],[1,5]
#   From this we can determine that 1 cannot be in the third cell, as the first 2 cells must contain either 1 or 2; no matter what, one of the cell has 1, the other cell has 2
#   Therefore we can eliminate 1 from being a possibility in the third cell, so that must contain 5.
#   Idk the best way to implement this  




# Once updated, run this function again to check for any new identical arrays