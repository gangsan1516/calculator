
# ============================
# 파이썬 사칙연산 계산기
# ============================

# 덧셈
def add(a, b):
    return a + b


# 뺄셈
def subtract(a, b):
    return a - b


# 곱셈
def multiply(a, b):
    return a * b


# 나눗셈
def divide(a, b):
    if b == 0:
        return "0으로 나눌 수 없습니다."
    return a / b


# ============================
# 메인 프로그램
# ============================

print("==========================")
print("     사칙연산 계산기")
print("==========================")

try:
    # 숫자 입력
    num1 = float(input("첫 번째 숫자 입력: "))

    # 연산자 입력
    operator = input("연산자 입력 (+, -, *, /): ")

    # 두 번째 숫자 입력
    num2 = float(input("두 번째 숫자 입력: "))

    # 연산자에 따른 계산
    if operator == "+":
        result = add(num1, num2)

    elif operator == "-":
        result = subtract(num1, num2)

    elif operator == "*":
        result = multiply(num1, num2)

    elif operator == "/":
        result = divide(num1, num2)

    else:
        result = "잘못된 연산자입니다."

    # 계산 결과 출력
    print("--------------------------")
    print("계산 결과:", result)
    print("==========================")

except ValueError:
    print("숫자를 올바르게 입력해주세요.")
