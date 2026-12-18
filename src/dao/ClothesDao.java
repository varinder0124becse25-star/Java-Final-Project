package dao;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import java.util.ArrayList;
import model.Clothes;
import exception.ClothNotFoundException;

public class ClothesDao implements ClothOperations {

    @Override
    public void addClothes(Clothes c) {
        String sql = "INSERT INTO clothes (name, category, size, price, quantity) VALUES (?, ?, ?, ?, ?)";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) return;

            PreparedStatement ps = con.prepareStatement(sql);
            ps.setString(1, c.getName());
            ps.setString(2, c.getCategory());
            ps.setString(3, c.getSize());
            ps.setInt(4, c.getPrice());
            ps.setInt(5, c.getQuantity());

            ps.executeUpdate();
            System.out.println("Clothes Added Successfully to StyleHub!");

            ps.close();
            con.close();

        } catch (Exception e) {
            System.out.println("Error adding clothes: " + e.getMessage());
        }
    }

    @Override
    public ArrayList<Clothes> getAllClothes() {
        ArrayList<Clothes> list = new ArrayList<>();
        String sql = "SELECT * FROM clothes";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) return list;

            Statement st = con.createStatement();
            ResultSet rs = st.executeQuery(sql);

            while (rs.next()) {
                Clothes c = new Clothes(
                    rs.getInt("id"),
                    rs.getString("name"),
                    rs.getString("category"),
                    rs.getString("size"),
                    rs.getInt("price"),
                    rs.getInt("quantity")
                );
                list.add(c);
            }

            rs.close();
            st.close();
            con.close();

        } catch (Exception e) {
            System.out.println("Error fetching clothes: " + e.getMessage());
        }

        return list;
    }

    public void viewClothes() {
        ArrayList<Clothes> list = getAllClothes();

        if (list.isEmpty()) {
            System.out.println("No clothes available in StyleHub inventory.");
            return;
        }

        System.out.println("--------------------------------------------------------------------------");
        System.out.printf("%-5s %-20s %-12s %-15s %-10s %-10s%n",
                "ID", "NAME", "CATEGORY", "SIZES", "PRICE", "QUANTITY");
        System.out.println("--------------------------------------------------------------------------");

        for (Clothes c : list) {
            System.out.printf("%-5d %-20s %-12s %-15s Rs. %-6d %-10d%n",
                c.getId(), c.getName(), c.getCategory(), c.getSize(), c.getPrice(), c.getQuantity());
        }

        System.out.println("--------------------------------------------------------------------------");
    }

    @Override
    public Clothes getClothesById(int id) {
        String sql = "SELECT * FROM clothes WHERE id = ?";
        Clothes c = null;

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) return null;

            PreparedStatement ps = con.prepareStatement(sql);
            ps.setInt(1, id);

            ResultSet rs = ps.executeQuery();

            if (rs.next()) {
                c = new Clothes(
                    rs.getInt("id"),
                    rs.getString("name"),
                    rs.getString("category"),
                    rs.getString("size"),
                    rs.getInt("price"),
                    rs.getInt("quantity")
                );
            }

            rs.close();
            ps.close();
            con.close();

        } catch (Exception e) {
            System.out.println("Error fetching item by ID: " + e.getMessage());
        }

        return c;
    }

    @Override
    public void updateClothes(Clothes c) throws ClothNotFoundException {
        String sql = "UPDATE clothes SET name=?, category=?, size=?, price=?, quantity=? WHERE id=?";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) return;

            PreparedStatement ps = con.prepareStatement(sql);
            ps.setString(1, c.getName());
            ps.setString(2, c.getCategory());
            ps.setString(3, c.getSize());
            ps.setInt(4, c.getPrice());
            ps.setInt(5, c.getQuantity());
            ps.setInt(6, c.getId());

            int rows = ps.executeUpdate();

            ps.close();
            con.close();

            if (rows > 0) {
                System.out.println("Clothes Updated Successfully in StyleHub!");
            } else {
                throw new ClothNotFoundException("Cannot update! Clothes ID " + c.getId() + " does not exist.");
            }

        } catch (ClothNotFoundException e) {
            throw e;
        } catch (Exception e) {
            System.out.println("Error updating clothes: " + e.getMessage());
        }
    }

    @Override
    public void deleteClothes(int id) throws ClothNotFoundException {
        String sql = "DELETE FROM clothes WHERE id = ?";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) return;

            PreparedStatement ps = con.prepareStatement(sql);
            ps.setInt(1, id);

            int rows = ps.executeUpdate();

            ps.close();
            con.close();

            if (rows > 0) {
                System.out.println("Clothes Deleted Successfully from StyleHub!");
            } else {
                throw new ClothNotFoundException("Cannot delete! Clothes ID " + id + " does not exist.");
            }

        } catch (ClothNotFoundException e) {
            throw e;
        } catch (Exception e) {
            System.out.println("Error deleting clothes: " + e.getMessage());
        }
    }

    @Override
    public boolean reduceStock(int clothId, int orderQty) {
        String sql = "UPDATE clothes SET quantity = quantity - ? WHERE id = ? AND quantity >= ?";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) return false;

            PreparedStatement ps = con.prepareStatement(sql);
            ps.setInt(1, orderQty);
            ps.setInt(2, clothId);
            ps.setInt(3, orderQty);

            int rows = ps.executeUpdate();

            ps.close();
            con.close();

            return rows > 0;
        } catch (Exception e) {
            System.out.println("Stock update error: " + e.getMessage());
            return false;
        }
    }
}
