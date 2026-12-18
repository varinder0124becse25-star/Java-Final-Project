package dao;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import model.Admin;
import model.Customer;

public class UserDao {

    public UserDao() {
        createDefaultAdminIfNotExist();
    }

    public void createDefaultAdminIfNotExist() {
        String checkSql = "SELECT * FROM users WHERE username = 'admin'";
        String insertSql = "INSERT INTO users (username, password) VALUES ('admin', 'admin123')";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) return;

            Statement st = con.createStatement();
            ResultSet rs = st.executeQuery(checkSql);

            if (!rs.next()) {
                Statement insertStmt = con.createStatement();
                insertStmt.executeUpdate(insertSql);
                insertStmt.close();
            }

            rs.close();
            st.close();
            con.close();

        } catch (Exception e) {
        }
    }

    public boolean registerCustomer(String username, String password) {

        if (username.equalsIgnoreCase("admin")) {
            System.out.println("Error: 'admin' username is reserved! Please choose a different username.");
            return false;
        }

        String sql = "INSERT INTO users (username, password) VALUES (?, ?)";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) {
                System.out.println("Error: Database connection not available.");
                return false;
            }

            PreparedStatement ps = con.prepareStatement(sql);
            ps.setString(1, username);
            ps.setString(2, password);

            int result = ps.executeUpdate();

            ps.close();
            con.close();

            if (result > 0) {
                System.out.println("Registration Successful! You can now log in using Customer Login.");
                return true;
            }

        } catch (Exception e) {
            System.out.println("Registration Error: " + e.getMessage());
        }

        return false;
    }

    public Customer loginCustomer(String username, String password) {

        if (username.equalsIgnoreCase("admin")) {
            System.out.println("Note: 'admin' account must log in using Option 2 (Admin Login).");
            return null;
        }

        String sql = "SELECT * FROM users WHERE username = ? AND password = ?";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) {
                System.out.println("Error: Database connection not available.");
                return null;
            }

            PreparedStatement ps = con.prepareStatement(sql);
            ps.setString(1, username);
            ps.setString(2, password);

            ResultSet rs = ps.executeQuery();

            if (rs.next()) {
                int id = rs.getInt("id");
                String uname = rs.getString("username");
                String pass = rs.getString("password");

                rs.close();
                ps.close();
                con.close();

                return new Customer(id, uname, pass);
            }

            rs.close();
            ps.close();
            con.close();

        } catch (Exception e) {
            System.out.println("Login Error: " + e.getMessage());
        }

        return null;
    }

    public Admin loginAdmin(String username, String password) {

        String sql = "SELECT * FROM users WHERE username = ? AND password = ?";

        try {
            Connection con = DBConnection.getConnection();
            if (con == null) {
                System.out.println("Error: Database connection not available.");
                return null;
            }

            PreparedStatement ps = con.prepareStatement(sql);
            ps.setString(1, username);
            ps.setString(2, password);

            ResultSet rs = ps.executeQuery();

            if (rs.next()) {
                String uname = rs.getString("username");

                if (uname.equalsIgnoreCase("admin")) {
                    int id = rs.getInt("id");
                    String pass = rs.getString("password");

                    rs.close();
                    ps.close();
                    con.close();

                    return new Admin(id, uname, pass);
                }
            }

            rs.close();
            ps.close();
            con.close();

        } catch (Exception e) {
            System.out.println("Admin Login Error: " + e.getMessage());
        }

        return null;
    }
}
