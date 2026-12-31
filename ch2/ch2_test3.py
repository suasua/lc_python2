# s = "Hello Python"
 
# print(s[0:5]) # Hello : 0번부터 5번 앞까지
# print(s[6:]) # Python : 6번부터 끝까지
# print(s[:5]) # Hello : 처음부터 5번 앞까지
# print(s[-6:]) # Python : 뒤에서 6번째부터 끝까지
# print(s[:]) # Hello Python : 전체
# print(s[:-1]) # Hello Pytho : 마지막 글자만 빼고
# print(s[::2]) # HloPto : 0번부터 두 칸씩
# print(s[1::2]) # el yhn : 1번부터 두 칸씩
# print(s[::-1]) # nohtyP olleH : 거꾸로

s = "  Hello Python  "

print(s.strip()) # 양쪽 공백 제거
print(s.strip().upper()) # 대문자로
print(s.strip().lower()) # 소문자로
print("a,b,c".split(",")) # 나누기
print("-".join(["a", "b", "c"])) # 합치기
print("banana".replace("a", "o")) # 바꾸기
print("banana".count("a")) # 개수
print("banana".find("n")) # 처음 나오는 위치 (없으면 -1)
print("robot.py".endswith(".py")) # 끝나는 글자 확인 
