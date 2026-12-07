for waiting_no in [1, 2, 3, 4 ]:
    print("대기번호 : {0}".format(waiting_no))
for waiting_no in range(5): # 1,2,3,4,5
    print("대기번호 : {0}".format(waiting_no))
for waiting_no in range(1, 6): # 1부터 6미만까지
    print("대기번호 : {0}".format(waiting_no))

starbucks = ["아이언맨", "토르", "아이 앰 그루트"]
for customer in starbucks: #스타벅스의 손님을 한 명씩 부르는 것
    print("{0}, 커피가 준비되었습니다.".format(customer))