package com.espe.sistemaregistroforestal.dao;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 *
 * @author alexa
 */
public class ConnectionBdd {
    private static final String URL = System.getenv("DB_URL");
    private static final String USER = System.getenv("DB_USER");
    private static final String PASSWORD = System.getenv("DB_PASSWORD");
    
    private static final Logger logger = Logger.getLogger(ConnectionBdd.class.getName());


    static {
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
        } catch (ClassNotFoundException e) {
            logger.log(Level.SEVERE, "No se encontró el driver JDBC.", e);
        }
    }

    public static Connection getConexion() throws SQLException {
        try {
            return DriverManager.getConnection(URL, USER, PASSWORD);
        } catch (SQLException e) {
            String contextInfo = String.format("No se pudo establecer conexión a la base de datos en %s. Verifique la configuración y que el servidor esté accesible.", 
                URL != null ? URL.substring(0, URL.indexOf("?", URL.indexOf("://"))) : "URL no configurada");
            throw new SQLException(contextInfo, e);
        }
    }
}
