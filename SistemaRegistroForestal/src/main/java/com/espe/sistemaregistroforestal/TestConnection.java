/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.espe.sistemaregistroforestal;

import com.espe.sistemaregistroforestal.dao.ConnectionBdd;
import java.sql.Connection;
import java.sql.SQLException;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 *
 * @author alexa
 */
public class TestConnection {
    
    private static final Logger logger = Logger.getLogger(TestConnection.class.getName());

    public static void main(String[] args) {
        try (Connection conn = ConnectionBdd.getConexion()) {
            if (conn != null) {
                logger.info("Conexión exitosa a la base de datos.");
            } else {
                logger.warning("La conexión a la base de datos es nula.");
            }
        } catch (SQLException e) {
            logger.log(Level.SEVERE, "Error al conectar a la base de datos.", e);
        }
    }
}
