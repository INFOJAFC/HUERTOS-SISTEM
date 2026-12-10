const API = "http://127.0.0.1:5000/api";

async function api(ruta, metodo = "GET", datos) {
  const token = localStorage.getItem("token");
  const headers = { "Content-Type": "application/json" };
  if (token) headers.Authorization = "Bearer " + token;

  const respuesta = await fetch(API + ruta, {
    method: metodo,
    headers: headers,
    body: datos ? JSON.stringify(datos) : undefined
  });

  if (token && (respuesta.status === 401 || respuesta.status === 422)) salir();

  const json = await respuesta.json().catch(() => ({}));
  if (!respuesta.ok) throw new Error(json.error || "Error " + respuesta.status);
  return json;
}

function salir() {
  localStorage.clear();
  location.href = "index.html";
}

function menu() {
  if (!localStorage.getItem("token")) location.href = "index.html";
  document.body.insertAdjacentHTML("afterbegin", `
    <nav class="navbar navbar-dark bg-success px-3 justify-content-start gap-3">
      <span class="navbar-brand">Huertos Urbanos</span>
      <a class="nav-link text-white" href="huertos.html">Huertos</a>
      <a class="nav-link text-white" href="parcelas.html">Parcelas</a>
      <a class="nav-link text-white" href="cultivos.html">Cultivos</a>
      <a class="nav-link text-white" href="siembras.html">Siembras</a>
      <a class="nav-link text-white" href="reportes.html">Reportes</a>
      <a class="nav-link text-white" href="panel.html">Panel</a>
      <button class="btn btn-light btn-sm ms-auto" onclick="salir()">Cerrar sesión</button>
    </nav>`);
}