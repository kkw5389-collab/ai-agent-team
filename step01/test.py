messages = [
    {'role':'user', 'content':'안녕'},
    {'role':'assistant', 'content':'안녕'},
    {'role':'user', 'content':'안녕'},
    {'role':'user', 'content':'안녕'}
]


value = [1 for m in messages if m["role"] == "user"]
print(value)
print(sum((1,1,1)))