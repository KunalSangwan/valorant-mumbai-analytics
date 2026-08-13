import json
import pandas as pd
import requests

# 1. Credentials
API_KEY = "HDEV-727661af-86c5-4231-af7a-86dcb1448e9d"

# Apni ya kisi active player ki ID daal
NAME = "BilliOfChaos"  # <--- Apni Riot ID
TAG = "MEOWW"  # <--- Apna Tag
REGION = "ap"

url = f"https://api.henrikdev.xyz/valorant/v3/matches/{REGION}/{NAME}/{TAG}?mode=competitive"
headers = {"Authorization": API_KEY}

print("Fetching and Parsing Live Valorant Matches...")
response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    matches = data.get("data", [])

    parsed_rows = []

    for match in matches:
        metadata = match.get("metadata", {})
        match_id = metadata.get("matchid")
        map_name = metadata.get("map")
        game_length = metadata.get("game_length")
        rounds_played = metadata.get("rounds_played")

        # Player stats loop
        for player in match.get("players", {}).get("all_players", []):
            stats = player.get("stats", {})

            # Calculate headshot percentage safely
            total_shots = (
                stats.get("headshots", 0)
                + stats.get("bodyshots", 0)
                + stats.get("legshots", 0)
            )
            hs_percent = (
                round((stats.get("headshots", 0) / total_shots) * 100, 2)
                if total_shots > 0
                else 0
            )

            parsed_rows.append(
                {
                    "match_id": match_id,
                    "map": map_name,
                    "rounds_played": rounds_played,
                    "game_length_mins": round(
                        game_length / 60, 2
                    ) if game_length else 0,
                    "player_name": player.get("name"),
                    "player_tag": player.get("tag"),
                    "team": player.get("team"),
                    "agent": player.get("character"),
                    "rank": player.get("currenttier_patched"),
                    "kills": stats.get("kills"),
                    "deaths": stats.get("deaths"),
                    "assists": stats.get("assists"),
                    "score": player.get("score"),
                    "damage_dealt": player.get("damage_made"),
                    "headshots": stats.get("headshots"),
                    "hs_percent": hs_percent,
                }
            )

    # DataFrame creation
    df = pd.DataFrame(parsed_rows)

    # Save to CSV
    csv_filename = "valorant_mumbai_matches.csv"
    df.to_csv(csv_filename, index=False)

    print("\n================ SUCCESS ================")
    print(f"Total Matches Processed: {len(matches)}")
    print(f"Total Player Records Extracted: {len(df)}")
    print(f"Dataset saved as: '{csv_filename}'")
    print("=========================================\n")

    # Display preview
    print("Data Preview (First 5 Rows):")
    print(
        df[
            [
                "player_name",
                "agent",
                "kills",
                "deaths",
                "damage_dealt",
                "hs_percent",
            ]
        ].head()
    )

else:
    print("Error:", response.status_code, response.text)