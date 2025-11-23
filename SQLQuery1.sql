-- Create a new database
CREATE DATABASE bangoodsdb;
GO

-- Use the new database
USE bangoodsdb;
GO

select * from Products;
SELECT COUNT(*) AS TotalRows
FROM dbo.Products;
SELECT category, COUNT(*) AS CountPerCategory
FROM dbo.Products
GROUP BY category
ORDER BY CountPerCategory DESC;

--Average price per category
SELECT category, AVG(price) AS AvgPrice
FROM dbo.Products
GROUP BY category
ORDER BY AvgPrice DESC;

--Average rating per category
SELECT category, AVG(rating) AS AvgRating
FROM dbo.Products
GROUP BY category
ORDER BY AvgRating DESC;

--Product count per category
SELECT category, COUNT(*) AS ProductCount
FROM dbo.Products
GROUP BY category
ORDER BY ProductCount DESC;

--Top 5 reviewed items per category
WITH RankedProducts AS (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY category ORDER BY review_count DESC) AS rn
    FROM dbo.Products
)
SELECT category, title, review_count, rating, price
FROM RankedProducts
WHERE rn <= 5
ORDER BY category, review_count DESC;

--Stock availability percentage
-- Example: If stock column exists
SELECT stock,
       COUNT(*) AS CountPerStock,
       (COUNT(*) * 100.0 / (SELECT COUNT(*) FROM dbo.Products)) AS Percentage
FROM dbo.Products
GROUP BY stock;

ALTER TABLE dbo.Products
ADD stock NVARCHAR(50);




--
