import pandas as pd

df_teams = pd.read_csv("world_fifa_worldcup_teams.csv")
df_tournaments = pd.read_csv("world_fifa_worldcup_tournaments.csv")
df_matches = pd.read_csv("world_fifa_worldcup_matches.csv")
df_strikers = pd.read_csv("world_fifa_worldcup_strikers.csv")

df_matches_2002 = df_matches[df_matches["year"] == 2002]

teams_2002 = pd.concat([df_matches_2002["team_a_name"], df_matches_2002["team_b_name"]]).unique()
print("\n\nteams_2002:")
print(teams_2002)

#before 2002
df_matches_history = df_matches[df_matches["year"] < 2002]
germany_standard = {
    "West Germany": "Germany", 
    "East Germany": "Germany"
}
df_matches_history["team_a_name"] = df_matches_history["team_a_name"].replace(germany_standard)
df_matches_history["team_b_name"] = df_matches_history["team_b_name"].replace(germany_standard)
df_tournaments["winner"] = df_tournaments["winner"].replace(germany_standard)

goals_as_home_team = df_matches_history.groupby("team_a_name")["team_a_score"].sum().reset_index()
goals_as_home_team.columns = ["team_name", "goals_home"]
goals_as_visitor = df_matches_history.groupby("team_b_name")["team_b_score"].sum().reset_index()
goals_as_visitor.columns = ["team_name", "goals_visitor"]

total_goals = pd.merge(goals_as_home_team, goals_as_visitor, on="team_name", how="outer")
total_goals = total_goals.fillna(0)
total_goals["total_goals_scored"] = total_goals["goals_home"] + total_goals["goals_visitor"]

goals_before_2002_teams = total_goals[total_goals["team_name"].isin(teams_2002)]
print("\n\ngoals_before_2002_teams:")
print(goals_before_2002_teams.head())

df_all_winners_2002 = df_tournaments[df_tournaments["year"] < 2002]
all_winners = df_all_winners_2002["winner"].value_counts()
print("\n\nall_winners:")
print(all_winners.head())

#2002
df_2002_a = df_matches_2002[['team_a_name', 'team_a_score', 'team_b_score']].rename(
    columns={
        'team_a_name': 'team_name', 
        'team_a_score': 'pro_goals_2002', 
        'team_b_score': 'goals_conceded_2002'
    }
)
df_2002_b = df_matches_2002[['team_b_name', 'team_b_score', 'team_a_score']].rename(
    columns={
        'team_b_name': 'team_name', 
        'team_b_score': 'pro_goals_2002', 
        'team_a_score': 'goals_conceded_2002'
    }
)
df_2002 = pd.concat([df_2002_a, df_2002_b])
stats_2002 = df_2002.groupby("team_name").sum().reset_index()
stats_2002["goals_difference_2002"] = stats_2002["pro_goals_2002"] - stats_2002["goals_conceded_2002"]
print("\n\nstats_2002:")
print(stats_2002.head())

df_strikers = df_strikers.sort_values(by="goals_number", ascending=False)
print("\n\ndf_strikers:")
print(df_strikers.head())



goals_before_2002_teams.to_csv("goals_before_2002_teams.csv", index=False)
all_winners.to_csv("all_winners.csv", index=True) # index=True porque os países são o índice aqui
stats_2002.to_csv("stats_2002.csv", index=False)
df_strikers.to_csv("df_strikers.csv", index=False)