marks={
    "ranjana":78,
    "diwash":99,
    "ram":"21"
}
print(marks,type(marks))
# print(marks[ranjana])
print(marks.items())
print(marks.keys())
marks.update({"ranjana":54})
print(marks)
print(marks.get("ranjana"))