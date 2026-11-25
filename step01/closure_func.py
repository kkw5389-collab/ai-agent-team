
# 클로저 함수 비유 설명
# 이해 : 클로저는 자신이 태어난 곳에서 필요한 정보를 기억하고 나오는 함수
def parents(allowance):  # 부모님이 심부름할 돈을 줌
    def kids(cost):     # 아이가 물건을 구매함
        return allowance - cost  # 거스름돈 반환
    return kids

dad = parents(10)
mom = parents(20)

print(dad(5))  # 5원
print(dad(3))  # 7원

print(mom(5))  # 15원
print(mom(3))  # 17원

print(dad.__closure__[0].cell_contents)