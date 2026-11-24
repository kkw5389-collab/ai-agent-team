# 변수 - 값에 붙이는 이름표
print("변수 - 값에 붙이는 이름표(지정 연산자)")
role = "user"
content = "연차는 며칠이야?"

print(role)
print(content)

model = "gpt-6-luna"      # str   문자열
max_tokens = 500           # int   정수
temperature = 0.7          # float 실수
stream = False             # bool  참/거짓
reply = None               # None  값 없음

print(type(model))
print(type(max_tokens))
print(type(temperature))
print(type(stream))
print(type(reply))

# 기본 자료형
print("")
print("기본 자료형")
user_input = "15"

print(user_input + "1")       # 문자열 + 문자열 = 이어 붙이기
print(int(user_input) + 1)    # 정수 + 정수 = 덧셈
print(str(15) + "일")         # 정수를 문자열로
print(float("0.7"))           # 문자열을 실수로

# 형(타입) 변환
print("")
print("형(타입) 변환")
total_days = 38
print(total_days // 7, total_days % 7)   # 38일은 몇 주 며칠?
print(10 / 4, 10 // 4, 2 ** 10)

# 산술 연산자
print("")
print("산술 연산자")
input_tokens = 1200     # 보낸 토큰
output_tokens = 350     # 받은 토큰
price_per_1k = 0.6      # 1,000 토큰당 가격 (가상)

cost = (input_tokens + output_tokens) / 1000 * price_per_1k
print(cost)
print(round(cost, 4))

# 비교/논리 연산자
print("")
print("비교 / 논리 연산자")
role = "user"
years = 2
is_admin = False

print(years >= 1)
print(years == 1)
print(role == "user")
print(years >= 1 and not is_admin)
print(role == "user" or role == "assistant")

# 대입(할당)연산자
print("")
print("대입(할당) 연산자")
count = 0
count += 1
count += 1
print(count)

# 실습
print("")
print("실습")

def leave_day(join_months):
    leave_days = join_months * 1
    print(leave_days)
    return

leave_day(8)

# 실습 2
print("")
print("실습 2")

def outwork(day, night):
    eat = 30000 * day
    nights = 100000 * night
    print(f"최대 출장비 : {(eat + nights):,}원")
    return

outwork(3, 2)

# 실습 3
print("")
print("실습 3")

def tokens_cost(chat_count):
    in_token = (chat_count * 800) / 1000
    out_token = (chat_count * 300) / 1000
    total_token = (in_token * 0.15) + (out_token * 0.6)
    print(f"총 비용 : {round(total_token, 2)}")
    return

tokens_cost(10)