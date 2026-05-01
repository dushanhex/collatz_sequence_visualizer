def collatz(n):
    sequence = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        sequence.append(n)
    return sequence

num = int(input("Enter a number: "))
seq = collatz(num)

print(f"Steps: {len(seq) - 1}")
print(f"Peak value: {max(seq)}")
print(" → ".join(map(str, seq)))