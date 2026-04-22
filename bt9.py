a, b, c = map(int, input("Nhập vào đây: ").split())
if a + b > c and a + c > b and b + c > a:
    print("YES")
else:
    print("NO")