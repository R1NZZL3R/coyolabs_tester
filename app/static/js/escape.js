/* Escapa texto antes de insertarlo con innerHTML. */
function escaparHTML(valor) {
  return String(valor ?? "").replace(/[&<>"']/g, (c) => (
    { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]
  ));
}

/* Copia de un objeto plano con sus textos escapados. */
function escaparCampos(objeto) {
  return Object.fromEntries(Object.entries(objeto).map(
    ([clave, valor]) => [clave, typeof valor === "string" ? escaparHTML(valor) : valor]
  ));
}
