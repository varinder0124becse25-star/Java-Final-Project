package model;

public class Clothes {

    private int id;
    private String name;
    private String category;
    private String size;
    private int price;
    private int quantity;

    public Clothes(int id, String name, String category,
                   String size, int price, int quantity) {

        this.id = id;
        this.name = name;
        this.category = category;
        this.size = size;
        this.price = price;
        this.quantity = quantity;
    }

    public int getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public String getCategory() {
        return category;
    }

    public String getSize() {
        return size;
    }

    public int getPrice() {
        return price;
    }

    public int getQuantity() {
        return quantity;
    }

    public void setName(String name) {
        this.name = name;
    }

    public void setCategory(String category) {
        this.category = category;
    }

    public void setSize(String size) {
        this.size = size;
    }

    public void setPrice(int price) {
        this.price = price;
    }

    public void setQuantity(int quantity) {
        this.quantity = quantity;
    }

    public void displayDetails() {
        System.out.printf("%-5d %-15s %-15s %-10s %-10d %-10d%n",
                id, name, category, size, price, quantity);
    }
}
