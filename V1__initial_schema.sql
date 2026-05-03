create database sales;

show databases;
use sales;

create table branches (
branch_id INT PRIMARY KEY AUTO_INCREMENT,
branch_name VARCHAR(100),
branch_admin_name VARCHAR(100) 
);

INSERT INTO branches (branch_name, branch_admin_name)
VALUES ('B2C', 'alexa'), ('B2B','ben'),('inside sales','charlie');



select * from branches;

INSERT INTO branches (branch_name, branch_admin_name)
VALUES
('Chennai Central', 'Ramesh Kumar'),
('Bangalore North', 'Suresh Reddy'),
('Hyderabad West', 'Anil Sharma'),
('Mumbai South', 'Priya Mehta'),
('Delhi NCR', 'Rahul Verma'),
('Pune East', 'Neha Joshi'),
('Kolkata Central', 'Amit Das'),
('Coimbatore', 'Lakshmi Narayanan'),
('Madurai', 'Karthik Raj'),
('Trichy', 'Divya Subramanian');


SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE branches;
SET FOREIGN_KEY_CHECKS = 1;

select * from branches;
CREATE TABLE customer_sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    branch_id INT,
    date DATE,
    name VARCHAR(100) NOT NULL,
    mobile_number VARCHAR(15),
	product_name VARCHAR(30) ,
    gross_sales DECIMAL(12,2) NOT NULL CHECK (gross_sales >= 0),
    received_amount DECIMAL(12,2) DEFAULT 0,
    pending_amount DECIMAL(12,2) GENERATED ALWAYS AS (gross_sales - received_amount) STORED,
    status ENUM('Open','Close') DEFAULT 'Open', 
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    -- Foreign Key
    FOREIGN KEY (branch_id) REFERENCES branches(branch_id)
);

select * from customer_sales;
INSERT INTO customer_sales 
(branch_id, date, name, mobile_number, product_name, gross_sales)
VALUES 
(1, '2026-05-02', 'Rahul', '9876543210', 'DS', 10000);

INSERT INTO customer_sales 
(branch_id, date, name, mobile_number, product_name, gross_sales, received_amount, status)
VALUES
(1, '2026-05-01', 'Rahul', '9876543210', 'DS', 10000.00, 4000.00, 'Open'),
(2, '2026-05-01', 'Priya', '9123456780', 'DA', 15000.00, 15000.00, 'Close'),
(1, '2026-05-02', 'Arun', '9988776655', 'BA', 8000.00, 2000.00, 'Open'),
(3, '2026-05-02', 'Sneha', '9090909090', 'FSD', 20000.00, 20000.00, 'Close'),
(2, '2026-05-03', 'Kiran', '9345678123', 'DS', 12000.00, 5000.00, 'Open'),
(1, '2026-05-03', 'Meena', '9786453120', 'DA', 9000.00, 9000.00, 'Close'),
(3, '2026-05-04', 'Vikram', '9871234567', 'BA', 11000.00, 3000.00, 'Open'),
(2, '2026-05-04', 'Anjali', '9012345678', 'FSD', 7000.00, 7000.00, 'Close'),
(1, '2026-05-05', 'Suresh', '9654321780', 'DS', 13000.00, 6000.00, 'Open'),
(3, '2026-05-05', 'Divya', '8899776655', 'DA', 14000.00, 14000.00, 'Close');

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL,
	branch_id INT,
	role ENUM('Super Admin', 'Admin') NOT NULL,
	email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	-- Foreign Key
    FOREIGN KEY (branch_id) REFERENCES branches(branch_id)
);
INSERT INTO users (username, password, branch_id, role, email)
VALUES
('superadmin1', 'hashed_pass_1', NULL, 'Super Admin', 'superadmin1@example.com'),
('admin_chennai', 'hashed_pass_2', 1, 'Admin', 'admin_chennai@example.com'),
('admin_bangalore', 'hashed_pass_3', 2, 'Admin', 'admin_bangalore@example.com'),
('admin_hyderabad', 'hashed_pass_4', 3, 'Admin', 'admin_hyderabad@example.com'),
('admin_mumbai', 'hashed_pass_5', 4, 'Admin', 'admin_mumbai@example.com'),
('admin_delhi', 'hashed_pass_6', 5, 'Admin', 'admin_delhi@example.com'),
('admin_pune', 'hashed_pass_7', 6, 'Admin', 'admin_pune@example.com'),
('admin_kolkata', 'hashed_pass_8', 7, 'Admin', 'admin_kolkata@example.com'),
('admin_coimbatore', 'hashed_pass_9', 8, 'Admin', 'admin_coimbatore@example.com'),
('superadmin2', 'hashed_pass_10', NULL, 'Super Admin', 'superadmin2@example.com');
SHOW TABLES;
select * from users;

CREATE TABLE payment_splits (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    sale_id INT NOT NULL,
	payment_date DATE NOT NULL DEFAULT (CURRENT_DATE),
	amount_paid DECIMAL(12,2) NOT NULL CHECK (amount_paid > 0),
	payment_method ENUM('Cash','UPI','Card') NOT NULL,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	FOREIGN KEY (sale_id) REFERENCES customer_sales(sale_id)
);

INSERT INTO payment_splits (sale_id, payment_date, amount_paid, payment_method)
VALUES
(1, '2026-05-01', 4000.00, 'UPI'),
(1, '2026-05-02', 2000.00, 'Cash'),
(2, '2026-05-01', 15000.00, 'Card'),
(3, '2026-05-02', 3000.00, 'UPI'),
(3, '2026-05-03', 2000.00, 'Cash'),
(4, '2026-05-02', 20000.00, 'Card'),
(5, '2026-05-03', 5000.00, 'UPI'),
(6, '2026-05-03', 9000.00, 'Cash'),
(7, '2026-05-04', 3000.00, 'Card'),
(8, '2026-05-04', 7000.00, 'UPI');

select * from payment_splits;
select * from customer_sales;

