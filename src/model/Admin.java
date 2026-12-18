package model;

public class Admin extends User {

    public Admin(int id, String username, String password) {
        super(id, username, password, "Admin");
    }

    @Override
    public void displayRole() {
        System.out.println("Role: StyleHub Administrator [Full Store & Inventory Control]");
    }
}
