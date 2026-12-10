print("^^^^^CLASSROOM POINTS CALCULATOR^^^^^")
print()
team_1 = 115
team_2 = 96
team_3 = 74
team_4 = 157
team_5 = 123
print("team_1 = 115")
print("team_2 = 96")
print("team_3 = 74")
print("team_4 = 157")
print("team_5 = 123")
print()
total_points = team_1 + team_2 + team_3 + team_4 + team_5
print("Total points :",total_points, "points")
average = total_points // 5
print("Average points per group :",average, "points")
print()
stars_per_point = 2
total_reward_stars = total_points * stars_per_point

print("Total reward stars :",total_reward_stars, "stars")

boxes = total_reward_stars // 5
print("Total boxes :",boxes, "boxes")
leftover = total_reward_stars % 5
print("Total leftover :",leftover, "stars")
print()
last_week_total_points = 510

print("Better than last week?   ", last_week_total_points < total_points)
print("Worse than last week?   ", last_week_total_points > total_points)
print("Same as last week?   ", last_week_total_points == total_points)
print()
print()
total_points += 30
print("After bonus points:", total_points)

total_points -= 15
print("After missed tasks:", total_points)
print()
total_reward_stars = total_points * stars_per_point
boxes = total_reward_stars // 5
print()
print("Final boxes packed :", boxes)