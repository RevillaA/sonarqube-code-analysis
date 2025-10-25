package com.espe.sistemaregistroforestal.controller;

import com.espe.sistemaregistroforestal.model.ConservationActivities;
import com.espe.sistemaregistroforestal.model.TipoActividad;
import com.espe.sistemaregistroforestal.service.ConservativonActivitiesService;
import java.io.IOException;
import java.io.PrintWriter;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.time.LocalDate;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

@WebServlet(name = "ConservationActivitiesController", urlPatterns = {"/ConservationActivities"})
public class ConservationActivitiesController extends HttpServlet {

    private final transient ConservativonActivitiesService service = new ConservativonActivitiesService();
    private static final Logger logger = Logger.getLogger(ConservationActivitiesController.class.getName());

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String option = request.getParameter("option");
        if (option == null) option = "findAll";

        try {
            switch (option) {
                case "new":
                    request.getRequestDispatcher("/ActivitiesFrm.jsp").forward(request, response);
                    break;
                case "update":
                    int id = Integer.parseInt(request.getParameter("id"));
                    ConservationActivities actividad = service.obtenerPorId(id);
                    request.setAttribute("actividad", actividad);
                    request.getRequestDispatcher("/ActivitiesFrm.jsp").forward(request, response);
                    break;
                case "delete":
                    int deleteId = Integer.parseInt(request.getParameter("id"));
                    service.borrarActividadLogica(deleteId);
                    response.sendRedirect(request.getContextPath() + "/ConservationActivities");
                    break;
                default:
                    List<ConservationActivities> lista = service.listarActividades();
                    request.setAttribute("listaActividades", lista);
                    request.getRequestDispatcher("/Activities.jsp").forward(request, response);
            }
        } catch (ServletException | IOException | NumberFormatException e) {
            logger.log(Level.SEVERE, "Error procesando GET en ConservationActivitiesController", e);
            try {
                response.sendError(HttpServletResponse.SC_INTERNAL_SERVER_ERROR, "Error interno del servidor");
            } catch (IOException ioe) {
                logger.log(Level.SEVERE, "Error al enviar respuesta de error al cliente", ioe);
            }
        }
    }


    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        try {
            String idParam = request.getParameter("id");
            String nombre = request.getParameter("nombreActividad");
            String fechaStr = request.getParameter("fechaActividad");
            String responsable = request.getParameter("responsable");
            String tipoActividad = request.getParameter("tipoActividad");
            String descripcion = request.getParameter("descripcion");
            int zonaId = Integer.parseInt(request.getParameter("zonaId"));

            logger.info(() -> String.format("Verificando existencia de zona con ID: %d", zonaId));

            if (!service.validarZonaExistente(zonaId)) {
                response.setContentType("text/html;charset=UTF-8");
                try (PrintWriter out = response.getWriter()) {
                    out.println("<script>");
                    out.println("alert('La zona con ID " + zonaId + " no existe.');");
                    out.println("window.history.back();");
                    out.println("</script>");
                }
                return;
            }

            ConservationActivities actividad = new ConservationActivities();
            actividad.setNombreActividad(nombre);
            actividad.setFechaActividad(LocalDate.parse(fechaStr));
            actividad.setResponsable(responsable);
            actividad.setTipoActividad(TipoActividad.fromString(tipoActividad));
            actividad.setDescripcion(descripcion);
            actividad.setZonaId(zonaId);

            if (idParam == null || idParam.isEmpty()) {
                service.insertarActividad(actividad);
            } else {
                actividad.setId(Integer.parseInt(idParam));
                service.actualizarActividad(actividad);
            }

            response.sendRedirect(request.getContextPath() + "/ConservationActivities");

        } catch (Exception e) {
            logger.log(Level.SEVERE, "Error procesando POST en ConservationActivitiesController", e);
            try {
                response.sendError(HttpServletResponse.SC_INTERNAL_SERVER_ERROR, "Error interno del servidor");
            } catch (IOException ioe) {
                logger.log(Level.SEVERE, "Error al enviar respuesta de error al cliente", ioe);
            }
        }
    }

    @Override
    public String getServletInfo() {
        return "Controlador para las actividades de conservación";
    }
}
