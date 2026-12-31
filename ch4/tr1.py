#######2
print("=================")
num = int(input("숫자 입력: "))
chkNum = "짝수" if num % 2 == 0 else "홀수"
print(str(num) + "은 " + chkNum + "입니다.")
#######3
print("=================")
num2 = int(input("숫자 입력: "))
print(str(num2) + "은 " + "음수" if num2 < 0 else "양수" if num2 > 0 else "0")
#######4
print("=================")
while (x :=int(input("x 입력: "))) == 0:
    print("0이 아닌 다른 값을 입력하세요")
while (y :=int(input("y 입력: "))) == 0:
    print("0이 아닌 다른 값을 입력하세요")

xChk = (x > 0)
yChk = (y > 0)
if xChk and yChk : print("1사분면")
elif not xChk and yChk : print("2사분면") 
elif not xChk and not yChk : print("3사분면")
elif xChk and not yChk : print("4사분면")
else : print("0이 아닌 다른 값을 입력하세요")

#######5
print("=================")
batteryState = int(input("배터리 상태 입력: "))
if (batteryState >= 80):
    print("충분")
elif (batteryState >= 50):
    print("보통")
elif (batteryState >= 20):
    print("부족")   
else : print("충전필요")
#######6

