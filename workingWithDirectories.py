from pathlib import Path
##Absolute Path 
#c:\Program Files\Microsoft
##Relative Path
#documents\file.txt

path = Path()
for file in path.glob('*'):
    print(file)