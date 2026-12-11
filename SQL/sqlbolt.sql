-- SQLBolt Ders 1: SELECT queries 101
-- Görev 1: Her filmin adını getir
SELECT Title
FROM Movies

SELECT Director
FROM Movies

SELECT Title, Director
FROM Movies

SELECT Title, Year
FROM Movies

SELECT * 
FROM Movies

--Görev 2:SQL Lesson 2: Queries with constraints (Pt. 1)

--Find the movie with a row id of 6 
SELECT Id, Title
FROM movies
WHERE ID = 6

--Find the movies released in the years between 2000 and 2010 
SELECT *
FROM movies
WHERE Year BETWEEN 2000 and 2010

--Find the movies not released in the years between 2000 and 2010 
SELECT *
FROM movies
WHERE Year not BETWEEN 2000 and 2010

--Find the first 5 Pixar movies and their release year
SELECT title, year FROM movies
ORDER BY year ASC
LIMIT 5;

--SQL Lesson 3: Queries with constraints (Pt. 2)

--Find all the Toy Story movies 
SELECT title, director FROM movies 
WHERE title LIKE "Toy Story%";

--Find all the movies directed by John Lasseter
SELECT Title, Director
FROM Movies
WHERE Director LIKE "John Lasseter";

--Find all the movies (and director) not directed by John Lasseter
SELECT Title, Director
FROM Movies
WHERE Director not LIKE "John Lasseter";

--Find all the WALL-* movies
SELECT Title
FROM Movies
WHERE Title LIKE "WALL-_%"

--SQL Lesson 4: Filtering and sorting Query results

--List all directors of Pixar movies (alphabetically), without duplicates
SELECT DISTINCT director 
FROM movies
ORDER BY director ASC;

--List the last four Pixar movies released (ordered from most recent to least)
SELECT title, year FROM movies
ORDER BY year DESC
LIMIT 4;

--List the first five Pixar movies sorted alphabetically
SELECT title, year FROM movies
ORDER BY Title ASC
LIMIT 5;

--List the next five Pixar movies sorted alphabetically
SELECT * FROM movies
ORDER BY title ASC
LIMIT 5 OFFSET 5;

--SQL Review: Simple SELECT Queries

--List all the Canadian cities and their populations
SELECT Country, Population, City FROM north_american_cities
WHERE Country ="Canada"

--Order all the cities in the United States by their latitude from north to south
SELECT * FROM north_american_cities
WHERE Country ="United States"
ORDER BY Latitude DESC

--List all the cities west of Chicago, ordered from west to east
SELECT city, longitude FROM north_american_cities
WHERE longitude < -87.629798
ORDER BY longitude ASC;

--List the two largest cities in Mexico (by population)
SELECT * FROM north_american_cities
WHERE Country = "Mexico"
ORDER BY Population DESC
LIMIT 2;

--List the third and fourth largest cities (by population) in the United States and their population
SELECT City, Population FROM north_american_cities
WHERE Country = "United States"
ORDER BY Population DESC
LIMIT 2 OFFSET 2

--SQL Lesson 6: Multi-table queries with JOINs

--Find the domestic and international sales for each movie
SELECT * FROM movies
INNER JOIN BoxOffice
    ON id = Movie_id;

--Show the sales numbers for each movie that did better internationally rather than domestically
SELECT * FROM movies
INNER JOIN BoxOffice
    ON id = Movie_id
WHERE international_sales > domestic_sales;

--List all the movies by their ratings in descending order
SELECT * FROM movies
INNER JOIN BoxOffice
    ON id = Movie_id
ORDER BY Rating DESC;

--SQL Lesson 7: OUTER JOINs

--Find the list of all buildings that have employees
SELECT DISTINCT Building FROM employees;
--2.yol
SELECT DISTINCT Building FROM Employees
INNER JOIN Buildings
    ON Buildings.Building_name = Employees.Building;

--Find the list of all buildings and their capacity
SELECT * FROM Buildings;

--List all buildings and the distinct employee roles in each building (including empty buildings)
SELECT DISTINCT building_name, Role FROM buildings
LEFT JOIN employees
    ON Buildings.Building_name = Employees.Building;


--SQL Lesson 8: A short note on NULLs


--Find the name and role of all employees who have not been assigned to a building 
SELECT Name, Role FROM employees
WHERE Building IS NULL;

--Find the names of the buildings that hold no employees
SELECT building_name FROM Buildings
LEFT JOIN Employees
    ON Buildings.Building_name = Employees.Building
WHERE Employees.Building IS NULL;


--SQL Lesson 9: Queries with expressions


--List all movies and their combined sales in millions of dollars 
SELECT Title,(domestic_sales + international_sales)/1000000 AS Combined_sales_millions
FROM Boxoffice
INNER JOIN Movies
    ON boxoffice.movie_id = movies.id;

--List all movies and their ratings in percent
SELECT Title, Rating*10 AS Rating_percent FROM movies
INNER JOIN Boxoffice
    ON boxoffice.movie_id = movies.id;

--List all movies that were released on even number years
SELECT Title, Year FROM movies
WHERE Year % 2 = 0;


--SQL Lesson 10: Queries with aggregates (Pt. 1)


--Find the longest time that an employee has been at the studio 
SELECT MAX(Years_employed) AS en_fazla_kalan FROM employees;

--For each role, find the average number of years employed by employees in that role
SELECT Role, AVG(Years_employed) AS ortalama_yil FROM employees
GROUP BY Role;

--Find the total number of employee years worked in each building
SELECT Building, SUM(Years_employed) AS toplam_yil FROM employees
GROUP BY Building;


--SQL Lesson 11: Queries with aggregates (Pt. 2)


--Find the number of Artists in the studio (without a HAVING clause)
SELECT COUNT(Role) AS TOPLAM FROM employees
WHERE Role = 'Artist';

--Find the number of Employees of each role in the studio
SELECT role, COUNT(*) AS calisan_sayisi
FROM employees
GROUP BY role;

--Find the total number of years employed by all Engineers
SELECT SUM(years_employed) AS TOPLAM
FROM employees
WHERE Role = 'Engineer';

--Ek (HAVING): Çalışan sayısı 3'ten fazla olan rolleri ve çalışan sayılarını bul
SELECT Role, COUNT(Role) AS TOPLAM
FROM employees
GROUP BY Role
HAVING COUNT(Role) > 3;


--SQL Lesson 12: Order of execution of a Query


--Find the number of movies each director has directed
SELECT Director, COUNT(Director) AS film_sayisi
FROM movies
GROUP BY Director;

--Find the total domestic and international sales that can be attributed to each director
SELECT Director, SUM(boxoffice.domestic_sales + boxoffice.international_sales) AS satislar
FROM movies
INNER JOIN Boxoffice
    ON boxoffice.movie_id = movies.id
GROUP BY Director;


--SQL Lesson 13: Inserting rows


--Add the studio's new production, Toy Story 4 to the list of movies (you can use any director)
INSERT INTO Movies
(Title)
VALUES ('Toy Story 4');

--Toy Story 4 has been released to critical acclaim! It had a rating of 8.7, and made 340 million domestically and 270 million internationally. Add the record to the BoxOffice table
INSERT INTO Boxoffice
(Movie_id, Rating, domestic_sales, international_sales)
VALUES(15,8.7,340000000,270000000);


--SQL Lesson 14: Updating rows


--The director for A Bug's Life is incorrect, it was actually directed by John Lasseter
UPDATE Movies
SET Director = 'John Lasseter'
WHERE Id = 2;

--The year that Toy Story 2 was released is incorrect, it was actually released in 1999
UPDATE Movies
SET Year = 1999
WHERE Id = 3;

--Both the title and director for Toy Story 8 is incorrect! The title should be "Toy Story 3" and it was directed by Lee Unkrich
UPDATE Movies
SET Title = 'Toy Story 3',
    Director = 'Lee Unkrich'
WHERE Id = 11;


--SQL Lesson 15: Deleting rows


--This database is getting too big, lets remove all movies that were released before 2005.
DELETE FROM Movies
WHERE Year < 2005;

--Andrew Stanton has also left the studio, so please remove all movies directed by him.
DELETE FROM Movies 
WHERE Director = 'Andrew Stanton';


--SQL Lesson 16: Creating tables



--Create a new table named Database with the following columns:
--– Name A string (text) describing the name of the database
--– Version A number (floating point) of the latest version of this database
--– Download_count An integer count of the number of times this database was downloaded
--This table has no constraints. 

CREATE TABLE Database (
    Name TEXT,
    Version FLOAT,
    Download_count INTEGER
);


--SQL Lesson 17: Altering tables


--Add a column named Aspect_ratio with a FLOAT data type to store the aspect-ratio each movie was released in. 
ALTER TABLE Movies
    ADD COLUMN Aspect_ratio FLOAT;

--Add another column named Language with a TEXT data type to store the language that the movie was released in. Ensure that the default for this language is English.
ALTER TABLE Movies
    ADD COLUMN Language TEXT
        default English;



--SQL Lesson 18: Dropping tables


--We've sadly reached the end of our lessons, lets clean up by removing the Movies table
DROP TABLE IF EXISTS Movies;

--And drop the BoxOffice table as well
DROP TABLE IF EXISTS Boxoffice;


--SQL Lesson X: To infinity and beyond!