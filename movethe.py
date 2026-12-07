from pathlib import Path
#import re
import os
# 1. Define the directory path

def movebackthe(pathtext):
    
    if pathtext[:4] == "The ":
        print("fix")
        for i, c in enumerate(pathtext):
           if c.isdigit():
                num = i
                break
                
        prefix = pathtext[:num]
        s = prefix[4:num-1]+",The "+pathtext[num:]
       # print(s)
        return pathtext

def fixthefiles(path,ext):
    directory = Path(os.path.join(path))
    #print(*directory.glob("*."+ext))
    for file_path in directory.glob("*."+ext):
        print(file_path)
        newpath = movebackthe(str(file_path))
        print("*",newpath)
        #os.rename(file_path,movebackthe(file_path))
        
fixthefiles('mp3','mp3')

# 2. Get all .txt files and read their contents
# Use rglob("*.txt") for recursive search in subdirectories
#all_contents = []
#print(*directory.glob('*.txt'))

text="The Maid Behind the Bar 64.mp3"


#print("os.rename(\""+text+"\",\""+movebackthe(text)+"\")")
    #all_contents.append(file_path.read_text(encoding="utf-8"))
#print(all_contents)
# 3. Concatenate and split by linefeeds
#concatenated_string = "\n".join(all_contents)
#lines_list = concatenated_string.splitlines()

#print(lines_list)


#clean_1=[re.sub(r'^\d{2}_', '', line) for line in lines_list]

#clean_2=[re.sub(r'^ ', '', line) for line in clean_1]
#clean_3=[re.sub(r'^[-]  ', '', line) for line in clean_2]



#clean_4 = list(set(clean_3))
#print(sorted(clean_3))
#print(*sorted(clean_4), sep='\n')
