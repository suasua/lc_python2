x = 7
 
if x > 5:
    print("5보다 큽니다")
else:
    print("5 이하입니다")
 
age = 17
 
if age >= 19:
    print("성인")
elif age >= 13:
    print("청소년")
else:
    print("어린이")

    command = "stop"
 
# match 사용 (3.10 이상)
match command:
    case "go":
        print("출발")
    case "stop":
        print("정지")
    case _: # 나머지 전부 (else와 같음)
        print("모르는 명령")
 
# 같은 내용을 if로 작성
if command == "go":
    print("출발")
elif command == "stop":
    print("정지")
else:
    print("모르는 명령")
 