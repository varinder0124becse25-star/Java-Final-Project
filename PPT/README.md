# StyleHub — Clothing Store Management System (Java + MySQL JDBC)

### Continuous Evaluation 3 (CA3) — Project Milestone
**Course:** Programming in Java (`25CSE0202`)  
**Department:** Computer Science & Engineering, Chitkara University  
**Batch:** BE CSE 3rd Semester (Batch 2025)  

---

## 1. Problem Statement (Rubric 1 — 3 Marks)

### Context & Identified Need:
Modern retail stores like **StyleHub** require a streamlined, secure desktop console management application to bridge the gap between administrators managing catalog stocks and customers purchasing apparel. Traditional manual tracking causes inventory count mismatches, lack of size variation tracking, and slow billing.

### Solution:
**StyleHub** is a menu-driven Java console application directly connected to a relational MySQL database (`clothing`) via JDBC. It enforces role-based separation:
* **Customers**: Register with an initial wallet of Rs. 0.0, browse clothes, select specific sizes, manage a cart, add funds to their wallet, and place orders.
* **Administrators**: Full authority to insert new apparel, adjust prices, edit size variations, restock, and delete items.

---

## 2. Project Objectives & Scope (Rubric 2 — 2 Marks)

### Project Objectives:
1. **Role-Based Authentication**: Distinct login workflows for **Customer** and **Administrator**, with a pre-configured default Admin account (`admin` / `admin123`) saved directly in MySQL.
2. **Catalog Browsing**: Clean terminal-based catalog viewing displaying product details, prices, and multiple size variations.
3. **Cart & Size Selection Pipeline**: Dedicated shopping cart (`CartItem`) with custom size selection (e.g., `S`, `M`, `L`, `XL` or `30`, `32`, `34`), stock verification, and automatic stock deduction in MySQL upon order confirmation.
4. **Digital Wallet System**: Customer wallet balance starts at **Rs. 0.0** on account creation, supports on-demand wallet recharges, and deducts checkout totals seamlessly.
5. **Administrative Controls**: Exclusive privileges for administrators to Add, Update, and Delete inventory items.
6. **Exception-Safe Operations**: Custom user-defined checked exceptions (`ClothNotFoundException`) and numeric validation for robust error recovery.

### Scope & Boundaries:
* **In-Scope**: Persistent MySQL storage, role-specific menus, shopping cart with size selection, digital wallet checkout, custom checked exceptions, and Collections Framework integration (`ArrayList`).
* **Realistic Boundaries**: Console/CLI interface connecting to a local MySQL instance (`localhost:3306`).

---

## 3. Project Architecture & Design (Rubric 3 — 9 Marks)

### Class and Package Structure:
```
src/
├── exception/
│   └── ClothNotFoundException.java   # User-defined checked exception
├── model/
│   ├── User.java                     # Base model class (Encapsulation, Constructor Overloading)
│   ├── Admin.java                    # Subclass (Inheritance & Method Overriding)
│   ├── Customer.java                 # Subclass (Inheritance, Wallet starting at 0.0, Cart)
│   ├── CartItem.java                 # Shopping cart line item with size selection
│   └── Clothes.java                  # Apparel entity model
├── dao/
│   ├── DBConnection.java             # Database connection manager (DriverManager)
│   ├── ClothOperations.java          # Interface defining operations contract (Abstraction)
│   ├── UserDao.java                  # User authentication DAO (Admin auto-seed, Role separation)
│   └── ClothesDao.java               # Inventory DAO (implements ClothOperations, Stock reduction)
└── Main.java                         # Application entry point, StyleHub menus & dashboards
```

### Application Menu & User Flow:

#### Main Menu:
```
========================================
                STYLEHUB                
    Clothing Store Management System    
========================================
1. Customer Login
2. Admin Login
3. Register New Customer
4. Exit
```

#### Customer Dashboard:
```
----------------------------------------
          STYLEHUB - CUSTOMER           
Welcome, [Username] | Wallet: Rs. 0.0
----------------------------------------
1. View All Clothes (Catalog)
2. Add Cloth to Cart (select ID, size, & qty)
3. View Cart & Checkout (Order)
4. Add Money to Wallet
5. Logout
```

#### Admin Dashboard:
```
----------------------------------------
            STYLEHUB - ADMIN            
Logged in as: Administrator (Full Control)
----------------------------------------
1. View All Clothes (Catalog)
2. Add New Clothes
3. Update Clothes
4. Delete Clothes
5. Logout
```

---

## 4. Integration of Java Course Concepts (Rubric 4 — 6 Marks)

| Course Concept | File & Code Implementation | Explanation |
| :--- | :--- | :--- |
| **Encapsulation** | `User.java`, `Clothes.java`, `CartItem.java` | Private variables with getters/setters ensuring controlled access. |
| **Constructor Overloading** | `User.java` | Two overloaded constructors: `User(id, username, password)` and `User(id, username, password, role)`. |
| **Single Inheritance** | `Admin.java`, `Customer.java` | Subclasses extend `User` and invoke parent constructor via `super(...)`. |
| **Method Overriding (Runtime Poly)** | `Admin.java`, `Customer.java` | Subclasses override `displayRole()` method to display role-specific privileges. |
| **Abstraction & Interfaces** | `ClothOperations.java` | Interface defining pure business contracts implemented by `ClothesDao`. |
| **Custom User-Defined Exception** | `ClothNotFoundException.java` | Inherits from `java.lang.Exception`. Thrown when an item is not found during update or deletion. |
| **Java Collections Framework** | `ClothesDao.java`, `Customer.java`, `Main.java` | Uses `ArrayList<Clothes>` for catalog results and `ArrayList<CartItem>` for customer shopping cart. |
| **JDBC Persistence** | `DBConnection.java`, `UserDao.java`, `ClothesDao.java` | Connects via `DriverManager`, executes parameterized queries via `PreparedStatement`, and updates stock persistently. |

---

## 5. Setup & Execution Instructions (Rubric 5 — 5 Marks)

### Default Administrator Credentials:
* **Username**: `admin`
* **Password**: `admin123`  
*(Automatically created and stored in the database if not present)*

### Compilation:
Run from project root directory:
```bash
javac -cp "lib/mysql-connector-j-26.10.0.jar;bin" -d bin src/exception/*.java src/model/*.java src/dao/*.java src/Main.java
```

### Execution:
```bash
java -cp "bin;lib/mysql-connector-j-26.10.0.jar" Main
```
