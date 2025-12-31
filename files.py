f=open("happy.txt","r")
data=f.read()
new=data.replace("java","python")
print(new)
word="learning"
if(data.find(word)!= -1):
    print("found")
else:
    print("not found")
f.close()