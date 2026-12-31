print(type(10)) # int
print(type("10")) # str
print(type(3.0)) # float
print(type(True)) # boolean
print(type(None)) # boolean


robot2 = "AMR-02" # 첫시작은 숫자로 시작하면 안됨
my_name = "Tony" # 대시는 변수명이 들어갈 수없음
class1 = "A반" # 예약어는 사용 불가
battery_level = 80 # 변수명에 공백불가


x = 5 # 5
y = x # 5
x = 7 # 7
z = y # 5
y = 1 #1 
print(x, y, z) #7 1 5

name = "Tony"
age = 30
tall = 175.5
print(f"이름: {name} \n나이: {str(age)}\n키: {str(tall)}cm")

######################################## 5
robot_id = "AMR-2026-007"
robot_id_split = robot_id.split("-")
print("1)종류:" + robot_id_split[0])
print("2)연도:" + robot_id_split[1])
print("3)번호:" + robot_id_split[2])
print("4)거꾸로:" + robot_id[:-1])
######################################## 6
print("10" + "5") # str
print(int("10") + 5) # int
print(int(3.9)) # float
print(float("3.5") * 2) # float
######################################## 7
year = input("태어난 해:")
print("2027년에 ", 2027 - int(year), "살이 됩니다.")
######################################## 8
date = "2026-12-31"
print("-".join(date.split("-")))
######################################## 9
# replace로 쉼표를 없애고 숫자로 바꾼 뒤, 1000을 더한 값을 출력하세요.
price = "1,234,567"
print(price.replace(",", ""))
######################################## 10
# 양쪽 공백을 없애고 소문자로 바꾼 뒤, 아이디와 도메인을 나누어 출력하세요.
# • 소문자로 바꾸는 메서드는 lower()입니다. upper()와 반대입니다.
email = "  Tony@Example.com  "
print(email.strip(email).lower().split("@"))


