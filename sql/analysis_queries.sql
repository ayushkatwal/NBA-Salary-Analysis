-- =========================================
-- HIGHEST-PAID PLAYERS
-- =========================================

SELECT Player, Team, Salary, G, MPG
FROM player_salary_analysis
ORDER BY Salary DESC
LIMIT 15;



-- =========================================
-- BEST VALUE CONTRACTS (WIN SHARES)
-- Lower SalaryPerWinShare = better value
-- =========================================

SELECT Player, Team, Salary, G, MPG, WS, SalaryPerWinShare
FROM player_salary_analysis
WHERE WS > 1
  AND G >= 30
  AND MPG >= 15
ORDER BY SalaryPerWinShare ASC
LIMIT 15;



-- =========================================
-- MOST OVERPAID PLAYERS (WIN SHARES)
-- Higher SalaryPerWinShare = worse value
-- =========================================

SELECT Player, Team, Salary, G, MPG, WS, SalaryPerWinShare
FROM player_salary_analysis
WHERE WS > 1
  AND G >= 30
  AND MPG >= 15
ORDER BY SalaryPerWinShare DESC
LIMIT 15;



-- =========================================
-- MOST EFFICIENT SCORERS BY CONTRACT
-- =========================================

SELECT Player, Team, Salary, G, MPG, PTS, SalaryPerPoint
FROM player_salary_analysis
WHERE PTS >= 10
  AND G >= 30
  AND MPG >= 20
ORDER BY SalaryPerPoint ASC
LIMIT 15;



-- =========================================
-- MOST EXPENSIVE SCORERS
-- =========================================

SELECT Player, Team, Salary, G, MPG, PTS, SalaryPerPoint
FROM player_salary_analysis
WHERE PTS >= 10
  AND G >= 30
  AND MPG >= 20
ORDER BY SalaryPerPoint DESC
LIMIT 15;



-- =========================================
-- BEST BPM VALUE CONTRACTS
-- =========================================

SELECT Player, Team, Salary, G, MPG, BPM, SalaryPerBPM
FROM player_salary_analysis
WHERE BPM > 1
  AND G >= 30
  AND MPG >= 15
ORDER BY SalaryPerBPM ASC
LIMIT 15;



-- =========================================
-- TEAM PAYROLL TOTALS
-- =========================================

SELECT Team,
       ROUND(SUM(Salary) / 1000000.0, 1) AS Payroll_Millions
FROM player_salary_analysis
GROUP BY Team
ORDER BY Payroll_Millions DESC;



-- =========================================
-- AVERAGE SALARY BY POSITION
-- Rotation players only
-- =========================================

SELECT Pos,
       COUNT(*) AS PlayerCount,
       ROUND(AVG(Salary) / 1000000.0, 1) AS AvgSalary_Millions
FROM player_salary_analysis
WHERE G >= 30
  AND MPG >= 15
GROUP BY Pos
ORDER BY AvgSalary_Millions DESC;



-- =========================================
-- HIGHEST BPM PLAYERS
-- =========================================

SELECT Player, Team, G, MPG, BPM, Salary
FROM player_salary_analysis
WHERE G >= 30
  AND MPG >= 15
ORDER BY BPM DESC
LIMIT 15;



-- =========================================
-- HIGHEST WIN SHARE PLAYERS
-- =========================================

SELECT Player, Team, G, MPG, WS, Salary
FROM player_salary_analysis
WHERE G >= 30
  AND MPG >= 15
ORDER BY WS DESC
LIMIT 15;



-- =========================================
-- MOST PRODUCTIVE PLAYERS (PRABS)
-- =========================================

SELECT Player, Team, G, MPG, PRABS, Salary
FROM player_salary_analysis
WHERE G >= 30
  AND MPG >= 15
ORDER BY PRABS DESC
LIMIT 15;



-- =========================================
-- BEST CONTRACTS BY PRABS
-- =========================================

SELECT Player, Team, G, MPG, PRABS, Salary, SalaryPerPRABS
FROM player_salary_analysis
WHERE PRABS >= 15
  AND G >= 30
  AND MPG >= 15
ORDER BY SalaryPerPRABS ASC
LIMIT 15;



-- =========================================
-- MOST EXPENSIVE CONTRACTS BY PRABS
-- =========================================

SELECT Player, Team, G, MPG, PRABS, Salary, SalaryPerPRABS
FROM player_salary_analysis
WHERE PRABS >= 15
  AND G >= 30
  AND MPG >= 15
ORDER BY SalaryPerPRABS DESC
LIMIT 15;



-- =========================================
-- MOST EFFICIENT SHOOTERS RELATIVE TO SALARY
-- =========================================

SELECT Player, Team, G, MPG, Salary, "TS%", SalaryPerTS
FROM player_salary_analysis
WHERE "TS%" >= 0.55
  AND G >= 30
  AND MPG >= 15
ORDER BY SalaryPerTS ASC
LIMIT 15;



-- =========================================
-- TOP PLAYMAKERS
-- =========================================

SELECT Player, Team, G, MPG, AST, Salary
FROM player_salary_analysis
WHERE G >= 30
  AND MPG >= 15
ORDER BY AST DESC
LIMIT 15;



-- =========================================
-- TOP REBOUNDERS
-- =========================================

SELECT Player, Team, G, MPG, TRB, Salary
FROM player_salary_analysis
WHERE G >= 30
  AND MPG >= 15
ORDER BY TRB DESC
LIMIT 15;



-- =========================================
-- TOP DEFENSIVE PLAYERS (STL + BLK)
-- =========================================

SELECT Player,
       Team,
       G,
       MPG,
       STL,
       BLK,
       ROUND(STL + BLK, 1) AS DefensiveStocks,
       Salary
FROM player_salary_analysis
WHERE G >= 30
  AND MPG >= 15
ORDER BY DefensiveStocks DESC
LIMIT 15;