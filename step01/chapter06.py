# 
conversation = [
    {"role": "system", "content": "너는 사내 규정 도우미다."},
    {"role": "user", "content": "연차는 며칠이야?"},
    {"role": "assistant", "content": "입사 1년 이상이면 연 15일이다."},
    {"role": "user", "content": "출장비 한도는?"},
    {"role": "assistant", "content": "식비 30,000원, 숙박비 100,000원이다."},
]

# 1-1. 기본 형태
print("")
message = conversation[1]

if message["role"] == "user":
    print("사용자 질문이다")

# 1-2. 여러 갈래
print("")
role = "assistant"

if role == "user":
    prefix = "👤"
elif role == "assistant":
    prefix = "🤖"
else:
    prefix = "⚙️"

print(prefix)

# 1-3. 빈 값 검사
print("")
user_input = "   "

if not user_input.strip():
    print("질문을 입력해 주세요.")

# 반복문 for
# 2-1. 대화 전체 훑기
print("")

for message in conversation:
    print(f"{message["role"]} : {message["content"]}")


# 2-2. 번호와 함께 enumerate()
print("")

for i, message in enumerate(conversation):
    print(i, message["role"])

# 2-3. 건너뛰기와 멈추기 — continue break
print("")

for message in conversation:
    if message["role"] == "system":
        continue
    if message["role"] == "user":
        print(f"👤 {message["content"]}")
    else:
        print(f"🤖 {message["content"]}")

# 금칙어 검사처럼 하나만 찾으면 되는 경우
print("")

banned = ["비밀번호", "주민번호", "계좌"]
text = "내 비밀번호를 바꾸고 싶어"

found = False
for word in banned:
    if word in text:
        found = True
        break          # 더 볼 필요 없으니 멈춘다
print(found)

# 2-4. 정해진 횟수만큼 — range()
print("")

for i in range(3):
    print(i)

# 3. 반복문 — while과 터미널 챗봇
print("")

print("앵무새 챗봇입니다. '종료'를 입력하면 끝납니다.")
conversation = []

while True:
    user_input = input("👤 ").strip()

    if user_input == "종료":
        print("대화를 종료합니다.")
        break
    if not user_input:
        continue

    conversation.append({"role": "user",
                         "content": user_input})
    reply = f"'{user_input}'라고 하셨네요."
    conversation.append({"role": "assistant",
                         "content": reply})
    print(f"🤖 {reply}")

print(f"총 메시지 수: {len(conversation)}")

print(conversation)