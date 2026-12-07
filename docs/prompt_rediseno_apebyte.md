# Prompt: rediseño visual completo de CoyoLabs (diseño ApeByte)

Eres un desarrollador frontend senior trabajando en CoyoLabs, el sistema de gestión de laboratorios de la UTPN. Es una app Flask 3.1 con plantillas Jinja, CSS propio y JavaScript sin framework. Tu tarea es **cambiar el diseño de toda la aplicación** a un sistema visual nuevo, sobrio y profesional. No cambies la lógica de negocio.

## Reglas que no se rompen

1. Trabaja en una rama nueva llamada `rediseno-apebyte`. No toques `main`.
2. Solo editas archivos de `app/templates/**` y `app/static/css/**`, `app/static/js/**` cuando sea estrictamente visual. No edites controladores, modelos, servicios, migraciones ni pruebas.
3. Conserva intactos: cada `url_for`, cada `name` e `id` de formulario, cada `csrf_token`, los bloques Jinja (`title`, `content`, `extra_css`, `extra_js`), las variables de contexto y los `id` que usa el JavaScript (por ejemplo `flashMessagesData`, los del calendario semanal y los de notificaciones). Si cambias un `id` o una clase que un script usa, actualiza el script en el mismo commit.
4. Todo el texto visible sigue en español. No cambies textos salvo para corregir anglicismos evidentes (por ejemplo "Volver a login" pasa a "Volver a iniciar sesión").
5. Ignora la subcarpeta `coyolabs_tester/`: es una copia duplicada del repositorio.
6. Al terminar, `pytest` debe pasar igual que antes y la app debe arrancar con `flask run` sin errores de plantilla.

## Dirección de diseño

Estilo editorial, como un periódico bien maquetado: tipografía con carácter, filetes finos, esquinas rectas y mucho orden. Nada de vidrio esmerilado, degradados, sombras grandes, esquinas redondeadas de 18 a 24 px ni animaciones decorativas. El color comunica identidad y estado, nunca decora.

### Paleta "Desierto de noche"

Reemplaza todas las variables de `:root` en `app/static/css/base.css` por estas, y elimina las antiguas (`--panel*`, `--glass-blur`, `--gold*`, `--green*`, `--shadow-lg`, etc.) sustituyendo cada uso:

```css
:root{
  /* Marca */
  --noche:      #1C2238; /* texto principal, cabecera, botón sólido */
  --terracota:  #B0441F; /* color de marca: acento, enlaces, filete de sección, acción principal */
  --arena:      #F4EEE3; /* fondo de página */
  --papel:      #FBF8F2; /* superficies: tablas, formularios, modales */
  --arena-2:    #EAE1D2; /* fondos alternos, filas de tabla al pasar el cursor */

  /* Estados */
  --ocre:       #D69A2A; /* pendiente: SOLO como relleno con texto --noche, nunca como texto */
  --verde:      #4E6B45; /* aprobado, confirmado, pagado */
  --carmin:     #9E2B3A; /* rechazado, error, adeudo vencido */
  --piedra:     #6F685E; /* texto secundario, vencido, cancelado */

  /* Líneas */
  --filete:       #D9CFBF; /* separadores de 1 px */
  --filete-fuerte:#1C2238; /* filete de sección y doble filete de cabecera */

  /* Tipografía */
  --serif: "Fraunces", "Libre Caslon Text", Georgia, serif;
  --sans:  "Inter Tight", "Libre Franklin", "Helvetica Neue", Arial, sans-serif;

  --radio: 2px;
  --ancho-max: 1240px;
}
```

Regla de proporción: `--arena`, `--papel` y `--noche` cubren el 90 % de la pantalla; `--terracota` marca identidad (logotipo, enlaces, acción principal, filete bajo el título de cada página); los colores de estado solo aparecen en etiquetas, avisos y validaciones.

Contraste verificado (WCAG AA): noche sobre arena 13.6:1, terracota sobre arena 4.9:1, verde 5.2:1, carmín 6.4:1, piedra 4.8:1, texto noche sobre ocre 6.4:1. No uses ocre como color de texto (2.1:1 sobre arena).

### Tipografía

- Carga desde Google Fonts: Fraunces (pesos 400, 600, 700, cursiva 400) e Inter Tight (400, 500, 600, 700). Quita Poppins y Segoe UI.
- Títulos de página (`h1`): serif, 700, 34 a 44 px con `clamp`, `letter-spacing:-.01em`, `text-wrap:balance`.
- Subtítulos (`h2`, `h3`): serif 600.
- Cifras de indicadores (KPI): serif 700, 40 a 48 px, `font-variant-numeric: tabular-nums`.
- Interfaz y texto corrido: sans 15 px, interlineado 1.5.
- Etiquetas pequeñas (encabezados de tabla, labels de formulario, filtros, estados): sans 600, 11 px, MAYÚSCULAS, `letter-spacing:.1em`, color `--piedra`.

### Componentes

Define estos componentes una sola vez en `base.css` y úsalos en todas las plantillas:

- **Botones** (`.btn`, `.btn-primario`, `.btn-secundario`, `.btn-fantasma`, `.btn-peligro`, `.btn-sm`): radio 2 px, sans 600 12 px en mayúsculas con `letter-spacing:.08em`, padding 10 px 18 px. Primario: fondo `--terracota`, texto arena; hover a `--noche`. Secundario: borde 1 px `--noche`, fondo transparente; hover con fondo noche y texto arena. Fantasma: sin borde, subrayado al pasar. Peligro: borde y texto `--carmin`.
- **Etiqueta de estado** (`.estado` + modificador): rectángulo con borde 1 px, 10 px en mayúsculas. `.estado--pendiente` relleno ocre y texto noche; `--aprobado` verde; `--rechazado` carmín; `--vencido` y `--cancelado` piedra; `--activo` terracota. Mapea aquí todos los estados que hoy se pintan con colores sueltos (PENDING, APPROVED, REJECTED, EXPIRED, CANCELLED, PAID, READY, etc.). Usa siempre el mismo texto en español para el mismo estado en toda la app.
- **Tabla** (`.tabla`): fondo papel, encabezado con etiquetas pequeñas y filete inferior 1 px noche, filas separadas por filete 1 px `--filete`, hover `--arena-2`, números alineados a la derecha con cifras tabulares. En móvil, contenedor con scroll horizontal.
- **Formularios**: inputs, selects y textareas con fondo papel, borde 1 px `#B9AE9C`, radio 2 px; foco con borde noche y `box-shadow:0 0 0 1px var(--noche)`. Labels con estilo de etiqueta pequeña. Campos `readonly` con fondo `--arena-2`, borde punteado y texto piedra (resuelve los hallazgos de `QA_FRONTEND_AUDIT_REPORT.md`). Errores en carmín bajo el campo.
- **Indicadores (KPI)**: sin tarjeta ni sombra. Cifra serif grande, etiqueta pequeña debajo, separados por filetes verticales, como la columna de cifras de un periódico.
- **Aviso / flash**: barra con filete izquierdo de 4 px del color del estado y fondo papel.
- **Modal**: fondo papel, filete superior de 4 px noche, sin radio, sombra única `0 20px 60px rgba(28,34,56,.25)`, velo `rgba(28,34,56,.55)`.
- **Sección**: cada bloque de página abre con un título serif y un filete de 1 px; el título de la página lleva debajo un filete corto de 48 × 3 px en terracota.
- **Íconos**: conserva Phosphor, pero solo en navegación y acciones, en tamaño 18 px y color heredado. Quita íconos puramente decorativos de títulos y tarjetas.

### Estructura de página

Reescribe `app/templates/layouts/student_base.html`:

- **Franja superior** de 32 px: fecha larga en español a la izquierda ("viernes, 4 de diciembre de 2026") y "Universidad Tecnológica Paso del Norte" a la derecha, sans 11 px mayúsculas, color piedra, filete inferior.
- **Cabecera fija** (sticky) con fondo arena y doble filete inferior de 3 px noche (`border-bottom:3px double`): a la izquierda el logotipo de texto "CoyoLabs" en serif 700 de 28 px color noche, con la "o" de "Coyo" o un punto final en terracota como firma; en el centro la navegación principal; a la derecha la campana de notificaciones con su contador y el menú de usuario (iniciales en círculo con borde, nombre y rol).
- **Navegación** agrupada por rol usando la misma lógica condicional que hoy usa la barra lateral. Enlace activo con subrayado de 2 px terracota. Si hay más de 6 enlaces para un rol, agrupa los secundarios en un menú desplegable "Administración".
- Se elimina la barra lateral colapsable. Sustituye `sidebar.js` por un script pequeño que abra y cierre el menú móvil y los desplegables (con `aria-expanded`, cierre con Escape y al hacer clic fuera).
- **Móvil (< 860 px)**: la navegación pasa a un panel que baja desde la cabecera al pulsar un botón "Menú".
- **Contenido**: contenedor centrado de `--ancho-max`, padding 24 px; migas de pan con etiquetas pequeñas sobre el título.
- **Pie**: doble filete superior, texto serif cursiva 12 px piedra centrado: "CoyoLabs · Universidad Tecnológica Paso del Norte — Diseñado por ApeByte".
- Quita GSAP y `ui-animations.js`. Las únicas transiciones permitidas son de color y fondo de 150 ms, y respeta `prefers-reduced-motion`.

### Pantalla de acceso (`auth/auth.html`, `auth/reset_password.html`, `auth.css`)

Diseño a dos columnas: a la izquierda un panel noche a toda altura con el logotipo "CoyoLabs" en serif arena, una frase corta en serif cursiva ("Los laboratorios de la UTPN, en orden.") y abajo el sello "Diseñado por ApeByte" en etiqueta pequeña; a la derecha el formulario sobre arena, con pestañas Iniciar sesión / Crear cuenta subrayadas en terracota. En móvil el panel noche se reduce a una franja superior. Conserva toda la lógica JS de `auth.js`.

## Orden de trabajo

Haz un commit por paso, con un mensaje claro en español:

1. Sistema de diseño: reescribe `base.css` (tokens, tipografía, componentes). Unifica `material.css` y `legal.css` sobre los mismos tokens.
2. Layout: `layouts/student_base.html`, el nuevo script de navegación, `components/back_button.html`.
3. Acceso: `auth/*` y `auth.css`.
4. Inicio y panel: `home/*`, `dashboard/*`.
5. Reservaciones: `reservations/*` y `components/reservation_weekly_grid.html`. El calendario semanal usa filetes finos, horas en cifras tabulares y los bloques ocupados con el color de su estado.
6. Usuarios, perfiles y administración: `users/*`, `profile/*`, `admin/*`.
7. Adeudos, notificaciones, reportes y avisos legales: `debts/*`, `notifications/*`, `reports/*`, `legal/*`.
8. Módulos que se retirarán después (`inventory/*`, `inventory_requests/*`, `lostfound/*`, `prints3d/*`, `software/*`, `forum/*`, `ra_client/*`): no les hagas diseño a medida. Solo quita sus `<style>` embebidos y deja que hereden los componentes globales, para que no se vean rotos.

En cada plantilla: elimina los bloques `<style>` embebidos y mueve lo que siga siendo necesario a `base.css` como componente reutilizable. Sustituye tarjetas con sombra por secciones con filetes, y listas de tarjetas de administración por `.tabla`.

## Criterios de aceptación

- No queda ningún `<style>` embebido en las plantillas de los pasos 2 a 7, ni colores hexadecimales fuera de `:root`.
- No quedan `border-radius` mayores a 2 px (salvo avatares y la campana), `backdrop-filter`, degradados ni GSAP.
- Todos los estados usan `.estado--*` con el mismo texto en español en toda la app.
- Navegación completa por teclado con foco visible (`outline:2px solid var(--noche); outline-offset:2px`).
- Se ve bien a 375 px, 768 px y 1280 px de ancho.
- `pytest` pasa y estas rutas cargan sin error con un usuario de cada rol (STUDENT, TEACHER, STAFF, ADMIN): inicio, panel, solicitar reservación, mis reservaciones, cola de reservaciones, mi perfil, notificaciones, usuarios, adeudos, reportes.

Al terminar, entrégame un resumen con: archivos cambiados por paso, cualquier `id` o clase que hayas renombrado y por qué, y lo que no pudiste resolver.
