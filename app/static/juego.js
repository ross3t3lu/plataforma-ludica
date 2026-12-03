const pantallaJuego = document.querySelector("[data-juego]");

if (pantallaJuego) {
  const actividadId = Number(pantallaJuego.dataset.actividadId);
  const alias = pantallaJuego.dataset.alias || "jugador";
  const titulo = document.getElementById("titulo-actividad");
  const descripcion = document.getElementById("descripcion-actividad");
  const progreso = document.getElementById("progreso-pregunta");
  const enunciado = document.getElementById("enunciado-pregunta");
  const opciones = document.getElementById("opciones-pregunta");
  const retroalimentacion = document.getElementById("retroalimentacion");
  const acciones = document.getElementById("acciones-juego");
  const errorJuego = document.getElementById("error-juego");

  let preguntas = [];
  let indicePregunta = 0;
  let aciertos = 0;
  let inicioJuego = 0;
  let respondida = false;

  async function solicitar(url, opcionesSolicitud) {
    const respuesta = await fetch(url, opcionesSolicitud);
    if (!respuesta.ok) {
      throw new Error(`La solicitud falló (${respuesta.status}).`);
    }
    return respuesta.json();
  }

  function mostrarError(error) {
    errorJuego.textContent = `No se pudo completar el juego. ${error.message}`;
    errorJuego.hidden = false;
  }

  function mostrarPregunta() {
    const pregunta = preguntas[indicePregunta];
    respondida = false;
    progreso.textContent = `Pregunta ${indicePregunta + 1} de ${preguntas.length}`;
    enunciado.textContent = pregunta.enunciado;
    retroalimentacion.textContent = "";
    acciones.replaceChildren();
    opciones.replaceChildren();

    for (const opcion of pregunta.opciones) {
      const boton = document.createElement("button");
      boton.type = "button";
      boton.className = "boton";
      boton.textContent = opcion;
      boton.addEventListener("click", () => responder(pregunta.id, opcion));
      opciones.append(boton);
    }
  }

  async function responder(preguntaId, respuesta) {
    if (respondida) return;

    const botones = opciones.querySelectorAll("button");
    botones.forEach((boton) => {
      boton.disabled = true;
    });

    try {
      const resultado = await solicitar(
        `/api/actividades/${actividadId}/respuestas`,
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ pregunta_id: preguntaId, respuesta }),
        },
      );
      respondida = true;
      if (resultado.correcta) {
        aciertos += 1;
        retroalimentacion.textContent = "¡Muy bien!";
      } else {
        retroalimentacion.textContent =
          `La respuesta correcta es: ${resultado.respuesta_correcta}`;
      }

      const botonSiguiente = document.createElement("button");
      botonSiguiente.type = "button";
      botonSiguiente.className = "boton boton-principal";
      botonSiguiente.textContent =
        indicePregunta === preguntas.length - 1
          ? "Terminar actividad"
          : "Siguiente pregunta";
      botonSiguiente.addEventListener("click", () => {
        if (indicePregunta === preguntas.length - 1) {
          finalizar();
        } else {
          indicePregunta += 1;
          mostrarPregunta();
        }
      });
      acciones.replaceChildren(botonSiguiente);
    } catch (error) {
      botones.forEach((boton) => {
        boton.disabled = false;
      });
      mostrarError(error);
    }
  }

  async function finalizar() {
    const boton = acciones.querySelector("button");
    if (boton) boton.disabled = true;

    try {
      const duracionSegundos = Math.floor((performance.now() - inicioJuego) / 1000);
      const intento = await solicitar("/api/intentos", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          actividad_id: actividadId,
          aciertos,
          total: preguntas.length,
          duracion_segundos: duracionSegundos,
        }),
      });
      progreso.textContent = "Actividad completada";
      enunciado.textContent =
        `¡Buen trabajo, ${alias}! Lograste ${intento.aciertos} de ${intento.total} aciertos.`;
      opciones.replaceChildren();
      retroalimentacion.textContent = `Tu resultado: ${intento.porcentaje}%.`;
      acciones.replaceChildren();
    } catch (error) {
      if (boton) boton.disabled = false;
      mostrarError(error);
    }
  }

  solicitar(`/api/actividades/${actividadId}/jugar`)
    .then((actividad) => {
      titulo.textContent = actividad.titulo;
      descripcion.textContent = actividad.descripcion;
      preguntas = actividad.preguntas;
      inicioJuego = performance.now();
      if (preguntas.length === 0) {
        throw new Error("La actividad no tiene preguntas.");
      }
      mostrarPregunta();
    })
    .catch(mostrarError);
}
