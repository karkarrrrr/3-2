students ={
    "철수":90,
    "민지":23,
    "김갑수":100
}

def add_student():
    name = input("이름: ")
    while True:
        try:
            socre = int(input("점수: "))
            students[name]=socre
            print(f"{name}의 점수{socre} 추가되었습니다 ")
            break
        except ValueError:
            print("숫자만 입력해주세요")    
            
        

def serch_student():
    name = input("검색할 이름: ")

    if name in students:
        print(f"{name}의 점수:{students[name]}")
    else:
        print("존재하지 않는 학생입니다")


while True:
    print("1.학생추가 2.학생검색 9.종료\n")
    try:
        choice = int(input("목록중 선택: "))
    except ValueError:
        print("숫자만 입력해주세요")
        continue
    
    if choice == 9:
        print("종료합니다")
        break
    elif choice == 1:
        print("학생 추가")
        add_student()
    elif choice == 2:
        print("학생 목록 확인")
        serch_student()

    