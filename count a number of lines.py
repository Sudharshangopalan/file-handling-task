a=open("C:\\Users\\dell\\Downloads\\sudhan\\python\\line_count.txt","w")
a.write("Hello world\n"
        "i'm sudharshan\n"
        "livewire")
a.close()
b=open("C:\\Users\\dell\\Downloads\\sudhan\\python\\line_count.txt","r")
c=b.read()
print(c)
line_count=0
for line in c:
    words=c.splitlines()
    line_count=len(words)
print("number of lines:",line_count)