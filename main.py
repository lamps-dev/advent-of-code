# this is spaghetti code D:
# open with caution


# PART 1

with open("input.txt", "r") as f:
    file = f.readlines()

found_numbers = {}
i2 = 0


for i in list(file):
    num = i
    i2 += 1
    i3 = 0
    file1 = file
    for ii in file1:
        if ii == num:
            i3 += 1
            #print(f"{num} found {i3} times")
            if i3 > 5:
                print(f"{num}: {i3}")
                found_numbers[f"{num}"] = i3

i1 = 0
i3 = 0
i2 = 0

for i in found_numbers.keys():
    number = int(i.strip())
    print(number)
    if number > i2:
        if not i1:
            i1 = number
            #print(i1)
        elif not i2:
            i2 = number
            #print(i2)
        else:
            i3 = number
            #print(i3)


numberfinal = i1*i2*i3
print(f"{str("\n" * 5)}{numberfinal}: completed part 1 :3")

