f=open("demo.txt","a")

f.write(" my name is ranjana thapa")
f.close
f=open("demos.txt","a")
f.close

import os
os.remove("demos.txt")