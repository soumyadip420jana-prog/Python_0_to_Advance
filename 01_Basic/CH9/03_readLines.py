
f=open("Basic/CH9/file3.txt")

# line=f.readlines()
# print(line,type(line))

line=f.readline();
while(line !=""):
    print(line)
    line=f.readline()

f.close()
