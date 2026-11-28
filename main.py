def build_matrix(String1, String2, match, mismatch, gap):
    rows = len(String1) + 1
    cols  = len(String2) + 1
    matrix, traceback = [[0 for k in range(cols)] for q in range(rows)], [["N/A" for k in range(cols)] for q in range(rows)]
    

    
    # Fill both matrixes with values
    for i in range(rows):
        for j in range(cols):

            # Set the first row numbers
            if (j == 0):
                matrix[i][j] = i*gap
                traceback[i][j] = "UP"
            elif(i == 0):
                matrix[i][j] = j*gap
                traceback[i][j] = "LEFT"
            else:

                # Check if the letters are equal
                if String1[i-1] == String2[j-1]:
                    match_int = match
                else:
                    match_int = mismatch


                # Cell (i,j) = the largest of these three: (matrix(i, j-1) + gap), (matrix(i-1,j) + gap), (matrix(i-1,j-1) + match_int)
                matrix[i][j], traceback[i][j] = max((matrix[i][j-1] + gap, "LEFT"), 
                                                    (matrix[i-1][j] + gap, "UP"), 
                                                    (matrix[i-1][j-1] + match_int, "DIAG"), 
                                                    key=lambda x: x[0])

    # Print them both out
    # for row in matrix:
    #     print(*row, sep="\t")
    # print("\n\n")
    # for row in traceback:
    #         print(*row, sep="\t")



    # Begin traceback

    aligned1 = ""
    aligned2 = ""
    
    i = rows - 1
    j = cols - 1
    while (i > 0 or j > 0):
        if traceback[i][j] == "DIAG":
            
            aligned1 = aligned1 + String1[i-1]
            aligned2 = aligned2 + String2[j-1]
            i -= 1
            j -= 1
        elif traceback[i][j] == "UP":
            
            aligned1 = aligned1 + String1[i-1]
            aligned2 = aligned2 + "-"
            i -= 1      
        elif traceback[i][j] == "LEFT":
            
            aligned1 = aligned1 + "-"
            aligned2 = aligned2 + String2[j-1]
            j -= 1
    
    return aligned1[::-1], aligned2[::-1], matrix[-1][-1]


def test(s1, s2, expected1, expected2, expected_score):
    a1, a2, score = build_matrix(s1, s2, 1, -1, -2)

    print("Actual      Expected")
    print(f"{a1:<12}{expected1}")
    print(f"{a2:<12}{expected2}")
    print(f"{score:<12}{expected_score}")
    print("--------------------")



# Algorithm validation
test("AAAA", "AAAA", "AAAA", "AAAA", 4)
test("AAAA", "TTTT", "AAAA", "TTTT", -4)
test("AGCT", "AG",   "AGCT", "AG--", -2)
test("AG", "AGCT",   "AG--", "AGCT", -2)
test("AGCT", "",     "AGCT", "----", -8)
test("", "",         "",     "",     0)
test("AGCG", "ACGG", "AGCG", "ACGG", 0)



# Reference codon compared against itself (control)
test("GGT", "GGT", "GGT", "GGT", 3)

# Published Kenyan K13 variant at codon 533
test("GGT", "GGA", "GGT", "GGA", 1)