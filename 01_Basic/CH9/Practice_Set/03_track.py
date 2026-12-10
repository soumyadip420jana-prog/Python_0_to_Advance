with open("Basic/CH9/Practice_Set/log.html") as f:
    c=f.read();

line=1
for i in c:
 if ("python" in c):
    print(f"yes line-no {line}")
    break
 line+=1

else:
    print("No")