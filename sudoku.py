import sys

def possibility(lis,r,c): #This function finds possibilities and if possibility is 1 then it returns the possibility
    missingInRow = {i for i in range(1, 10)} - set(lis[r]) #Find missing numbers in the row
    missingInCol = {i for i in range(1, 10)} - set([lis[i][c] for i in range(9)]) #Find missing numbers in the column
    intersectionRowAndCol = missingInRow.intersection(missingInCol) #Find numbers missing in both the row and column
    row3x3 = (r // 3) * 3
    col3x3 = (c //3 ) * 3
    #Find missing numbers in the 3x3 grid containing the given cell
    missing_in_3x3 = {i for i in range(1,10)} - set([lis[r][c] for c in range(col3x3,col3x3 + 3) for r in range(row3x3,row3x3 + 3)])
    #Find numbers missing in the row, column, and 3x3 grid for the given cell
    intersectionRowAndColAnd3x3 = missing_in_3x3.intersection(intersectionRowAndCol)
    return intersectionRowAndColAnd3x3 #Return the common missing numbers

def sudokuSolver(lis,output,Step):
    for r in range(9):
        for c in range(9):
            if lis[r][c] == 0: #Check empty cells
                possibility(lis,r,c) #Find all possible numbers
                if len(possibility(lis,r,c)) == 1: #If there is 1 possible number, fill in the cell
                    lis[r][c] = list(possibility(lis,r,c))[0]
                    output.write("-"*18)
                    output.write(f"\nStep {Step} - {lis[r][c]} @ R{r+1}C{c+1}\n") #Write the step number, updated cell value, and its position
                    output.write("-"*18)
                    output.write("\n")
                    for subList in lis: #Write the updated Sudoku grid to the output
                        line = ' '.join(str(num) for num in subList)
                        output.write(line + '\n')
                    return

def main():
    inputFile = open(sys.argv[1], "r") #Open a file in read mode
    outputFile = open(sys.argv[2], "w") #Open a file in write mode

    numbersList = []
    for i in range(9):
        readInput = inputFile.readline() #Read a line from the input file
        numberList = [int(number) for number in readInput.split()] #Split the line into a list of numbers and convert each number to an integer
        numbersList.append(numberList)
    
    step = 0
    for b in range(9):
        while 0 in numbersList[b]: #Do as long as there are empty cells in sudoku.
            step = step + 1
            sudokuSolver(numbersList,outputFile,step) #Call the function to solve sudoku
    
    outputFile.write("-"*18)

    inputFile.close() #Close the input file
    outputFile.flush()
    outputFile.close() #Close the output file

if __name__ == "__main__": #call the main function
    main()