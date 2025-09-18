sepair(phrase):
#     encry = []
#     length = len(phrase) 
#     print(length)
#     i=0
#     while i < length:
#         if i + 1 < length:      # if we have a pair
#             pair = phrase[i] + phrase[i+1]
#         else:                   # if odd length, pad with 'x'
#             pair = phrase[i] + 'x'

#         if pair[0] == pair[1]:
#             new_pair = pair[0] + 'x'
#             encry.append(new_pair)
#             print(new_pair, i)
#             new_pair2 =pair[1] + phrase[i+2]
#             encry.append(new_pair2)
#             print(new_pair2, i)
#             i = i + 1
#         else:
#             print(pair, i)
#             encry.append(pair)
        
#         i +=2
            
        

#     return encry

# def encrypt(pairs , matrix):
#     for pair in range (pairs):
#         part1= pairs[pair][0]
#         part2= pairs[pair][1]
        
#         row1, col1 = search(part1, matrix)
#         row2, col2 = search(part2, matrix)
        
#         fullencrptarray = []
        
#         if col1 == col2 : #col prefernce
#             part1= matrix[((row1+1)%5)][col1] 
#             part2= matrix[((row1+1)%5)][col1] 
            
#         elif row1 == row2:
             
#             part1= matrix[col1][((row1+1)%5)]  
#             part2= matrix[col1][((row1+1)%5)] 
            
#         else :
#             part1 = matrix[row1][col2]
#             part2 = matrix[row2][col1]
            
        
        