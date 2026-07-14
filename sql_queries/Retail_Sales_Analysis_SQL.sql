
-- Query 1: Total Sales
SELECT ROUND(SUM(Sales),2) AS Total_Sales
FROM cleaned_retail_data;


-- Query 2: Total Profit
SELECT ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data;


-- Query 3: Total Orders
SELECT COUNT(*) AS Total_Orders
FROM cleaned_retail_data;


-- Query 4: Total Sales by Region
SELECT Region,
       ROUND(SUM(Sales),2) AS Total_Sales
FROM cleaned_retail_data
GROUP BY Region
ORDER BY Total_Sales DESC;


-- Query 5: Total Profit by Category
SELECT Category,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data
GROUP BY Category
ORDER BY Total_Profit DESC;


-- Query 6: Top 10 Customers by Sales
SELECT `Customer Name`,
       ROUND(SUM(Sales),2) AS Total_Sales
FROM cleaned_retail_data
GROUP BY `Customer Name`
ORDER BY Total_Sales DESC
LIMIT 10;


-- Query 7: Profit by Segment
SELECT Segment,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data
GROUP BY Segment
ORDER BY Total_Profit DESC;


-- Query 8: Top 10 States by Sales
SELECT State,
       ROUND(SUM(Sales),2) AS Total_Sales
FROM cleaned_retail_data
GROUP BY State
ORDER BY Total_Sales DESC
LIMIT 10;


-- Query 9: Monthly Sales Trend
SELECT Year,
       Month_Name,
       ROUND(SUM(Sales),2) AS Total_Sales
FROM cleaned_retail_data
GROUP BY Year, Month, Month_Name
ORDER BY Year, Month;


-- Query 10: Loss-Making Products
SELECT `Product Name`,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data
GROUP BY `Product Name`
HAVING SUM(Profit) < 0
ORDER BY Total_Profit;


-- Query 11: Top 5 Profitable Products
SELECT `Product Name`,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data
GROUP BY `Product Name`
ORDER BY Total_Profit DESC
LIMIT 5;


-- Query 12: Top 10 Customers by Profit
SELECT `Customer Name`,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data
GROUP BY `Customer Name`
ORDER BY Total_Profit DESC
LIMIT 10;


-- Query 13: Sales by Sub-Category
SELECT `Sub-Category`,
       ROUND(SUM(Sales),2) AS Total_Sales
FROM cleaned_retail_data
GROUP BY `Sub-Category`
ORDER BY Total_Sales DESC;


-- Query 14: Profit by Sub-Category
SELECT `Sub-Category`,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data
GROUP BY `Sub-Category`
ORDER BY Total_Profit DESC;


-- Query 15: State with Highest Profit
SELECT State,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data
GROUP BY State
ORDER BY Total_Profit DESC
LIMIT 1;


-- Query 16: Category with Lowest Profit
SELECT Category,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM cleaned_retail_data
GROUP BY Category
ORDER BY Total_Profit
LIMIT 1;


-- Query 17: Average Sales
SELECT ROUND(AVG(Sales),2) AS Average_Sales
FROM cleaned_retail_data;


-- Query 18: Average Profit
SELECT ROUND(AVG(Profit),2) AS Average_Profit
FROM cleaned_retail_data;


-- Query 19: Sales by Segment
SELECT Segment,
       ROUND(SUM(Sales),2) AS Total_Sales
FROM cleaned_retail_data
GROUP BY Segment
ORDER BY Total_Sales DESC;


-- Query 20: Quantity Sold by Category
SELECT Category,
       SUM(Quantity) AS Total_Quantity
FROM cleaned_retail_data
GROUP BY Category
ORDER BY Total_Quantity DESC;


-- Query 21: Quantity Sold by Region
SELECT Region,
       SUM(Quantity) AS Total_Quantity
FROM cleaned_retail_data
GROUP BY Region
ORDER BY Total_Quantity DESC;