a=open("C:\\Users\\dell\\Downloads\\sudhan\\python\\words_count.txt","w")
a.write("Hello world\n"
        "im sudharshan from salem")
a.close()
b=open("C:\\Users\\dell\\Downloads\\sudhan\\python\\words_count.txt","r")
c=b.read()
print(c)
words_count=0
for line in c:
    words=c.split()
    words_count=len(words)
print("number of words",words_count)