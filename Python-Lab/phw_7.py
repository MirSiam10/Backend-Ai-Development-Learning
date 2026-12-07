marks = {
    "Math": 89,
    "Eng": 77,
    "Phys": 90
}
total = 0
for n, m in marks.items():
    print(f"Mark for {n} is {m}")
    total += m

print("total_marks =", total)
print("avg_marks =", total/len(marks))

num = int(input())

for i in range(1,11):
       print(f"{num} x {i} =", num * i)