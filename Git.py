
strs = ["flower","glow","height"]

for i in range(len(strs[0])):
    
    if strs[0][i] == strs[1][i] == strs[2][i]:
        print(strs[0][i], end = "")
        
    else:
        break
    
print(" ")