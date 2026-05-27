import random
num_players = int(input("input the number of players in game"))
rounds = int(input("this is the number of rounds. Input the number you want"))
dice_results_round = []



for round in range(rounds):
    round += 1
    print(f'Round {round}')
    print(max_score_per_round)
    print(max_score)
    max_score = max(dice_results_round)
    for roll in range(1,4):
        dice_result = random.randint(1,6)
        dice_results_round.append(dice_result)
            
    max_score_per_round.append(max_score)
print(dice_result)