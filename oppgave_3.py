import random
tall = int(random.randint(1, 10))

print("jett vilke tall jeg tenker på mellom 1 og 10")
for i in range(7):
    gjett = int(input(f"forsøk {i + 1}: "))
    if i == 6 and gjett != tall:
        print(f"Game over")
    elif gjett < tall:
        print("for lavt")
    elif gjett > tall:
        print("for høyt")
    else:
        print(f"grattis! du gjettet riktig på {i + 1} forsøk")
        break