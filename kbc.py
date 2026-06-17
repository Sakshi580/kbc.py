questions=[
    ["which language was used to create fackbook?","python","french","javascript","php","none",4],
    ["who created python?","dennis ritchie","guido van Rossum","James Gosling","Bjran Strousstrup","none",2],
    ["what does HTML stands?","Hyper text markup language","High tech modern language ","high tech marker language","none",1]

]

levels = [1000,2000,3000,5000,10000,20000,30000]

money = 0

for i in range(0, len(questions)):
    question=questions[i]

    print(f"\n Question for Rs.{levels[i]}\n")
    print(question[0])
    print(f"1. {question[1]}      2. {question[2]}")
    print(f"3. {question[3]}      4. {question[4]}")

    reply=int(input("enter your answer with the option numbers only ="))

    if reply == question[-1]:
        print(f"correct answer, you have won Rs.{levels[i]}")

        money = levels[i]

        if i == 2:
            money == 3000

        elif i == 4:
            money == 10000

        elif i ==6:
            money == 30000

    else:
        print("wrong answer !")
        break 

    print(f"you have won money which is {money}")