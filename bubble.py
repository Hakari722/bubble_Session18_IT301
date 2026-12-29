"""
Thuật toán sắp xếp nổi bọt
Ý tưởng: đưa phần tử lớn nhất về cuối
"""

numbers = [5, 7, 1, 2, 8]
n = len(numbers)

for i in range(n - 1):
    flag = False
    for j in range(n - 1 - i):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
            flag = True
    if not flag:
        break

print("numbers", numbers)