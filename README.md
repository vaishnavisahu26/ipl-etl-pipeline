# IPL Data Pipeline

This is a small project I made to learn ETL (extract, transform, load) using IPL data. I used Python and SQL.

## Data
I used the IPL Complete Dataset (2008-2024) from Kaggle. It has two files: matches.csv with 1,095 matches and deliveries.csv with 260,920 balls.

## What I did
First I read both files with pandas and then cleaned the data. I removed duplicate rows, filled empty cells (like winner and city), fixed the date format, and changed old team names to the current ones. For example, Delhi Daredevils became Delhi Capitals. I also checked that every match id is unique and that every delivery belongs to a match. Both checks passed.

After cleaning, I saved the data in a SQLite database called ipl.db. Then I wrote SQL queries to answer a few questions: which team won the most matches, who scored the most runs, who was the top scorer in each season, and whether winning the toss helps.

## What I found
- Teams that won the toss and chose to field won 53.9% of their matches (700 matches). Teams that chose to bat first won 45.4% (390 matches).
- Top run scorer by season: 2018 KS Williamson (735), 2019 DA Warner (692), 2020/21 KL Rahul (676), 2021 RD Gaikwad (635), 2022 JC Buttler (863), 2023 Shubman Gill (890), 2024 V Kohli (741).
- The dataset names the 2020 season as 2020/21.

## Problems I faced
At first Python could not find my csv files because they were in a different folder from my script. I fixed it by keeping everything in one folder. The old team names were also a problem, because the same team was showing up under two names.

## Tools
Python, pandas, SQLite, SQL (GROUP BY, JOIN, CTE, RANK)

## How to run
1. Download matches.csv and deliveries.csv from Kaggle and keep them in the same folder as the script.
2. Install pandas with `pip install pandas`.
3. Run `python etl_ipl.py`.

## What I want to learn next
I want to learn Airflow to schedule a pipeline like this, and try PostgreSQL and a cloud platform instead of SQLite.
