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

# 4. 컴프리헨션 — 반복문 한 줄로 작성하기

questions = []
for m in conversation:
    if m["role"] == "user":
        questions.append(m["content"])

print(questions)

questions = [
    m["content"]
    for m in conversation
    if m["role"] == "user"
]

print(questions)

# 4-2. 변환만 하기
print("")
length = [len(m["content"]) for m in conversation]
print(length)

# 4-3. 하나라도 만족하는가 — any()
print("")
print(any(word in text for word in banned))

# 4-4. 개수 세기 - 딕셔너리 + get()
counts = {}
for m in conversation:
    counts[m["role"]] = counts.get(m["role"], 0) + 1
print(counts)

# 실습
print("")
print("실습 1")

for m in conversation:
    if m["role"] == "assistant":
        print(f"🤖 {m["content"]}")

# 실습 2
print("")
print("실습 2")

contents = [m["role"] for m in conversation if len(m["content"]) >= 10]
print(contents)

# 실습 3
print("")
print("실습 3")
print("실습 3번은 parrot.py 파일에서 진행합니다.")