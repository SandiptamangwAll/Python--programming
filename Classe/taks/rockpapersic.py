show1=input("what did the opponent 1 show? \t")
show2=input("what did the opponent 2 show? \t")
if show1=="scissor" and show2=="paper":
    print("opponenet 1 won")
elif show1=="scissor" and show2=="rock":
    print("opponent 2 won")
elif show1=="paper" and show2=="rock":
    print("opponent 1 won")
elif show1=="paper" and show2=="scissor":
    print("opponent 2 won")
elif show1=="rock" and show2=="paper":
    print("opponent 2 won")
elif show1=="rock" and show2=="scissor":
    print("opponent 1 won")
else:
    print("draw")