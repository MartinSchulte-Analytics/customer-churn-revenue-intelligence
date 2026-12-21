-- Die Quote bezieht sich jeweils auf alle Kunden der Vertragsart.
SELECT Contract,
       COUNT(*) AS Kunden,
       SUM(Churn = 'Yes') AS Abgewandert,
       ROUND(100.0 * AVG(Churn = 'Yes'), 2) AS Quote_Prozent,
       SUM(CASE WHEN Churn = 'Yes' THEN Monatsbetrag_Cent ELSE 0 END) / 100.0
           AS Monatsentgelte_Abgewanderter
FROM kunden
GROUP BY Contract
ORDER BY Quote_Prozent DESC;
