a=open("C:\\Users\\dell\\Downloads\\sudhan\\python\\character_count.txt","w")
a.write("Hello world\n"
        "im sudharshan salem")
a.close()
b=open("C:\\Users\\dell\\Downloads\\sudhan\\python\\character_count.txt","r")
c=b.read()
print(c)
char_count=0
for line in c:
    words=c.split()
    char_count+=len(line)
print("number of characters:",char_count)