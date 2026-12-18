package model;

import java.util.ArrayList;

public class Customer extends User {

    private double wallet;
    private ArrayList<CartItem> cart;

    public Customer(int id, String username, String password) {
        super(id, username, password, "Customer");
        this.wallet = 0.0;
        this.cart = new ArrayList<>();
    }

    public double getWallet() {
        return wallet;
    }

    public void setWallet(double wallet) {
        this.wallet = wallet;
    }

    public void addMoney(double amount) {
        if (amount > 0) {
            this.wallet += amount;
            System.out.println("Rs. " + amount + " added successfully!");
            System.out.println("Updated Wallet Balance: Rs. " + this.wallet);
        } else {
            System.out.println("Invalid amount! Amount must be greater than 0.");
        }
    }

    public boolean deductMoney(double amount) {
        if (this.wallet >= amount) {
            this.wallet -= amount;
            return true;
        }
        return false;
    }

    public ArrayList<CartItem> getCart() {
        return cart;
    }

    public void addToCart(CartItem item) {
        cart.add(item);
    }

    public void clearCart() {
        cart.clear();
    }

    @Override
    public void displayRole() {
        System.out.println("Role: StyleHub Customer [Browsing, Cart & Ordering Access]");
    }
}
