import random

print('야구 게임 시작!!')
print("경기 시작!!")
oc = 0
bc = 0
sc = 0
your_name =""

def comes_to_the_plate():
    global bc, sc, your_name
    your_name = input("선수이름을 입력하세요:  ")
    bc = 0
    sc = 0


comes_to_the_plate()

while True:
    pitcherIs = random.choice(['strike', 'ball'])
    #print(f"투수가 {pitcherIs}으로 던졌습니다.")

    your_choice = input("칠거야 말거야?(y or n):")

    if your_choice == 'y':
        your_hit = input("치고 싶은 방향를 입력하세요(s or b):")

    else:
        print("이걸 보는군")
        

    if your_choice == 'y':
        if your_hit in pitcherIs:
            print("쳤습니다!!")
            result = random.choice(['anta', 'homerun', 'out'])
            if result == 'anta':
                howlong = random.choice(['1', '2', '3'])
                print(f'{howlong}까지 갔습니다!')
                comes_to_the_plate()
            elif result == 'homerun':
                print(f'{your_name}이 홈런을 쳤습니다!!')
                comes_to_the_plate()
            else:
                print(f'OMG{your_name}is out')
                comes_to_the_plate()
                oc+=1
        else:
            print('아...이걸 못치노')
            sc+=1
    if your_choice == 'n':
        print(f"투수가 {pitcherIs}으로 던졌습니다.")
        if pitcherIs == 'strike':
            sc+=1
        else:
            bc+=1
    if sc>2:
        oc+=1
        print('아웃 입니다.')
        comes_to_the_plate()
    
    if oc>2:
        print("공수 교대")
        break
    
    print(f'oc:{oc}, sc:{sc}, bc:{bc}')
       

print("the end")

