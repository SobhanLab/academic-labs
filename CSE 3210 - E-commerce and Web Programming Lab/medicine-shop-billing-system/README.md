# Medicine Shop Billing System

A PHP and MySQL-based web application for managing medicine inventory, point-of-sale billing, invoices, sales records, and financial reports.

Developed as **Project A (Group 8)** for the E-commerce and Web Programming & Lab course at the **Department of Computer Science and Engineering, Varendra University**.

---

## Overview

The Medicine Shop Billing System provides an administrative interface for handling the day-to-day operations of a medicine shop. It brings medicine and category management, stock monitoring, billing, invoice generation, and sales reporting into one application.

The system is designed to help maintain organized inventory and transaction records, reduce manual billing calculations, and support sales and profit/loss analysis.

## Features

### Administration and Access
- Administrator login and logout.
- Change-password functionality.
- Session-based access control for protected pages.

### Category and Medicine Management
- Create, view, edit, and delete medicine categories.
- Add, update, search, filter, and manage medicine records.
- Maintain generic name, unit, cost price, selling price, printed MRP, stock, reorder level, and expiry date.
- Display a warning when the selling price exceeds the printed MRP.
- Prevent deletion of categories linked to medicines.

### Billing and Point of Sale
- Search for medicines and add them to the billing cart.
- Update item quantities and apply bill discounts.
- Select Cash, Card, or Mobile Banking as the payment method.
- Validate stock availability, whole-number quantities, expiry dates, and discount limits.
- Update stock when a sale is completed.

### Invoices and Sales Records
- Generate a unique invoice number for each completed sale.
- View and print invoices.
- Browse sales history and filter transactions by date range.
- Open individual invoices from the sales history.

### Reports and Dashboard
- Generate Profit/Loss reports for a selected date range.
- Review gross sales, discounts, net revenue, cost of goods sold, and profit/loss.
- Monitor today's sales and profit.
- View low-stock and expired-medicine counts.
- Review category-wise medicine quantities.
- Receive alerts for medicines approaching expiry within the next 60 days.

## Technology Stack

| Technology | Role |
|---|---|
| PHP | Server-side application logic |
| MySQL | Relational database |
| MySQLi | PHP–MySQL database connectivity |
| HTML and CSS | Page structure and styling |
| Bootstrap | Responsive user interface |
| JavaScript and jQuery | Client-side interactions and billing-cart calculations |
| XAMPP | Local Apache and MySQL development environment |

## Database Design

The application uses a MySQL database named `medicine_shop` with five related tables:

| Table | Purpose |
|---|---|
| `admins` | Administrator accounts and login information |
| `categories` | Medicine categories |
| `medicines` | Medicine details, prices, stock, and expiry dates |
| `sales` | Invoice, payment, discount, and sales information |
| `sale_items` | Individual medicine items recorded in each sale |

The database uses primary-key and foreign-key relationships to maintain data consistency. The `sale_items` records preserve the medicine cost price at the time of sale, supporting historical cost and profit calculations even if a medicine's current cost price changes later.

## Installation and Setup

### Requirements
- [XAMPP](https://www.apachefriends.org/) or another compatible local PHP/MySQL environment.
- A web browser.

### Steps
1. Clone or download this repository.
2. Copy the application directory `source-code/medicine_shop/` into the XAMPP `htdocs` directory. You can also copy the complete repository and use its nested application path.
3. Start **Apache** and **MySQL** from the XAMPP Control Panel.
4. Open `http://localhost/phpmyadmin/` in your browser.
5. Create or select the database named `medicine_shop`, then import the SQL file from the `database/` directory.
6. Open `connect.php` inside the `medicine_shop/` application directory and configure the database connection settings for your local environment, if required.
7. If you copied the application directory directly into `htdocs`, open `http://localhost/medicine_shop/` in your browser.
8. Sign in with the default administrator account.

### Default Administrator Account

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `Admin@123` |

**Security note:** These are the default demonstration credentials supplied with the project. Change the password after the first login. Do not use these credentials for a publicly deployed application.

## Screenshots

Application screenshots are available in the [`screenshots/`](screenshots/) directory.

The screenshots cover the main application areas:
- Login page
- Dashboard
- Category management
- Medicine management
- Billing / POS
- Invoice
- Profit/Loss report
- Sales history

## Project Report

The complete academic project report is available in the [`docs/`](docs/) directory.

## Project Team

This project was developed collaboratively by **Group 8**.

| Team Member | GitHub |
|---|---|
| Prottoy Sarker | GitHub profile to be added |
| Abdus Sobhan | [@SobhanLab](https://github.com/SobhanLab) |
| Nafisa Sama Jamy | [@Nafisa074](https://github.com/Nafisa074) |

## Academic Information

- **Institution:** Varendra University, Rajshahi, Bangladesh
- **Department:** Computer Science and Engineering
- **Course Code:** CSE 3209 & CSE 3210
- **Course Title:** E-commerce and Web Programming & E-commerce and Web Programming Lab
- **Project:** Medicine Shop Billing System (Project A)
- **Group:** 8
- **Submitted to:** Md. Toufikul Islam, Assistant Professor, Department of CSE, Varendra University

---

*An academic group project developed at Varendra University.*
