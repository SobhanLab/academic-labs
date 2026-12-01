-- Medicine Shop Billing System
-- IMPORTANT: This script recreates the database and removes its existing data.
-- Back up any data before importing this file again.

DROP DATABASE IF EXISTS medicine_shop;
CREATE DATABASE medicine_shop
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
USE medicine_shop;

-- 1. Admin users
CREATE TABLE admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL
) ENGINE=InnoDB;

-- 2. Medicine categories
CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
) ENGINE=InnoDB;

-- 3. Medicines
CREATE TABLE medicines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    generic_name VARCHAR(150) NOT NULL,
    category_id INT NOT NULL,
    unit VARCHAR(30) NOT NULL DEFAULT 'pcs',
    cost_price DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    selling_price DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    mrp DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    stock INT NOT NULL DEFAULT 0,
    reorder_level INT NOT NULL DEFAULT 10,
    expiry_date DATE NOT NULL,
    CONSTRAINT fk_medicines_category
      FOREIGN KEY (category_id) REFERENCES categories(id)
      ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 4. Sales invoices
CREATE TABLE sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    invoice_no VARCHAR(40) NOT NULL UNIQUE,
    admin_id INT NOT NULL,
    sale_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    subtotal DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    discount DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    total DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    total_cost DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    payment_method VARCHAR(30) NOT NULL DEFAULT 'Cash',
    CONSTRAINT fk_sales_admin
      FOREIGN KEY (admin_id) REFERENCES admins(id)
      ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 5. Items belonging to each invoice
CREATE TABLE sale_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sale_id INT NOT NULL,
    medicine_id INT NOT NULL,
    medicine_name VARCHAR(150) NOT NULL,
    quantity INT NOT NULL,
    selling_price DECIMAL(10,2) NOT NULL,
    cost_price DECIMAL(10,2) NOT NULL,
    line_total DECIMAL(12,2) NOT NULL,
    CONSTRAINT fk_sale_items_sale
      FOREIGN KEY (sale_id) REFERENCES sales(id)
      ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_sale_items_medicine
      FOREIGN KEY (medicine_id) REFERENCES medicines(id)
      ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- Default administrator:
-- Username: admin
-- Password: Admin@123
-- Password is stored as a PHP password_hash() value.
INSERT INTO admins (username, full_name, password)
VALUES ('admin', 'Administrator', '$2y$12$.LQspXLSsQnUUQXUZG0jWeaCd7aWwDcdueCElaUABVfBWYX.N/OPq');

-- Starter categories required by the Medicine Shop project instructions.
-- Additional medicine-specific categories are included for practical inventory use.
INSERT INTO categories (name) VALUES
('Tablet'),
('Capsule'),
('Syrup'),
('Injection'),
('Ointment/Cream'),
('Drops'),
('Nasal Drop'),
('Suspension'),
('Solution'),
('Powder');

-- Starter inventory: sample Bangladesh-market medicine brand examples.
-- Prices are illustrative demo values in BDT, not verified current market prices.
-- Confirm generic, strength, pack size, expiry and printed MRP before actual use.
INSERT INTO medicines
(name, generic_name, category_id, unit, cost_price, selling_price, mrp, stock, reorder_level, expiry_date)
VALUES
('Napa 500 mg Tablet', 'Paracetamol 500 mg', 1, 'tablet', 0.95, 1.10, 1.20, 200, 20, '2028-06-30'),
('Napa Extra Tablet', 'Paracetamol 500 mg + Caffeine 65 mg', 1, 'tablet', 2.00, 2.30, 2.50, 120, 20, '2028-05-31'),
('Ace 500 mg Tablet', 'Paracetamol 500 mg', 1, 'tablet', 0.95, 1.10, 1.20, 150, 20, '2028-07-31'),
('Seclo 20 mg Capsule', 'Omeprazole 20 mg', 2, 'capsule', 4.50, 5.10, 5.40, 100, 15, '2028-04-30'),
('Maxpro 20 mg Capsule', 'Esomeprazole 20 mg', 2, 'capsule', 5.30, 6.00, 6.30, 100, 15, '2028-08-31'),
('Fexo 120 mg Tablet', 'Fexofenadine Hydrochloride 120 mg', 1, 'tablet', 6.50, 7.50, 8.00, 80, 15, '2028-03-31'),
('Alatrol 10 mg Tablet', 'Cetirizine Hydrochloride 10 mg', 1, 'tablet', 2.20, 2.70, 3.00, 100, 15, '2028-02-29'),
('Monas 10 mg Tablet', 'Montelukast 10 mg', 1, 'tablet', 8.50, 9.50, 10.00, 60, 10, '2028-01-31'),
('Afrin 0.05% Nasal Drop', 'Oxymetazoline Hydrochloride 0.05%', 7, 'bottle', 65.00, 75.00, 80.00, 25, 5, '2027-12-31'),
('Orsaline-N Sachet', 'Oral Rehydration Salts', 10, 'sachet', 4.50, 5.00, 5.50, 100, 20, '2028-09-30'),
('Emistat 8 mg/4 ml Injection', 'Ondansetron 8 mg/4 ml', 4, 'ampoule', 25.00, 29.00, 32.00, 20, 5, '2027-11-30'),
('Napa Syrup 120 mg/5 ml', 'Paracetamol 120 mg/5 ml', 3, 'bottle', 28.00, 32.00, 35.00, 30, 5, '2028-06-30'),
('Entacyd Plus Suspension', 'Antacid combination', 8, 'bottle', 42.00, 48.00, 52.00, 25, 5, '2028-05-31'),
('Ceevit 250 mg Tablet', 'Ascorbic Acid 250 mg', 1, 'tablet', 1.50, 1.80, 2.00, 100, 15, '2028-07-31'),
('Antazol 0.1% Nasal Drop', 'Xylometazoline Hydrochloride 0.1%', 7, 'bottle', 38.00, 44.00, 48.00, 20, 5, '2027-12-31'),
('Dolo 650 mg Tablet', 'Paracetamol 650 mg', 1, 'tablet', 1.50, 1.80, 2.00, 100, 15, '2028-10-31'),
('Ceevit 500 mg Tablet', 'Ascorbic Acid 500 mg', 1, 'tablet', 2.50, 3.00, 3.20, 80, 10, '2028-11-30'),
('Losectil 20 mg Capsule', 'Omeprazole 20 mg', 2, 'capsule', 4.20, 4.80, 5.00, 90, 15, '2028-06-30'),
('Rupa 10 mg Tablet', 'Rupatadine 10 mg', 1, 'tablet', 7.00, 8.00, 8.50, 50, 10, '2028-09-30'),
('Napa 120 mg/5 ml Suspension', 'Paracetamol 120 mg/5 ml', 8, 'bottle', 30.00, 34.00, 36.00, 25, 5, '2028-08-31'),
('Savlon Antiseptic Cream', 'Cetrimide + Chlorhexidine', 5, 'tube', 55.00, 62.00, 65.00, 20, 5, '2028-07-31'),
('Histacine 4 mg Tablet', 'Chlorpheniramine Maleate 4 mg', 1, 'tablet', 0.40, 0.50, 0.60, 10, 2, '2025-12-31');


-- Additional common sample inventory for POS demonstration.
INSERT INTO medicines
(name, generic_name, category_id, unit, cost_price, selling_price, mrp, stock, reorder_level, expiry_date)
VALUES
('Ace Plus 500 mg+65 mg Tablet', 'Paracetamol 500 mg + Caffeine 65 mg', 1, 'tablet', 2.00, 2.30, 2.50, 100, 15, '2028-06-30'),
('Napa Extend 665 mg XR Tablet', 'Paracetamol 665 mg extended release', 1, 'tablet', 1.60, 1.90, 2.00, 100, 15, '2028-07-31'),
('Napa Rapid 500 mg Tablet', 'Paracetamol 500 mg', 1, 'tablet', 1.00, 1.15, 1.20, 100, 15, '2028-08-31'),
('Omidon 10 mg Tablet', 'Domperidone Maleate 10 mg', 1, 'tablet', 3.00, 3.50, 4.00, 80, 12, '2028-05-31'),
('Sergel 20 mg Capsule', 'Esomeprazole 20 mg', 2, 'capsule', 5.50, 6.50, 7.00, 80, 12, '2028-09-30'),
('Sergel 40 mg Capsule', 'Esomeprazole 40 mg', 2, 'capsule', 8.00, 9.00, 10.00, 60, 10, '2028-10-31'),
('Maxpro 40 mg Capsule', 'Esomeprazole 40 mg', 2, 'capsule', 8.00, 9.00, 10.00, 60, 10, '2028-10-31'),
('Viodine 10% Solution', 'Povidone Iodine 10%', 9, 'bottle', 90.00, 105.00, 110.00, 20, 5, '2028-04-30'),
('Viodin 5% Ointment', 'Povidone Iodine 5%', 5, 'tube', 45.00, 52.00, 55.00, 20, 5, '2028-04-30'),
('Savlon Antiseptic Liquid', 'Cetrimide + Chlorhexidine', 9, 'bottle', 75.00, 88.00, 95.00, 20, 5, '2028-06-30'),
('Cavic-C Plus Tablet', 'Calcium + Vitamin C (verify exact formulation)', 1, 'tablet', 8.00, 9.50, 10.00, 60, 10, '2028-11-30'),
('Zing 20 mg Tablet', 'Zinc Sulfate 20 mg (verify brand formulation)', 1, 'tablet', 1.50, 1.80, 2.00, 80, 12, '2028-06-30'),
('Imotil 2 mg Tablet', 'Loperamide 2 mg', 1, 'tablet', 1.00, 1.20, 1.50, 60, 10, '2028-07-31'),
('Emistate 8 mg Tablet', 'Ondansetron 8 mg', 1, 'tablet', 10.00, 12.00, 13.00, 50, 10, '2028-08-31'),
('Solas 100 mg Tablet', 'Composition to verify from product pack', 1, 'tablet', 4.00, 5.00, 5.50, 30, 5, '2028-05-31'),
('Kilbac 500 mg Tablet', 'Composition to verify from product pack', 1, 'tablet', 8.00, 10.00, 11.00, 30, 5, '2028-05-31'),
('Esobac 20 mg Capsule', 'Composition to verify from product pack', 2, 'capsule', 5.00, 6.00, 6.50, 40, 8, '2028-07-31'),
('Resolax Oral Solution', 'Composition to verify from product pack', 9, 'bottle', 45.00, 52.00, 55.00, 20, 5, '2028-09-30'),
('Gastisol Suspension', 'Antacid formulation (verify exact composition)', 8, 'bottle', 40.00, 47.00, 50.00, 20, 5, '2028-08-31'),
('Amodis 400 mg Tablet', 'Metronidazole 400 mg', 1, 'tablet', 1.50, 1.80, 2.00, 50, 10, '2028-10-31'),
('Acteria Capsule', 'Composition to verify from product pack', 2, 'capsule', 6.00, 7.00, 8.00, 30, 5, '2028-08-31'),
('Lebanon Cream', 'Composition to verify from product pack', 5, 'tube', 45.00, 52.00, 55.00, 15, 5, '2028-06-30'),
('Histacin 4 mg Tablet', 'Chlorpheniramine Maleate 4 mg', 1, 'tablet', 0.40, 0.50, 0.60, 100, 15, '2028-12-31'),
('Histacin Syrup 2 mg/5 ml', 'Chlorpheniramine Maleate 2 mg/5 ml', 3, 'bottle', 25.00, 30.00, 32.00, 20, 5, '2028-11-30'),
('Ace Syrup 120 mg/5 ml', 'Paracetamol 120 mg/5 ml', 3, 'bottle', 27.00, 31.00, 34.00, 20, 5, '2028-10-31'),
('Ace 60 ml Suspension', 'Paracetamol 120 mg/5 ml', 8, 'bottle', 29.00, 33.00, 36.00, 20, 5, '2028-10-31'),
('Orsaline-N Sachet', 'Oral Rehydration Salts', 10, 'sachet', 4.50, 5.00, 5.50, 100, 20, '2028-09-30'),
('Gasnil Pediatric Drops', 'Simethicone 67 mg/ml', 6, 'bottle', 32.00, 38.00, 40.00, 15, 4, '2028-07-31'),
('Fexo 180 mg Tablet', 'Fexofenadine Hydrochloride 180 mg', 1, 'tablet', 8.50, 9.50, 10.00, 50, 10, '2028-06-30'),
('Monas 4 mg Chewable Tablet', 'Montelukast 4 mg', 1, 'tablet', 5.50, 6.50, 7.00, 40, 8, '2028-07-31'),
('Ceevit C Plus Tablet', 'Vitamin C combination (verify exact formulation)', 1, 'tablet', 3.00, 3.50, 4.00, 50, 10, '2028-10-31');
