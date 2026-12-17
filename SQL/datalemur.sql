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


--uppose you are given a table of candidates and their skills. How many candidates possess each of the different skills?
--Sort your answers based on the count of candidates, from highest to lowest.
SELECT
  skill,
  COUNT(skill)
FROM candidates
GROUP BY skill
ORDER BY count DESC;


--204 HAVING


--Use SQL's HAVING & MIN commands to find all FAANG stocks whose open share price was always greater than $100.
SELECT ticker, MIN(open) AS en_az
FROM stock_prices
GROUP BY ticker
HAVING MIN(open) > 100;


--Given a table of candidates and their technical skills, list the candidate IDs of candidates who have more than 2 technical skills.
SELECT candidate_id
FROM candidates
GROUP BY candidate_id
HAVING COUNT(skill) > 2;


--You want to find candidates who are proficient in Python, Tableau, and PostgreSQL.
--Write a query to list the candidates who possess all of the required skills for the job.
--Sort the output by candidate ID in ascending order.
SELECT candidate_id 
FROM candidates
WHERE skill IN ('Python', 'PostgreSQL', 'Tableau')
GROUP BY candidate_id
HAVING COUNT(skill) > 2
ORDER BY candidate_id ASC;


--205 SQL DISTINCT


--Write a query to retrieve the top three cities that have the highest number of completed trade orders listed in descending order.
--Output the city name and the corresponding number of completed trade orders.

SELECT city, COUNT(*) AS total_orders
FROM trades
INNER JOIN users
  ON trades.user_id = users.user_id
WHERE status = 'Completed'
GROUP BY city
ORDER BY COUNT(status) DESC
LIMIT 3;


--Assume you're given a table containing data on Amazon customers and their spending on products in different category.
--Write a query using COUNT DISTINCT to identify the number of unique products within each product category.

SELECT category, COUNT(DISTINCT product)
FROM product_spend
GROUP BY category;



--206 SQL ARITHMETIC


--Write a query to find the top 3 most profitable drugs sold, and how much profit they made. 
--Assume that there are no ties in the profits. 
--Display the result from the highest to the lowest total profit.

SELECT drug, total_sales - cogs AS total_profit
FROM pharmacy_sales
ORDER BY total_sales - cogs DESC
LIMIT 3;


--Write a query that outputs the name of each credit card and the difference in the number of issued cards between the month with the highest issuance cards and the lowest issuance. 
--Arrange the results based on the largest disparity.

SELECT card_name, MAX(issued_amount) - MIN(issued_amount) AS difference
FROM monthly_cards_issued
GROUP BY card_name
ORDER BY difference DESC;


--Display the stocks which had "big-mover months", and how many of those months they had. 
--Order your results from the stocks with the most, to least, "big-mover months".

SELECT ticker, COUNT(*) AS sayim
FROM stock_prices
WHERE ((close - open) / open) > 0.10 OR ((open - close) / open) > 0.10 
GROUP BY ticker
ORDER BY sayim DESC;