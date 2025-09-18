# 1 removing space
def removespace(str):
    size =len(str)
    new_str = ""
    for i in range (size):
        if str[i] != ' ':
            new_str += str[i]
    
    return new_str

# 2 filling encryotion matrix
def fill_mat(key):
    matrix = [[' ' for _ in range(5)] for _ in range(5)]
    # remove repetion in key
    new_key = ""
    for char in (key):
        if char not in new_key:
            new_key += char
        
        
    # print(new_key , len(new_key))# printing of new key and its kength
        
    index = 0
    alphabets = "abcdefghiklmnopqrstuvwxyz"
    k = 0 # index for alphabets
    for i in range (5):
        for j in range (5):
            if index < len(new_key):
                matrix[i][j] = new_key[index]
                index += 1
            
            else :
                while  k < len(alphabets)  and alphabets[k] in new_key:
                    k+=1
                if k < len(alphabets):
                    matrix[i][j] = alphabets[k]
                    k +=1
                else:
                    matrix[i][j] = ' '                                                         
                
    return matrix

# making pairs
def phrasepair(phrase):
    encry = []
    length = len(phrase) 
    
    i=0
    while i < length:
        if i + 1 < length:      # if we have a pair
            pair = phrase[i] + phrase[i+1]
        else:                   # if odd length, pad with 'x'
            pair = phrase[i] + 'x'

        if pair[0] == pair[1]:
            new_pair = pair[0] + 'x'
            encry.append(new_pair)
            # print(new_pair, i)
            new_pair2 =pair[1] + phrase[i+2]
            encry.append(new_pair2)
            # print(new_pair2, i)
            i = i + 1
        else:
            # print(pair, i)
            encry.append(pair)
        
        i +=2
            
    return encry

#finding index
def search(a ,  mat):
    for i in range (5):
        for j in range (5):
            if a == mat[i][j] :
                return i , j
            
            
# encryotion function
def encrypt(pairs , matrix):
    fullencrptarray = []
    for i in range (0,len(pairs)):
        part1= pairs[i][0]
        part2= pairs[i][1]
        
        row1, col1 = search(part1, matrix)
        row2, col2 = search(part2, matrix)
        
        
        if col1 == col2 : #col prefernce
            part1= matrix[((row1+1)%5)][col1] 
            part2= matrix[((row2+1)%5)][col1] 
            
        elif row1 == row2:
             
            part1= matrix[row1][((col1+1)%5)]  
            part2= matrix[row1][((col2+1)%5)] 
            
        else :
            part1 = matrix[row1][col2]
            part2 = matrix[row2][col1]
            
        new_pair = part1+part2
        fullencrptarray.append(new_pair)
        
    return fullencrptarray
            
        
        
            
        
#input from user
key = input("Enter the key of encryotion : ")
phrase = input("Enter the phrase to encrypt : ")

key = key.lower()
phrase = phrase.lower()


    
# key = "explanation"
# phrase = "information security is must to learn "
phrase = removespace(phrase)
key  = removespace(key)
matrix = fill_mat(key)

# for row in matrix:
#     print(*row) priting of filled encrypted matrix

pairs = phrasepair(phrase) # pairing done

encrypted = encrypt(pairs, matrix) #encrption
print("The input text is : ", phrase)
print("The encryption key is : ", key)
print("\n\n")

print("The encryoted text of input sentense is : \n",*encrypted)
    



