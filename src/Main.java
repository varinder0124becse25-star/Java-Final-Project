import dao.ClothesDao;
import dao.UserDao;
import exception.ClothNotFoundException;
import java.util.ArrayList;
import java.util.Scanner;
import model.Admin;
import model.CartItem;
import model.Clothes;
import model.Customer;

public class Main {

    private static Scanner sc = new Scanner(System.in);
    private static UserDao userDao = new UserDao();
    private static ClothesDao clothesDao = new ClothesDao();

    public static void main(String[] args) {

        int choice = 0;

        do {
            System.out.println("\n========================================");
            System.out.println("                STYLEHUB                ");
            System.out.println("    Clothing Store Management System    ");
            System.out.println("========================================");
            System.out.println("1. Customer Login");
            System.out.println("2. Admin Login");
            System.out.println("3. Register New Customer");
            System.out.println("4. Exit");
            System.out.print("Enter choice (1-4): ");

            try {
                choice = Integer.parseInt(sc.nextLine().trim());

                if (choice == 1) {
                    handleCustomerLogin();
                } else if (choice == 2) {
                    handleAdminLogin();
                } else if (choice == 3) {
                    handleCustomerRegistration();
                } else if (choice == 4) {
                    System.out.println("Thank you for using StyleHub. Goodbye!");
                } else {
                    System.out.println("Invalid choice! Please select 1, 2, 3, or 4.");
                }

            } catch (NumberFormatException e) {
                System.out.println("Invalid input! Please enter a valid number.");
            } catch (Exception e) {
                System.out.println("Unexpected Error: " + e.getMessage());
            }

        } while (choice != 4);

        sc.close();
    }

    private static void handleCustomerLogin() {
        System.out.println("\n--- StyleHub Customer Login ---");
        System.out.print("Enter Username: ");
        String username = sc.nextLine().trim();

        System.out.print("Enter Password: ");
        String password = sc.nextLine().trim();

        Customer customer = userDao.loginCustomer(username, password);

        if (customer != null) {
            System.out.println("\nLogin Successful! Welcome to StyleHub, " + customer.getUsername() + ".");
            customer.displayRole();
            customerDashboard(customer);
        } else {
            System.out.println("Invalid customer username or password! Please try again.");
        }
    }

    private static void handleAdminLogin() {
        System.out.println("\n--- StyleHub Admin Portal Login ---");
        System.out.print("Enter Admin Username: ");
        String username = sc.nextLine().trim();

        System.out.print("Enter Admin Password: ");
        String password = sc.nextLine().trim();

        Admin admin = userDao.loginAdmin(username, password);

        if (admin != null) {
            System.out.println("\nLogin Successful! Welcome to StyleHub Administrator Portal.");
            admin.displayRole();
            adminDashboard(admin);
        } else {
            System.out.println("Access Denied! Invalid admin credentials.");
        }
    }

    private static void handleCustomerRegistration() {
        System.out.println("\n--- StyleHub Customer Registration ---");
        System.out.print("Enter Desired Username: ");
        String username = sc.nextLine().trim();

        System.out.print("Enter Password: ");
        String password = sc.nextLine().trim();

        userDao.registerCustomer(username, password);
    }

    private static void customerDashboard(Customer customer) {
        int choice = 0;

        do {
            System.out.println("\n----------------------------------------");
            System.out.println("          STYLEHUB - CUSTOMER           ");
            System.out.println("Welcome, " + customer.getUsername() + " | Wallet: Rs. " + customer.getWallet());
            System.out.println("----------------------------------------");
            System.out.println("1. View All Clothes (Catalog)");
            System.out.println("2. Add Cloth to Cart");
            System.out.println("3. View Cart & Checkout (Order)");
            System.out.println("4. Add Money to Wallet");
            System.out.println("5. Logout");
            System.out.print("Enter choice (1-5): ");

            try {
                choice = Integer.parseInt(sc.nextLine().trim());

                switch (choice) {
                    case 1:
                        viewAllClothes();
                        break;

                    case 2:
                        addClothToCart(customer);
                        break;

                    case 3:
                        checkoutCart(customer);
                        break;

                    case 4:
                        addMoneyToWallet(customer);
                        break;

                    case 5:
                        System.out.println("Logging out... Returned to StyleHub main menu.");
                        break;

                    default:
                        System.out.println("Invalid choice! Please enter a number between 1 and 5.");
                }

            } catch (NumberFormatException e) {
                System.out.println("Invalid input! Please enter a valid number.");
            }

        } while (choice != 5);
    }

    private static void addClothToCart(Customer customer) {
        System.out.println("\n--- Add Cloth to Cart ---");
        try {
            System.out.print("Enter Clothes ID to add: ");
            int id = Integer.parseInt(sc.nextLine().trim());

            Clothes c = clothesDao.getClothesById(id);
            if (c == null) {
                System.out.println("Error: Clothes with ID " + id + " does not exist!");
                return;
            }

            if (c.getQuantity() <= 0) {
                System.out.println("Sorry, '" + c.getName() + "' is currently Out of Stock!");
                return;
            }

            System.out.println("Selected: " + c.getName() + " - Rs. " + c.getPrice() + " | In Stock: " + c.getQuantity());
            System.out.println("Available Sizes: " + c.getSize());

            System.out.print("Enter Desired Size (e.g. " + c.getSize() + "): ");
            String selectedSize = sc.nextLine().trim();

            if (selectedSize.isEmpty()) {
                System.out.println("Size cannot be empty! Please enter a valid size.");
                return;
            }

            System.out.print("Enter Quantity to Buy: ");
            int qty = Integer.parseInt(sc.nextLine().trim());

            if (qty <= 0) {
                System.out.println("Quantity must be at least 1.");
                return;
            }

            if (qty > c.getQuantity()) {
                System.out.println("Cannot add to cart! Only " + c.getQuantity() + " item(s) available in stock.");
                return;
            }

            CartItem item = new CartItem(c, selectedSize, qty);
            customer.addToCart(item);

            System.out.println("Success: Added " + qty + " x " + c.getName() + " (Size: " + selectedSize + ") to your cart!");

        } catch (NumberFormatException e) {
            System.out.println("Invalid input! Clothes ID and Quantity must be numbers.");
        }
    }

    private static void checkoutCart(Customer customer) {
        System.out.println("\n--- Your StyleHub Shopping Cart ---");
        ArrayList<CartItem> cart = customer.getCart();

        if (cart.isEmpty()) {
            System.out.println("Your cart is empty! Browse clothes and add items to your cart first.");
            return;
        }

        System.out.println("----------------------------------------------------------------------------------");
        System.out.printf("%-5s %-20s %-12s %-10s %-10s %-10s %-12s%n",
                "ID", "NAME", "CATEGORY", "SIZE", "PRICE", "QTY", "TOTAL");
        System.out.println("----------------------------------------------------------------------------------");

        int grandTotal = 0;
        for (CartItem item : cart) {
            item.displayItem();
            grandTotal += item.getTotalPrice();
        }

        System.out.println("----------------------------------------------------------------------------------");
        System.out.println("Grand Total Amount      : Rs. " + grandTotal);
        System.out.println("Current Wallet Balance  : Rs. " + customer.getWallet());
        System.out.println("----------------------------------------------------------------------------------");

        System.out.print("Confirm order and pay from wallet? (1 for Yes, 2 for No): ");
        String confirm = sc.nextLine().trim();

        if (!confirm.equals("1")) {
            System.out.println("Order not placed. Items remain in your cart.");
            return;
        }

        if (customer.getWallet() < grandTotal) {
            System.out.println("\nPayment Failed: Insufficient Wallet Balance!");
            System.out.println("Order Total : Rs. " + grandTotal);
            System.out.println("Your Wallet : Rs. " + customer.getWallet());
            System.out.println("Please add money to your wallet using Option 4 to complete this order.");
            return;
        }

        for (CartItem item : cart) {
            Clothes currentCloth = clothesDao.getClothesById(item.getCloth().getId());
            if (currentCloth == null || currentCloth.getQuantity() < item.getQuantity()) {
                System.out.println("Order Failed: Insufficient stock for '" + item.getCloth().getName() + "'.");
                return;
            }
        }

        for (CartItem item : cart) {
            clothesDao.reduceStock(item.getCloth().getId(), item.getQuantity());
        }

        customer.deductMoney(grandTotal);

        customer.clearCart();

        System.out.println("\n========================================");
        System.out.println("       STYLEHUB ORDER CONFIRMATION      ");
        System.out.println("========================================");
        System.out.println("Order Placed Successfully!");
        System.out.println("Amount Paid from Wallet : Rs. " + grandTotal);
        System.out.println("Remaining Wallet Balance: Rs. " + customer.getWallet());
        System.out.println("Thank you for shopping at StyleHub!");
        System.out.println("========================================");
    }

    private static void addMoneyToWallet(Customer customer) {
        System.out.println("\n--- Add Money to Wallet ---");
        System.out.println("Current Wallet Balance: Rs. " + customer.getWallet());
        System.out.print("Enter amount to add in Rs: ");
        try {
            double amt = Double.parseDouble(sc.nextLine().trim());
            customer.addMoney(amt);
        } catch (NumberFormatException e) {
            System.out.println("Invalid input! Please enter a valid number.");
        }
    }

    private static void adminDashboard(Admin admin) {
        int choice = 0;

        do {
            System.out.println("\n----------------------------------------");
            System.out.println("            STYLEHUB - ADMIN            ");
            System.out.println("Logged in as: Administrator (Full Control)");
            System.out.println("----------------------------------------");
            System.out.println("1. View All Clothes (Catalog)");
            System.out.println("2. Add New Clothes");
            System.out.println("3. Update Clothes");
            System.out.println("4. Delete Clothes");
            System.out.println("5. Logout");
            System.out.print("Enter choice (1-5): ");

            try {
                choice = Integer.parseInt(sc.nextLine().trim());

                switch (choice) {
                    case 1:
                        viewAllClothes();
                        break;

                    case 2:
                        addNewClothes();
                        break;

                    case 3:
                        updateClothes();
                        break;

                    case 4:
                        deleteClothes();
                        break;

                    case 5:
                        System.out.println("Logging out... Returned to StyleHub main menu.");
                        break;

                    default:
                        System.out.println("Invalid choice! Please enter a number between 1 and 5.");
                }

            } catch (NumberFormatException e) {
                System.out.println("Invalid input! Please enter a valid number.");
            }

        } while (choice != 5);
    }

    private static void viewAllClothes() {
        System.out.println("\n--- ALL AVAILABLE CLOTHES ---");
        clothesDao.viewClothes();
    }

    private static void addNewClothes() {
        System.out.println("\n--- Add New Clothes (Admin) ---");

        try {
            System.out.print("Enter Clothes Name: ");
            String name = sc.nextLine().trim();

            System.out.print("Enter Category: ");
            String category = sc.nextLine().trim();

            System.out.print("Enter Available Sizes (e.g. S,M,L,XL or 30,32,34): ");
            String size = sc.nextLine().trim();

            System.out.print("Enter Price: ");
            int price = Integer.parseInt(sc.nextLine().trim());

            System.out.print("Enter Quantity: ");
            int quantity = Integer.parseInt(sc.nextLine().trim());

            Clothes clothes = new Clothes(0, name, category, size, price, quantity);
            clothesDao.addClothes(clothes);

        } catch (NumberFormatException e) {
            System.out.println("Invalid input! Price and Quantity must be numbers.");
        }
    }

    private static void updateClothes() {
        System.out.println("\n--- Update Clothes (Admin) ---");

        try {
            System.out.print("Enter Clothes ID to Update: ");
            int id = Integer.parseInt(sc.nextLine().trim());

            System.out.print("Enter New Name: ");
            String name = sc.nextLine().trim();

            System.out.print("Enter New Category: ");
            String category = sc.nextLine().trim();

            System.out.print("Enter New Sizes (e.g. S,M,L,XL): ");
            String size = sc.nextLine().trim();

            System.out.print("Enter New Price: ");
            int price = Integer.parseInt(sc.nextLine().trim());

            System.out.print("Enter New Quantity: ");
            int quantity = Integer.parseInt(sc.nextLine().trim());

            Clothes updated = new Clothes(id, name, category, size, price, quantity);
            clothesDao.updateClothes(updated);

        } catch (ClothNotFoundException e) {
            System.out.println("Update Failed: " + e.getMessage());
        } catch (NumberFormatException e) {
            System.out.println("Invalid input! Please enter valid numeric values for ID, Price, and Quantity.");
        }
    }

    private static void deleteClothes() {
        System.out.println("\n--- Delete Clothes (Admin) ---");

        try {
            System.out.print("Enter Clothes ID to Delete: ");
            int id = Integer.parseInt(sc.nextLine().trim());

            clothesDao.deleteClothes(id);

        } catch (ClothNotFoundException e) {
            System.out.println("Delete Failed: " + e.getMessage());
        } catch (NumberFormatException e) {
            System.out.println("Invalid input! Clothes ID must be a number.");
        }
    }
}
