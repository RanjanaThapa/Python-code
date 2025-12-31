user=int(input("Enter your age:"))

if(user>=18):
    print("You are enough to drive")
else:
    print("Wait for some years to drive")


student = int(input("Enter the score of the student: "))

if 80 <= student <= 100:
    print("A")
elif 70 <= student <= 79:
    print("B")

elif 60 <= student <= 69:
    print("C")
elif 50 <= student <= 59:
    print("D")
else:
    print("F")
