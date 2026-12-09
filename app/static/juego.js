const contenedorJuego = document.querySelector("#juego");

if (contenedorJuego) {
  const actividadId = Number(contenedorJuego.dataset.actividadId);
  const elementoProgreso = document.querySelector("#progreso-preguntas");
  const elementoEnunciado = document.querySelector("#enunciado-pregunta");
  const elementoOpciones = document.querySelector("#opciones-pregunta");
  const elementoRetroalimentacion = document.querySelector("#retroalimentacion");
  const elementoError = document.querySelector("#error-juego");
  const elementoResultado = document.querySelector("#resultado-juego");
  const elementoResumen = document.querySelector("#resumen-resultado");

  let preguntas = [];
  let indicePregunta = 0;
  let aciertos = 0;
  let insigniasIniciales = new Set();
  let inicio;

  async function solicitar(url, opciones = {}) {
    const respuesta = await fetch(url, {
      credentials: "same-origin",
      ...opciones,
      headers: {
        "Content-Type": "application/json",
        ...opciones.headers,
      },
    });
    const datos = await respuesta.json();
    if (!respuesta.ok) {
      throw new Error(datos.detail || "Ocurrió un error al comunicarse con el juego.");
    }
    return datos;
  }

  function mostrarError(mensaje) {
    elementoError.textContent = mensaje;
    elementoError.hidden = false;
  }

  function deshabilitarOpciones(deshabilitadas) {
    elementoOpciones.querySelectorAll("button").forEach((boton) => {
      boton.disabled = deshabilitadas;
    });
  }

  function mostrarPregunta() {
    const pregunta = preguntas[indicePregunta];
    elementoProgreso.textContent =
      `Pregunta ${indicePregunta + 1} de ${preguntas.length}`;
    elementoEnunciado.textContent = pregunta.enunciado;
    elementoRetroalimentacion.textContent = "";
    elementoOpciones.replaceChildren();

    pregunta.opciones.forEach((opcion) => {
      const boton = document.createElement("button");
      boton.className = "boton";
      boton.type = "button";
      boton.textContent = opcion;
      boton.addEventListener("click", () => responder(pregunta, opcion));
      elementoOpciones.append(boton);
    });
  }

  async function responder(pregunta, respuesta) {
    deshabilitarOpciones(true);
    elementoError.hidden = true;
    try {
      const resultado = await solicitar(
        `/api/actividades/${actividadId}/respuestas`,
        {
          method: "POST",
          body: JSON.stringify({
            pregunta_id: pregunta.id,
            respuesta,
          }),
        },
      );
      if (resultado.correcta) {
        aciertos += 1;
        elementoRetroalimentacion.textContent = "¡Muy bien!";
      } else {
        elementoRetroalimentacion.textContent =
          `La respuesta correcta es: ${resultado.respuesta_correcta}`;
      }

      const continuar = document.createElement("button");
      continuar.className = "boton boton-principal";
      continuar.type = "button";
      continuar.textContent =
        indicePregunta === preguntas.length - 1 ? "Ver resultado" : "Siguiente";
      continuar.addEventListener("click", avanzar);
      elementoOpciones.replaceChildren(continuar);
    } catch (error) {
      mostrarError(`No se pudo revisar la respuesta: ${error.message}`);
      deshabilitarOpciones(false);
    }
  }

  async function avanzar() {
    if (indicePregunta < preguntas.length - 1) {
      indicePregunta += 1;
      mostrarPregunta();
      return;
    }
    await guardarIntento();
  }

  async function guardarIntento() {
    elementoOpciones.replaceChildren();
    elementoRetroalimentacion.textContent = "Guardando tu resultado...";
    const duracionSegundos = Math.floor((performance.now() - inicio) / 1000);
    try {
      await solicitar("/api/intentos", {
        method: "POST",
        body: JSON.stringify({
          actividad_id: actividadId,
          aciertos,
          total: preguntas.length,
          duracion_segundos: duracionSegundos,
        }),
      });
      elementoEnunciado.textContent = "¡Actividad terminada!";
      elementoResumen.textContent =
        `Lograste ${aciertos} de ${preguntas.length} aciertos.`;
      elementoResultado.hidden = false;
      elementoRetroalimentacion.textContent = "";

      try {
        const estado = await solicitar("/api/progreso");
        const nuevasInsignias = estado.misiones.filter(
          (mision) => mision.insignia && !insigniasIniciales.has(mision.id),
        );
        if (nuevasInsignias.length > 0) {
          const nombres = nuevasInsignias.map((mision) => mision.nombre).join(", ");
          elementoRetroalimentacion.textContent =
            `¡Insignia ganada! ${nombres} ★`;
        }
      } catch (error) {
        mostrarError(
          `Tu intento se guardó, pero no se pudo consultar el progreso: ${error.message}`,
        );
      }
    } catch (error) {
      mostrarError(`No se pudo guardar el intento: ${error.message}`);
      elementoRetroalimentacion.textContent = "";
      const reintentar = document.createElement("button");
      reintentar.className = "boton boton-principal";
      reintentar.type = "button";
      reintentar.textContent = "Guardar resultado";
      reintentar.addEventListener("click", guardarIntento);
      elementoOpciones.append(reintentar);
    }
  }

  async function iniciar() {
    try {
      const [actividad, estado] = await Promise.all([
        solicitar(`/api/actividades/${actividadId}/jugar`),
        solicitar("/api/progreso"),
      ]);
      preguntas = actividad.preguntas;
      insigniasIniciales = new Set(
        estado.misiones
          .filter((mision) => mision.insignia)
          .map((mision) => mision.id),
      );
      if (preguntas.length === 0) {
        throw new Error("Esta actividad todavía no tiene preguntas.");
      }
      inicio = performance.now();
      mostrarPregunta();
    } catch (error) {
      mostrarError(`No se pudo cargar la actividad: ${error.message}`);
      elementoEnunciado.textContent = "No se pudo iniciar el juego.";
    }
  }

  iniciar();
}
