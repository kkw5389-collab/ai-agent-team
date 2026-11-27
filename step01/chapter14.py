# step01/chapter14.py
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)

print(response.status_code)
print(response.headers["Content-Type"])

data = response.json()
print(type(data))
print(data["id"], data["userId"])
print(data["title"])

print("")
response = requests.get(
    "https://jsonplaceholder.typicode.com/comments",
    params={"postId": 1},
    timeout=10,
)
print(response.url)

comments = response.json()
print(type(comments), len(comments))
print(comments[0]["email"])

print("")
new_post = {
    "title": "연차 신청 질문",
    "body": "연차는 며칠 전까지 신청해야 하나요?",
    "userId": 1,
}
response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post,
    timeout=10,
)
print(response.status_code)
print(response.json())


print("")
import requests


def fetch_post(post_id: int) -> dict | None:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()             # 4xx, 5xx이면 예외를 일으킨다
        return response.json()
    except requests.HTTPError as e:
        print(f"HTTP 에러: {e}")
    except requests.Timeout:
        print("응답 시간 초과")
    except requests.ConnectionError:
        print("서버에 연결할 수 없다")
    return None


print(fetch_post(1)["id"])
print(fetch_post(999))