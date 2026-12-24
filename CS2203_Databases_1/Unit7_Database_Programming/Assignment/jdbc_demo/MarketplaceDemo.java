import java.sql.*;
import java.util.*;
import java.util.concurrent.*;

/**
 * Evidence for the CS 2203 Unit 7 assignment: a marketplace order as one JDBC transaction,
 * a rollback when stock runs out, two buyers racing for the last item, and a dynamic,
 * parameterized product search. Run with run_demo.sh (MariaDB 10.11 in Docker).
 */
public class MarketplaceDemo {
    static final String URL = System.getenv().getOrDefault("DB_URL", "jdbc:mariadb://172.17.0.4:3306/u7_market");
    static final String USER = "root", PASS = System.getenv().getOrDefault("DB_PASS", "pw");

    static Connection connect() throws SQLException { return DriverManager.getConnection(URL, USER, PASS); }

    public static void main(String[] args) throws Exception {
        try (Connection c = connect(); Statement s = c.createStatement()) {
            System.out.println("Connected through " + c.getMetaData().getDriverName() + " " + c.getMetaData().getDriverVersion()
                    + " to " + c.getMetaData().getDatabaseProductVersion());
            for (String sql : new String[]{
                    "DROP TABLE IF EXISTS order_items", "DROP TABLE IF EXISTS orders", "DROP TABLE IF EXISTS products", "DROP TABLE IF EXISTS users",
                    "CREATE TABLE users(user_id INT PRIMARY KEY, name VARCHAR(50) NOT NULL) ENGINE=InnoDB",
                    "CREATE TABLE products(product_id INT PRIMARY KEY, name VARCHAR(60) NOT NULL, category VARCHAR(30), price DECIMAL(10,2) NOT NULL,"
                            + " stock INT NOT NULL CHECK (stock >= 0)) ENGINE=InnoDB",
                    "CREATE TABLE orders(order_id INT AUTO_INCREMENT PRIMARY KEY, buyer_id INT NOT NULL REFERENCES users(user_id),"
                            + " total DECIMAL(10,2) NOT NULL DEFAULT 0) ENGINE=InnoDB",
                    "CREATE TABLE order_items(order_id INT REFERENCES orders(order_id), product_id INT REFERENCES products(product_id),"
                            + " qty INT NOT NULL, PRIMARY KEY(order_id, product_id)) ENGINE=InnoDB",
                    "INSERT INTO users VALUES (1,'Amina'),(2,'Brian'),(3,'Chloe')",
                    "INSERT INTO products VALUES (101,'Wireless headphones','Electronics',40.00,5),(102,'Phone charger','Electronics',12.50,1),"
                            + "(103,'Handmade basket','Home',25.00,1),(104,'Desk lamp','Home',18.00,7)"})
                s.execute(sql);
        }
        System.out.println("\n== 1 order that succeeds ==");
        placeOrder(1, Map.of(101, 2, 102, 1));
        printState();
        System.out.println("\n== 2 order that fails on its second item (charger sold out) ==");
        placeOrder(2, new LinkedHashMap<>(Map.of(101, 1)) {{ put(102, 1); }});
        printState();
        System.out.println("\n== 3 two buyers race for the last basket (product 103, stock 1) ==");
        ExecutorService pool = Executors.newFixedThreadPool(2);
        CountDownLatch go = new CountDownLatch(1);
        List<Future<?>> fs = new ArrayList<>();
        for (int buyer : new int[]{2, 3}) fs.add(pool.submit(() -> { go.await(); placeOrder(buyer, Map.of(103, 1)); return null; }));
        go.countDown(); for (Future<?> f : fs) f.get(); pool.shutdown();
        printState();
        System.out.println("\n== 4 dynamic search built at runtime, values bound as parameters ==");
        search(null, "Home", 30.0);
        search("x' OR '1'='1", null, null);
    }

    /** One order = one transaction: insert order, lock and decrement each product's stock, insert items, then commit. */
    static void placeOrder(int buyer, Map<Integer, Integer> items) throws SQLException {
        try (Connection c = connect()) {
            c.setAutoCommit(false);
            c.setTransactionIsolation(Connection.TRANSACTION_REPEATABLE_READ);
            try (PreparedStatement newOrder = c.prepareStatement("INSERT INTO orders(buyer_id) VALUES (?)", Statement.RETURN_GENERATED_KEYS);
                 PreparedStatement lock = c.prepareStatement("SELECT name, price, stock FROM products WHERE product_id = ? FOR UPDATE");
                 PreparedStatement take = c.prepareStatement("UPDATE products SET stock = stock - ? WHERE product_id = ?");
                 PreparedStatement line = c.prepareStatement("INSERT INTO order_items VALUES (?, ?, ?)");
                 PreparedStatement total = c.prepareStatement("UPDATE orders SET total = ? WHERE order_id = ?")) {
                newOrder.setInt(1, buyer); newOrder.executeUpdate();
                ResultSet k = newOrder.getGeneratedKeys(); k.next(); int orderId = k.getInt(1);
                double sum = 0;
                for (var e : items.entrySet()) {
                    lock.setInt(1, e.getKey()); ResultSet r = lock.executeQuery(); r.next();
                    if (r.getInt("stock") < e.getValue())
                        throw new SQLException("insufficient stock for " + r.getString("name") + " (have " + r.getInt("stock") + ", need " + e.getValue() + ")");
                    take.setInt(1, e.getValue()); take.setInt(2, e.getKey()); take.executeUpdate();
                    line.setInt(1, orderId); line.setInt(2, e.getKey()); line.setInt(3, e.getValue()); line.executeUpdate();
                    sum += r.getDouble("price") * e.getValue();
                }
                total.setDouble(1, sum); total.setInt(2, orderId); total.executeUpdate();
                c.commit();
                System.out.printf("buyer %d: COMMIT order %d, total $%.2f%n", buyer, orderId, sum);
            } catch (SQLException ex) {
                c.rollback();
                System.out.println("buyer " + buyer + ": ROLLBACK, " + ex.getMessage());
            }
        }
    }

    static void printState() throws SQLException {
        try (Connection c = connect(); Statement s = c.createStatement()) {
            ResultSet r = s.executeQuery("SELECT GROUP_CONCAT(CONCAT(product_id,'=',stock) ORDER BY product_id) FROM products");
            r.next(); System.out.print("stock: " + r.getString(1));
            r = s.executeQuery("SELECT COUNT(*), (SELECT COUNT(*) FROM order_items) FROM orders");
            r.next(); System.out.println(" | orders: " + r.getInt(1) + ", order lines: " + r.getInt(2));
        }
    }

    /** Dynamic SQL: the WHERE clause depends on which filters the shopper used, but every value is a ? parameter. */
    static void search(String name, String category, Double maxPrice) throws SQLException {
        StringBuilder sql = new StringBuilder("SELECT product_id, name, price FROM products WHERE 1=1");
        List<Object> params = new ArrayList<>();
        if (name != null) { sql.append(" AND name = ?"); params.add(name); }
        if (category != null) { sql.append(" AND category = ?"); params.add(category); }
        if (maxPrice != null) { sql.append(" AND price <= ?"); params.add(maxPrice); }
        try (Connection c = connect(); PreparedStatement p = c.prepareStatement(sql.toString())) {
            for (int i = 0; i < params.size(); i++) p.setObject(i + 1, params.get(i));
            ResultSet r = p.executeQuery(); int n = 0; StringBuilder out = new StringBuilder();
            while (r.next()) { n++; out.append(" [").append(r.getInt(1)).append(' ').append(r.getString(2)).append(" $").append(r.getBigDecimal(3)).append(']'); }
            System.out.println("SQL: " + sql + "  params=" + params + "\n  -> " + n + " row(s)" + out);
        }
    }
}
