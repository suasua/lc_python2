##############################1
print(17 / 5) # 3.4
print(17 // 5) # 3
print(17 % 5) # 2
print(2 ** 5) # 32
print(10 / 2) # 5.0
##############################2
tt = 7358
hour = str(tt // 3600)
minute = str(tt // 3600 / 60)
second = str(tt // 3600 % 60 )
print(hour + "시간 " + minute + "분 " + second + "초")
##############################3
bmax = 5000
ouse = 650
print(str(5000 // ouse) + "시간 " + str(5000 % ouse))
##############################4
print("44444444444444444444444444444444444444444444444")
x = 10
x += 5
x *= 2
x -= 6
x //= 4
print(x) #6
##############################5
print("55555555555555555555555555555555555")
print(2 + 3 * 4) #14
print((2 + 3) * 4) #20
print(10 - 4 / 2) #8.0
print(True or False and False) #true
##############################6
print("66666666666666666666666666666666666")
battery = 45
print(battery > 50) # false
print(20 <= battery < 50) # true
print(battery == 45) # true
print(battery != 45) # false
##############################4
print("777777777777777777777777777777777")
n = 24
print("짝수? ", n % 2 == 0)
print("3의 배수? ", n % 3 == 0)
print("3의 배수 혹은 5의 배수? ", n % 3 == 0 or n % 5 == 0)
##############################8
battery = 80
sbattery = 20
obstacle = False
emergency = False
print((battery >= sbattery) and (not obstacle) and (not emergency))
##############################9
zones = ["A", "B", "C"]
name = "A-MR-01"
print("B in ", "B" in zones)
print("D in ", "B" in zones)
print("name in ", "AMR" in name)
##############################10
a = [1, 2]
b = a
c = [1, 2]
print(a == b, a is b) # 주소가 같아서 둘다 트루
print(a == c, a is c) # true, false is는 주소값 비교

b.append(3) # b에 3을 추가
print(a)
print(a == c) # false 값이 아예 다름
 




