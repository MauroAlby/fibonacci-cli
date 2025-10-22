ascii_art = r"""
 _____ _            _____ _ _                                _ 
|_   _| |__   ___  |  ___(_) |__   ___  _ __   __ _  ___ ___(_)
  | | | '_ \ / _ \ | |_  | | '_ \ / _ \| '_ \ / _` |/ __/ __| |
  | | | | | |  __/ |  _| | | |_) | (_) | | | | (_| | (_| (__| |
 _|_| |_| |_|\___| |_|   |_|_.__/ \___/|_| |_|\__,_|\___\___|_|
/ ___|  ___  __ _ _   _  ___ _ __   ___ ___                    
\___ \ / _ \/ _` | | | |/ _ \ '_ \ / __/ _ \                   
 ___) |  __/ (_| | |_| |  __/ | | | (_|  __/                   
|____/ \___|\__, |\__,_|\___|_| |_|\___\___|                   
               |_|                                                                                  
"""
print(ascii_art)


def fibonacci(n):
    sequence = [0, 1]
    for _ in range(n - 2):
        sequence.append(sequence[-2] + sequence[-1])
    return sequence[:n]

while True:
    user_input = input("How many numbers do you want to generate? (q to Quit): ")
    if user_input.lower() == "q":
        break
    try:
        n = int(user_input)
        if n > 1000:
            print("Please insert a number under 1000.")
        elif n <= 0:
            print("Please insert a positive number.")
        else:
            print(fibonacci(n))
    except ValueError:
        print("Not a number.")