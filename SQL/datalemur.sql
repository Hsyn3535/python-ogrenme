--202 SUM, AVG, COUNT

--Output the number of rows in the pharmacy_sales table. 

SELECT COUNT(*) 
FROM pharmacy_sales;


--Output the total number of drugs manufactured by Pfizer, and output the total sales for all the Pfizer drugs.
SELECT COUNT(DISTINCT drug), SUM(total_sales) AS "sum"
FROM pharmacy_sales
WHERE manufacturer = 'Pfizer';


--Write a SQL query using AVG to find the average open price for Google stock (which has a stock ticker symbol of 'GOOG').
SELECT AVG(open)
FROM stock_prices
WHERE ticker = 'GOOG';


--Use SQL's MIN command in this practice exercise, to find the lowest Microsoft stock (MSFT) ever opened at.
SELECT MIN(open) 
FROM stock_prices
WHERE ticker = 'MSFT';


--Use SQL's MAX command in this practice exercise, to find the highest Netflix stock (NFLX) ever opened at.
SELECT MAX(open) 
FROM stock_prices
WHERE ticker = 'NFLX';


--203 SQL GROUP BY 


--For every FAANG stock in the stock_prices dataset, write a SQL query to find the lowest price each stock ever opened at? 
--Be sure to also order your results by price, in descending order.
SELECT 
  ticker,
  MIN(open)
FROM stock_prices
GROUP BY ticker
ORDER BY min desc;


--uppose you are given a table of candidates and their skills. How many candidates possess each of the different skills? ,
--Sort your answers based on the count of candidates, from highest to lowest.
SELECT
  skill,
  COUNT(skill)
FROM candidates
GROUP BY skill
ORDER BY count DESC;


--
