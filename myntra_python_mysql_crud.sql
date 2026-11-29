CREATE DATABASE myntra_db;

USE myntra_db;

CREATE TABLE categories (
    category_id INT PRIMARY KEY AUTO_INCREMENT,
    category_name VARCHAR(100),
    description VARCHAR(255)
);

INSERT INTO categories (category_name, description)
VALUES
('Men Fashion', 'Mens clothing and accessories'),
('Women Fashion', 'Womens clothing and accessories'),
('Footwear', 'Shoes and sandals'),
('Accessories', 'Fashion accessories'),
('Beauty', 'Beauty and personal care');

SELECT * FROM categories;


CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(150),
    brand VARCHAR(100),
    category_id INT,
    price DECIMAL(10,2),
    discount DECIMAL(5,2),
    stock INT,
    size VARCHAR(20),
    color VARCHAR(50)
);

INSERT INTO products
(product_name, brand, category_id, price, discount, stock, size, color)
VALUES
('Slim Fit Jeans', 'Roadster', 1, 1999, 20, 50, '32', 'Blue'),
('Cotton T-Shirt', 'HRX', 1, 999, 10, 100, 'M', 'Black'),
('Floral Dress', 'DressBerry', 2, 2499, 25, 40, 'L', 'Pink'),
('Running Shoes', 'Puma', 3, 3999, 15, 30, '9', 'White'),
('Leather Handbag', 'Lavie', 4, 2999, 20, 25, 'Free', 'Brown'),
('Face Serum', 'Mamaearth', 5, 599, 5, 80, '30ml', 'Transparent');

SELECT * FROM products;


CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(15),
    city VARCHAR(50)
);

INSERT INTO customers
(customer_name, email, phone, city)
VALUES
('Rahul Sharma', 'rahul@gmail.com', '9876543210', 'Pune'),
('Priya Patil', 'priya@gmail.com', '9876543211', 'Mumbai'),
('Amit Desai', 'amit@gmail.com', '9876543212', 'Kolhapur'),
('Sneha Joshi', 'sneha@gmail.com', '9876543213', 'Bangalore'),
('Rohan Kulkarni', 'rohan@gmail.com', '9876543214', 'Nashik');

SELECT * FROM customers;


CREATE TABLE orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    order_date DATE,
    total_amount DECIMAL(10,2),
    order_status VARCHAR(30)
);

INSERT INTO orders
(customer_id, order_date, total_amount, order_status)
VALUES
(1, '2026-11-01', 1599, 'Delivered'),
(2, '2026-11-02', 2499, 'Shipped'),
(3, '2026-11-03', 3999, 'Processing'),
(4, '2026-11-04', 999, 'Cancelled'),
(5, '2026-11-05', 2999, 'Delivered');

SELECT * FROM orders;


CREATE TABLE order_items (
    item_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT,
    product_id INT,
    quantity INT,
    item_price DECIMAL(10,2)
);

INSERT INTO order_items
(order_id, product_id, quantity, item_price)
VALUES
(1, 1, 1, 1599),
(2, 3, 1, 2499),
(3, 4, 1, 3999),
(4, 2, 1, 999),
(5, 5, 1, 2999);

SELECT * FROM order_items;

SHOW TABLES;


-- Python + MySQL CRUD Questions
-- Create a Python project named:

-- Myntra_Python_MySQL_CRUD

-- Use mysql.connector for all operations.


-- Level 1 – CREATE (INSERT)
-- Easy
-- 1. Write a Python program to add a new product to the Myntra products table. Accept product name, brand, category ID, price, discount, stock, size and color from the user.

-- 2. Create a Python program to register a new Myntra customer. Accept customer name, email, phone and city.

-- 3. Write a program to insert five new products using executemany().

-- 4. Create a Python program to add a new customer order. Accept customer ID, order date, total amount and order status.

-- 5. Create a Python program to add multiple products to an existing order using the order_items table.