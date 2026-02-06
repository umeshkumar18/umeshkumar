#create file and writing in it
f=open("file","w")
f.write("Hello world\n")
f.write("good Morning\n")
f.close()
f=open

#read from file
f=open("file","r")
print(f.read())
f.close

#appending in file
f=open("file1","a+")
f.write("good afternoon\n")
f.close()
f=open("file1","r")

#create new file
f1=open("file2","w")
for data in f:
    f1.write(data)
f.close()
f1.close()


