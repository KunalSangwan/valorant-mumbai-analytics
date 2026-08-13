CREATE DATABASE valorant_db;
USE valorant_db;
SELECT * FROM valorant_mumbai_matches LIMIT 10;

/* Query 1: Agent Meta & Damage Efficiency Analysis (Highest Headshot % and Average Damage */
SELECT 
    agent,
    COUNT(*) AS total_picks,
    ROUND(AVG(kills), 1) AS avg_kills,
    ROUND(AVG(damage_dealt), 0) AS avg_damage,
    ROUND(AVG(hs_percent), 2) AS avg_hs_pct
FROM valorant_mumbai_matches
GROUP BY agent
ORDER BY avg_damage DESC;

/* Match MVP Identifier (CTE + Window Function) */
WITH RankedMatchPlayers AS (
    SELECT 
        match_id,
        map,
        player_name,
        agent,
        score,
        kills,
        damage_dealt,
        DENSE_RANK() OVER (PARTITION BY match_id ORDER BY score DESC) AS match_rank
    FROM valorant_mumbai_matches
)
SELECT 
    match_id,
    map,
    player_name,
    agent,
    score,
    kills,
    damage_dealt
FROM RankedMatchPlayers
WHERE match_rank = 1;

/* Rank Tier vs Headshot % & Combat Impact */

 