# 2. 모듈 가져다 쓰기
# 2-1. import 모듈명
import datetime
import random
import math

now = datetime.datetime.now()
print(type(now))
print(now.strftime("%Y-%m-%d %H:%M"))

greetings = ["안녕하세요!", "반갑습니다!", "무엇을 도와드릴까요?"]
print(random.choice(greetings))

print(math.ceil(7 / 2))


# 2-2. from 모듈 import 기능
print("")
from datetime import datetime
from math import ceil as round_up

print(datetime.now().year)
print(round_up(3.2))


# 3. 내 모듈 만들기
# 3-1. 함수를 별도 파일로 옮기기
print("")

import app.chat_utils as chat_utils

conversation = []
chat_utils.add_message(conversation, "system", "너는 사내 규정 도우미다.")
chat_utils.add_message(conversation, "user", "연차는 며칠이야?")
print(chat_utils.format_history(conversation, show_system=True))
print(chat_utils.ALLOWED_ROLES)


