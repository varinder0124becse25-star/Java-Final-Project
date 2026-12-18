package model;

public class CartItem {

    private Clothes cloth;
    private String selectedSize;
    private int quantity;

    public CartItem(Clothes cloth, String selectedSize, int quantity) {
        this.cloth = cloth;
        this.selectedSize = selectedSize;
        this.quantity = quantity;
    }

    public Clothes getCloth() {
        return cloth;
    }

    public String getSelectedSize() {
        return selectedSize;
    }

    public void setSelectedSize(String selectedSize) {
        this.selectedSize = selectedSize;
    }

    public int getQuantity() {
        return quantity;
    }

    public void setQuantity(int quantity) {
        this.quantity = quantity;
    }

    public int getTotalPrice() {
        return cloth.getPrice() * quantity;
    }

    public void displayItem() {
        System.out.printf("%-5d %-15s %-15s %-10s %-10d %-10d Rs. %-10d%n",
            cloth.getId(), cloth.getName(), cloth.getCategory(), selectedSize, cloth.getPrice(), quantity, getTotalPrice());
    }
}
