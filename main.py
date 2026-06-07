def calculate_average(marks):
    return sum(marks) / len(marks)

marks = []

for i in range(4):
    mark = int(input(f"Enter mark {i+1}: "))
    marks.append(mark)

average = calculate_average(marks)

print("Average:", average)

if average >= 50:
    print("Pass")
else:
    print("Fail")