import numpy as np

salary=np.array([25000,30000,28000,50000,32000])

print(salary)

new_salary=(salary*0.12)+salary
print(new_salary)

runs=np.array([45,78,102,34,89,67,12,95])
total_runs=np.sum(runs)
print(total_runs)
average_runs=np.mean(runs)
print(average_runs)
highest_score=np.max(runs)
print(highest_score)
lowest_score=np.min(runs)
print(lowest_score)
difference_between_highest_and_lowest=np.ptp(runs)
print(difference_between_highest_and_lowest)
number_of_matches_played=runs.size
print(number_of_matches_played)

aptitude=np.array([75,48,82,67,91,55,39,88,62,79])
programming=np.array([80,65,75,45,95,60,70,85,55,72])
eligible_Students=np.where((aptitude>=60)&(programming>=60))
not_eligible_students=np.where((aptitude<60)|(programming<60))
average_aptitude_score=np.mean(aptitude)
average_programming_score=np.mean(programming)
highest_score_aptitude=np.max(aptitude)
highest_score_programming=np.max(programming)
students_who_qualified=np.intersect1d(eligible_Students,eligible_Students)
atleast_one_student_who_scored_above_90_in_either_test=np.where((aptitude>90)|(programming>90))

print("Eligible Students:", eligible_Students)
print("Not Eligible Students:", not_eligible_students)
print("Average Aptitude Score:", average_aptitude_score)
print("Average Programming Score:", average_programming_score)
print("Highest Score in Aptitude:", highest_score_aptitude)
print("Highest Score in Programming:", highest_score_programming)
print("Students who qualified in both tests:", students_who_qualified)
print("At least one student who scored above 90 in either test:", atleast_one_student_who_scored_above_90_in_either_test)