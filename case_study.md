# EWP Task 8 – Project case study
Moghal Shabbir | UEL | MSc Computer Science – Industrial Placement

Problem: Repeated failed authentication attempts can be overlooked during manual log review.
Users: Junior SOC analysts and IT support teams.
Approach: A Python prototype reads synthetic CSV logs and counts failures by IP.
Technology: Python, CSV, JSON and unittest.
Challenge: Distinguishing normal login mistakes from suspicious patterns.
Solution: A simple threshold of three failures generates a review alert, not a confirmed incident.
Outcome: Seven synthetic events were processed, five failures counted and one alert generated. Four automated tests passed in the preparation environment.
Learning objectives: Understand log parsing, detection thresholds, testing and false positives. Student should run the prototype and add their own reflection before submission.
