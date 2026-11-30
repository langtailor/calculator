
# 사칙연산 계산기

print("=== 사칙연산 계산기 ===")

# 1. 입력
a = float(input("첫 번째 숫자: "))
op = input("연산자 (+, -, *, /): ")
b = float(input("두 번째 숫자: "))

# 2. 처리 및 출력
if op == "+":
    print("결과:", a + b)

elif op == "-":
    print("결과:", a - b)

elif op == "*":
    print("결과:", a * b)

elif op == "/":
    if b == 0:
        print("0으로 나눌 수 없습니다.")
    else:
        print("결과:", a / b)

else:
    print("잘못된 연산자입니다.")
