// Fecha de la franja, menú móvil y menús desplegables.
(function () {
  const fecha = document.getElementById("fechaLarga");
  const texto = new Intl.DateTimeFormat("es-MX", {
      weekday: "long", day: "numeric", month: "long", year: "numeric",
  }).format(new Date());
  if (fecha) fecha.textContent = texto;
  document.querySelectorAll("[data-fecha]").forEach((el) => { el.textContent = texto; });

  const btnMenu = document.getElementById("btnMenu");
  const nav = document.getElementById("navPrincipal");
  const toggles = Array.from(document.querySelectorAll("[data-desplegable]"));

  function setMenu(open) {
    if (!btnMenu || !nav) return;
    nav.classList.toggle("is-open", open);
    btnMenu.setAttribute("aria-expanded", String(open));
  }

  function setDesplegable(button, open) {
    const panel = document.getElementById(button.getAttribute("aria-controls"));
    if (!panel) return;
    panel.hidden = !open;
    button.setAttribute("aria-expanded", String(open));
  }

  btnMenu?.addEventListener("click", () => {
    setMenu(btnMenu.getAttribute("aria-expanded") !== "true");
  });

  toggles.forEach((button) => {
    button.addEventListener("click", () => {
      const open = button.getAttribute("aria-expanded") !== "true";
      toggles.forEach((other) => setDesplegable(other, other === button && open));
    });
  });

  document.addEventListener("click", (event) => {
    if (!event.target.closest(".desplegable")) {
      toggles.forEach((button) => setDesplegable(button, false));
    }
    if (!event.target.closest(".cabecera")) setMenu(false);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    const abierto = toggles.find((b) => b.getAttribute("aria-expanded") === "true");
    if (abierto) {
      setDesplegable(abierto, false);
      abierto.focus();
      return;
    }
    if (btnMenu?.getAttribute("aria-expanded") === "true") {
      setMenu(false);
      btnMenu.focus();
    }
  });
})();
