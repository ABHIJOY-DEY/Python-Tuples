team_name = input()
game1_score = int(input())
game2_score = int(input())
game3_score = int(input())
game4_score = int(input())

team_performance = (team_name, (game1_score, game2_score, game3_score, game4_score))
match_scores = team_performance[1]
total_points = sum(match_scores)
best_performance = max(match_scores)

print("Team:", team_performance[0])
print("Total points:", total_points)
print("Best game:", best_performance)
