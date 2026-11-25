# step01/chat_utils.py
ALLOWED_ROLES = {"system", "user", "assistant"}


def make_message(role, content):
    return {"role": role, "content": content}


def add_message(conversation, role, content):
    conversation.append(make_message(role, content))


def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)


print(f"chat_utils 모듈의 __name__: {__name__}")

if __name__ == "__main__":
    test = []
    add_message(test, "user", "테스트 메시지")
    print(format_history(test))