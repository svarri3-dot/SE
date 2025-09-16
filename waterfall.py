a = int(input())
b = int(input())
discriminant = b ** 2 - 4 * a * c 
if discriminant >= 0:
    root1 = b - math.srt(discriminant / 2 * a )
    root2 = b + math.sqrt(discriminant / 2 * a )
    print(root1, root2)
else:
    print("No Real Roots")