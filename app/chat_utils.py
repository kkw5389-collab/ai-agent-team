# step01/chat_utils.py
ALLOWED_ROLES = {"system", "user", "assistant"}
Message = dict[str, str]
Conversation = list[Message]

# 확장 — app/chat_utils.py
from datetime import datetime

def make_message(role, content):
    return {
        "role": role,
        "content": content,
        "time": datetime.now().strftime("%H:%M"),
    }


def add_message(conversation, role, content):
    conversation.append(make_message(role, content))


def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)



if __name__ == "__main__":
    test = []
    add_message(test, "user", "테스트 메시지")
    print(format_history(test))



def is_valid_message(message):
    roles = ['system', 'user', 'assistant']
    if message['role'] in roles and bool(message['content'].strip()):
        return True
    else:
        return False



def trim_history(conversation: Conversation, max_messages: int = 2) -> Conversation:
    system = [con for con in conversation if con['role'] == "system"]
    others = [con for con in conversation if con['role'] != "system"]
    return system + others[-max_messages:]


def search_regulations(keyword, path="data/regulations.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if keyword in line]
    

def estimate_tokens(text: str) -> int:
    tokens = len(text) // 2 + 1
    return tokens

def total_tokens(conversation: Conversation) -> int:
    total = 0
    for m in conversation:
        text = m['content']
        total += estimate_tokens(text)
        return total