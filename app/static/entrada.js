const formularioEntrada = document.getElementById("formulario-entrada");

if (formularioEntrada) {
  const codigoClase = document.getElementById("codigo-clase");
  const botonBuscar = document.getElementById("buscar-clase");
  const opcionesEntrada = document.getElementById("opciones-entrada");
  const selectorNino = document.getElementById("nino-id");
  const estadoEntrada = document.getElementById("estado-entrada");
  const botonEntrar = document.getElementById("entrar");

  function mostrarEstado(mensaje, esError = false) {
    estadoEntrada.textContent = mensaje;
    estadoEntrada.classList.toggle("error-juego", esError);
  }

  botonBuscar.addEventListener("click", async () => {
    const codigo = codigoClase.value.trim().toUpperCase();
    opcionesEntrada.hidden = true;
    selectorNino.replaceChildren();

    if (codigo.length !== 6) {
      mostrarEstado("El código debe tener 6 caracteres.", true);
      return;
    }

    botonBuscar.disabled = true;
    mostrarEstado("Buscando la clase…");
    try {
      const respuesta = await fetch(
        `/api/clases/${encodeURIComponent(codigo)}/ninos`,
      );
      const datos = await respuesta.json();
      if (!respuesta.ok) {
        throw new Error(datos.detail || `Error ${respuesta.status}`);
      }
      if (datos.length === 0) {
        throw new Error("La clase todavía no tiene niños registrados.");
      }

      for (const nino of datos) {
        const opcion = document.createElement("option");
        opcion.value = nino.id;
        opcion.textContent = nino.alias;
        selectorNino.append(opcion);
      }
      opcionesEntrada.hidden = false;
      mostrarEstado("¡Clase encontrada! Elige tu nombre y avatar.");
    } catch (error) {
      mostrarEstado(error.message, true);
    } finally {
      botonBuscar.disabled = false;
    }
  });

  formularioEntrada.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    const avatar = formularioEntrada.querySelector(
      'input[name="avatar"]:checked',
    )?.value;
    if (!selectorNino.value || !avatar) {
      mostrarEstado("Elige tu nombre y un avatar para continuar.", true);
      return;
    }

    botonEntrar.disabled = true;
    mostrarEstado("Ingresando…");
    try {
      const respuesta = await fetch("/api/ingreso", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          codigo: codigoClase.value.trim().toUpperCase(),
          nino_id: Number(selectorNino.value),
          avatar,
        }),
      });
      const datos = await respuesta.json();
      if (!respuesta.ok) {
        throw new Error(datos.detail || `Error ${respuesta.status}`);
      }
      window.location.assign("/juego");
    } catch (error) {
      mostrarEstado(error.message, true);
      botonEntrar.disabled = false;
    }
  });
}
