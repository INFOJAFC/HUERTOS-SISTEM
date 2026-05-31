async function crud(ruta, campos) {
  menu();
  const esAdmin = localStorage.getItem("rol") === "admin";
  const form = document.getElementById("formulario");
  const tabla = document.getElementById("tabla");
  let editando = null;
    const buscar = document.createElement("input");
  buscar.className = "form-control mb-2";
  buscar.placeholder = "Buscar...";
  tabla.closest("table").before(buscar);

  buscar.oninput = () => {
    const texto = buscar.value.toLowerCase();
    [...tabla.rows].forEach(fila => {
      const contenido = [...fila.cells].slice(0, -1).map(c => c.textContent).join(" ");
      fila.hidden = !contenido.toLowerCase().includes(texto);
    });
  };


  // 1. Llenar las listas desplegables
  for (const c of campos.filter(c => c.origen)) {
    const opciones = await api(c.origen);
    opciones.forEach(o => form.elements[c.nombre].add(new Option(o.nombre, o.id)));
  }
  if (!esAdmin) form.remove();

  // 2. Mostrar la tabla (GET)
  async function cargar() {
    const lista = await api(ruta);
    tabla.innerHTML = "";
    buscar.value = "";
    lista.forEach(item => {
      const fila = tabla.insertRow();
      campos.forEach(c => {
        let texto = item[c.nombre] ?? "";
        if (c.origen) {
          const opciones = [...form.elements[c.nombre].options];
          texto = opciones.find(o => o.value == texto)?.text ?? texto;
        }
        fila.insertCell().textContent = texto;
      });
      const acciones = fila.insertCell();
      if (esAdmin) {
        boton(acciones, "Editar", "btn-warning", () => editar(item));
        boton(acciones, "Eliminar", "btn-danger", () => eliminar(item));
      }
    });
  }

  function boton(lugar, texto, color, accion) {
    const b = document.createElement("button");
    b.textContent = texto;
    b.className = "btn btn-sm me-1 " + color;
    b.onclick = accion;
    lugar.appendChild(b);
  }

  // 3. Pasar los datos al formulario
  function editar(item) {
    editando = item.id;
    campos.forEach(c => {
      form.elements[c.nombre].value = item[c.nombre] ?? "";
      if (c.fijo) form.elements[c.nombre].disabled = true;
    });
  }

  // 4. Eliminar (DELETE)
  async function eliminar(item) {
    if (!confirm("¿Eliminar este registro?")) return;
    try {
      await api(ruta + "/" + item.id, "DELETE");
      form.reset();
      await cargar();
    } catch (error) { alert(error.message); }
  }

  // 5. Limpiar el formulario
  form.onreset = () => {
    editando = null;
    campos.forEach(c => form.elements[c.nombre].disabled = false);
  };

  // 6. Guardar: POST si es nuevo, PUT si se está editando
  form.onsubmit = async (e) => {
    e.preventDefault();
    const datos = {};
    campos.forEach(c => datos[c.nombre] = form.elements[c.nombre].value || null);
    try {
      if (editando) await api(ruta + "/" + editando, "PUT", datos);
      else await api(ruta, "POST", datos);
      form.reset();
      await cargar();
    } catch (error) { alert(error.message); }
  };

  await cargar();
}
