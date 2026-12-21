-- Kundendauer in Monaten zum Zeitpunkt der Erhebung
WITH gruppen AS (
 SELECT *, CASE WHEN tenure <= 12 THEN '00-12'
                WHEN tenure <= 24 THEN '13-24'
                WHEN tenure <= 48 THEN '25-48'
                ELSE '49+' END AS Monate
 FROM kunden
)
SELECT Monate, Contract, COUNT(*) AS Kunden,
       SUM(Churn='Yes') AS Abgewandert,
       ROUND(100.0 * AVG(Churn='Yes'),2) AS Quote_Prozent,
       SUM(CASE WHEN Churn='Yes' THEN Monatsbetrag_Cent ELSE 0 END)/100.0
           AS Monatsentgelte_Abgewanderter
FROM gruppen
GROUP BY Monate, Contract
ORDER BY Monate, Quote_Prozent DESC;

