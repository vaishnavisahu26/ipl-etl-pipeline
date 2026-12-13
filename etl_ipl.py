import pandas as pd      
import sqlite3              
from pathlib import Path
folder = Path(__file__).parent                    

matches = pd.read_csv(folder / 'matches.csv')          
deliveries = pd.read_csv(folder / 'deliveries.csv')    

print('Matches (rows, columns):', matches.shape)
print('Deliveries (rows, columns):', deliveries.shape)

print(pd.read_csv(folder / 'matches.csv').columns.tolist())
print(pd.read_csv(folder / 'deliveries.csv').columns.tolist())


matches = matches.drop_duplicates()
deliveries = deliveries.drop_duplicates()
team_names = {
    'Delhi Daredevils': 'Delhi Capitals',
    'Kings XI Punjab': 'Punjab Kings',
    'Royal Challengers Bangalore': 'Royal Challengers Bengaluru',
}

for col in ['team1', 'team2', 'toss_winner', 'winner']:
    matches[col] = matches[col].replace(team_names)

for col in ['batting_team', 'bowling_team']:
    deliveries[col] = deliveries[col].replace(team_names)

matches['winner'] = matches['winner'].fillna('No Result')
matches['city'] = matches['city'].fillna('Unknown')
matches['player_of_match'] = matches['player_of_match'].fillna('Unknown')
deliveries['dismissal_kind'] = deliveries['dismissal_kind'].fillna('None')
deliveries['player_dismissed'] = deliveries['player_dismissed'].fillna('None')

matches['date'] = pd.to_datetime(matches['date'], errors='coerce').dt.strftime('%Y-%m-%d')
print('Match ids are unique?', matches['id'].is_unique)
orphan = set(deliveries['match_id']) - set(matches['id'])
print('Unmatched Deliveries:', len(orphan))


conn = sqlite3.connect(folder / 'ipl.db')        

matches.to_sql('matches', conn, if_exists='replace', index=False)
deliveries.to_sql('deliveries', conn, if_exists='replace', index=False)
print('Data ipl.db is loaded')



def run(title, sql):
    print('\n' + title)
    print(pd.read_sql_query(sql, conn).to_string(index=False))
#query 1
run('Team-wise wins', '''
    SELECT winner, COUNT(*) AS wins
    FROM matches
    WHERE winner <> 'No Result'
    GROUP BY winner
    ORDER BY wins DESC
''')
#query2
run('Top 10 run scorers', '''
    SELECT batter, SUM(batsman_runs) AS runs
    FROM deliveries
    GROUP BY batter
    ORDER BY runs DESC
    LIMIT 10
''')

#query3
run('Top scorer of each season', '''
    WITH season_runs AS (
        SELECT m.season, d.batter, SUM(d.batsman_runs) AS runs
        FROM deliveries d
        JOIN matches m ON d.match_id = m.id
        GROUP BY m.season, d.batter
    ),
    ranked AS (
        SELECT season, batter, runs,
               RANK() OVER (PARTITION BY season ORDER BY runs DESC) AS rnk
        FROM season_runs
    )
    SELECT season, batter, runs
    FROM ranked
    WHERE rnk = 1
    ORDER BY season
''')

#query4
run('Toss winner ka win %', '''
    SELECT toss_decision,
           COUNT(*) AS matches,
           ROUND(100.0 * SUM(CASE WHEN toss_winner = winner THEN 1 ELSE 0 END) / COUNT(*), 1) AS win_pct
    FROM matches
    WHERE winner <> 'No Result'
    GROUP BY toss_decision
''')

conn.close()  

