-- Active: 1798614551261@@127.0.0.1@3306@india_eatz
USE india_eatz;

-- 1. USERS
INSERT INTO users
(name, email, phone, password_hash, role, pincode)
VALUES
('Balaji', 'balaji@gmail.com', '9000000001',
 'DEMO_HASH_1', 'admin', '431717'),

('Satyam', 'satyam@gmail.com', '9000000002',
 'DEMO_HASH_2', 'seller', '431717'),

('Sudesh', 'sudesh@gmail.com', '9000000003',
 'DEMO_HASH_3', 'customer', '431717');

SET @seller_id = (
    SELECT id FROM users WHERE email = 'satyam@gmail.com'
);

SET @customer_id = (
    SELECT id FROM users WHERE email = 'sudesh@gmail.com'
);

-- 2. CATEGORIES
INSERT INTO categories (name, description, image)
VALUES
('South Indian', 'South Indian food', NULL),
('North Indian', 'North Indian food', NULL),
('Chinese', 'Chinese food', NULL),
('Fast Food', 'Fast food items', NULL),
('Desserts', 'Sweet dishes', NULL);

-- 3. PRODUCTS
INSERT INTO products
(name, description, price, category, image_url, stock, status, seller_id)
VALUES
('Idli', 'Soft South Indian Idli', 40, 'South Indian', NULL, 50, 'pending', @seller_id),
('Masala Dosa', 'Crispy Masala Dosa', 80, 'South Indian', NULL, 40, 'pending', @seller_id),
('Paneer Butter Masala', 'Paneer curry', 180, 'North Indian', NULL, 25, 'pending', @seller_id),
('Veg Burger', 'Fresh Veg Burger', 80, 'Fast Food', NULL, 30, 'pending', @seller_id),
('Veg Pizza', 'Fresh Veg Pizza', 150, 'Fast Food', NULL, 20, 'pending', @seller_id);

SET @product1 = (
    SELECT id FROM products
    WHERE name = 'Idli' AND seller_id = @seller_id
    ORDER BY id DESC LIMIT 1
);

SET @product2 = (
    SELECT id FROM products
    WHERE name = 'Masala Dosa' AND seller_id = @seller_id
    ORDER BY id DESC LIMIT 1
);

-- 4. SELLER REQUESTS
INSERT INTO seller_requests
(user_id, business_name, business_address, description, status)
VALUES
(@seller_id, 'Satyam Food Restaurant',
 'Degloor, Maharashtra',
 'Sample seller registration request', 'Pending');

-- 5. CARTS
INSERT INTO carts (user_id)
VALUES (@customer_id);

SET @cart_id = LAST_INSERT_ID();

-- 6. CART ITEMS
INSERT INTO cart_items
(cart_id, product_id, quantity)
VALUES
(@cart_id, @product1, 2),
(@cart_id, @product2, 1);

-- 7. ORDERS
INSERT INTO orders
(user_id, total_amount, delivery_address,
 payment_method, payment_status, order_status)
VALUES
(@customer_id, 160, 'Degloor, Maharashtra',
 'COD', 'Pending', 'Pending');

SET @order_id = LAST_INSERT_ID();

-- 8. ORDER ITEMS
INSERT INTO order_items
(order_id, product_id, quantity, price, subtotal)
VALUES
(@order_id, @product1, 2, 40, 80),
(@order_id, @product2, 1, 80, 80);

-- 9. VERIFY ALL TABLES
SELECT * FROM users;
SELECT * FROM categories;
SELECT * FROM products;
SELECT * FROM seller_requests;
SELECT * FROM carts;
SELECT * FROM cart_items;
SELECT * FROM orders;
SELECT * FROM order_items;