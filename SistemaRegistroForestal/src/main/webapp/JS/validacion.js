function alertarYFoco(campo, mensaje) {
    alert(mensaje);
    campo.focus();
}

function validarObligatorio(campo) {
    const valor = campo.value.trim();
    if (valor === "") {
        alertarYFoco(campo, `El campo "${campo.name}" es obligatorio.`);
        return false;
    }
    return true;
}

function validarSoloTexto(campo) {
    const valor = campo.value.trim();
    const tipo = campo.getAttribute("type") || campo.tagName.toLowerCase();

    if ((tipo === "text" || tipo === "textarea") && /\d/.test(valor)) {
        alertarYFoco(campo, `El campo "${campo.name}" no puede contener números.`);
        return false;
    }

    if ((tipo === "text" || tipo === "textarea") && !/^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s.,-]*$/.test(valor)) {
        alertarYFoco(campo, `El campo "${campo.name}" contiene caracteres no permitidos.`);
        return false;
    }

    return true;
}

function validarNumero(campo) {
    const valor = campo.value.trim();
    if (campo.getAttribute("type") === "number") {
        const numero = Number.parseFloat(valor);
        if (numero <= 0 || Number.isNaN(numero)) {
            alertarYFoco(campo, `El campo "${campo.name}" debe ser un número positivo.`);
            return false;
        }
    }
    return true;
}

function validarFecha(campo) {
    const valor = campo.value.trim();
    if (campo.getAttribute("type") === "date") {
        if (!/^\d{4}-\d{2}-\d{2}$/.test(valor)) {
            alertarYFoco(campo, `El campo "${campo.name}" debe tener una fecha válida (yyyy-mm-dd).`);
            return false;
        }
    }
    return true;
}

function validarEmail(campo) {
    const valor = campo.value.trim();
    if (campo.getAttribute("type") === "email") {
        if (!/^[\w.-]+@[a-zA-Z\d.-]+\.[a-zA-Z]{2,}$/.test(valor)) {
            alertarYFoco(campo, `El campo "${campo.name}" debe ser un correo válido.`);
            return false;
        }
    }
    return true;
}

function validarCampo(campo) {
    return validarObligatorio(campo) &&
           validarSoloTexto(campo) &&
           validarNumero(campo) &&
           validarFecha(campo) &&
           validarEmail(campo);
}

document.addEventListener("DOMContentLoaded", function () {
    const formularios = document.querySelectorAll("form");

    formularios.forEach(formulario => {
        formulario.addEventListener("submit", function (e) {
            const campos = formulario.querySelectorAll("[required]");
            for (let campo of campos) {
                if (!validarCampo(campo)) {
                    e.preventDefault();
                    break;
                }
            }
        });
    });
});