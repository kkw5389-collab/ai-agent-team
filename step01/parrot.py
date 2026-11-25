print("앵무새 챗봇입니다. '종료'를 입력하면 끝납니다.")
conversation = []
banned = ['주민등록번호', '비밀번호', '암호']

while True:
    user_input = input("👤 ").strip()

    if user_input == "종료":
        print("대화를 종료합니다.")
        break

    if user_input == "기록":
        print("---------대화 기록입니다---------")
        for mm in conversation:
            if mm["role"] == "user":
                print(f"👤 {mm["content"]}")
            if mm["role"] == "assistant":
                print(f"🤖 {mm["content"]}")
        continue

    if not user_input:
        continue

    is_banned = False

    for ban in banned:
        if ban in user_input:
            print(f"(경고) '{ban}' 금칙어가 입력되었습니다.")
            is_banned = True
            break

    if is_banned:
        continue

    conversation.append({"role": "user",
                        "content": user_input})
    reply = f"'{user_input}'라고 하셨네요."
    conversation.append({"role": "assistant",
                        "content": reply})
    print(f"🤖 {reply}")
   

print(f"총 메시지 수: {len(conversation)}")
