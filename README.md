# Panky para tu empresa

<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/panky-logo-dark.svg">
  <img src="assets/panky-logo-light.svg" alt="Panky" width="260">
</picture></p>

Panky es un asistente que recuerda el trabajo de una organización y ayuda a
encontrar, actualizar y compartir lo que corresponde a cada persona. Puedes
hablar con él desde Codex dentro de ChatGPT Desktop, Claude Desktop en modo
Code o Antigravity. El historial
de cada aplicación puede ser distinto; el contexto de trabajo publicado y tus
permisos siguen siendo los mismos.

## Qué puede hacer

- Encontrar información de tu equipo y citar de dónde salió.
- Guardar avances que conviene recordar y comprobar que quedaron disponibles.
- Ayudarte con documentos, recursos y herramientas que tu empresa conectó.
- Guiar altas, cambios de puesto, permisos y bajas cuando tu cuenta tiene
  autorización para ello.
- Mantener aparte tus notas personales. Cambiar de interfaz de IA no abre el
  contexto de otra persona.

Panky no adivina permisos por tu cargo ni porque hayas recibido un enlace. Tu
empresa define quién puede leer o modificar cada contexto y recurso. Panky
comprueba tu cuenta de trabajo y la política vigente antes de mostrar o hacer
algo. Las acciones de administración disponibles dependen de tu Seat activo;
si una acción no está permitida, no aparece como opción para ti.

## Cómo funciona la seguridad

El **Core** de la empresa registra su estructura, los puestos y las reglas.
El **Prisma Gateway** comprueba tu inicio de sesión con Google, consulta esas
reglas y conecta las herramientas aprobadas, como Google Workspace. Antes de
cada acción vuelve a verificar tu acceso. GitHub transporta los archivos de
contexto entre instalaciones, pero una llave de GitHub no sustituye tus
permisos en Panky. Los cambios importantes dejan un recibo y se publican en
una versión revisada del Core.

Durante una prueba de concepto, la empresa puede usar una cuenta GitHub de
transporte compartida; cada computadora recibe su propia llave. Tu cuenta
Google de trabajo sigue identificándote y limitando lo que Panky te muestra.
Quien tenga una de esas llaves puede acceder directamente por Git a los
repositorios concedidos a la cuenta compartida. La empresa debe tratarla como
una credencial de prueba y retirarla al pasar a cuentas individuales.

## Cómo empezar

El administrador prepara la empresa una vez y te entrega un ZIP firmado.
Extrae el ZIP y abre esa carpeta en tu agente de IA preferido. El agente
comprueba el paquete, instala la versión firmada disponible y te guía por el
inicio de sesión con Google. No compartas contraseñas ni códigos en el chat.

- [Instalación para cada persona](docs/END_USER_INSTALL.md)
- [Instalación técnica de la empresa](docs/TECH_INSTALL.md)

Necesitas Visual Studio Code, la interfaz de IA que prefieras y un plan que
permita usar ese agente. Para el uso cotidiano, considera un plan de pago de
entrada cercano a USD 20 al mes; los precios y límites dependen del proveedor.

Al terminar, el instalador abre el primer chat en la aplicación elegida con
un proyecto que lleva el nombre de tu asistente y tu empresa. Para los chats
siguientes, abre ese mismo proyecto y crea allí una conversación. Puedes
continuar desde otra aplicación con el mismo contexto autorizado, sin reinstalar
ni repetir Google; el historial de mensajes de cada aplicación sigue separado.

## Las altas que puedes pedirle

La preparación técnica ocurre una vez por empresa. Después, cada persona
instala su copia y Panky la ayuda a conocer su puesto. Las demás altas se
piden cuando la empresa necesita incorporar o cambiar algo. Panky hará las
preguntas que falten y mostrará el resultado antes de aplicar cambios que
afecten a otras personas.

| Alta o cambio | Mensaje de ejemplo |
| --- | --- |
| Preparar la empresa | “Instala Panky Prisma para esta empresa siguiendo la guía técnica y ayúdame a definir su estructura y accesos.” |
| Instalar para una persona | “Instala Panky Prisma con el ZIP de esta carpeta, verifica el paquete y acompáñame hasta que quede listo.” |
| Conocer el trabajo de una persona | “Soy Andrea, acabo de entrar a FP&A. Ayúdame a entender mi puesto, mi equipo y los asuntos en curso.” |
| Departamento | “Crea el departamento de Finanzas bajo Dirección y prepara su contexto.” |
| Puesto y persona | “Da de alta a Andrea en FP&A con su correo corporativo y revisa qué acceso necesita.” |
| Herramienta | “Conecta nuestro servicio de facturación y dime qué autorización necesita.” |
| Recurso | “Conecta la carpeta de presupuestos al equipo de Finanzas.” |
| Compartir acceso | “Quiero que este puesto pueda leer el tablero de gastos.” |
| Espacio restringido | “Crea un espacio para el cierre mensual y muéstrame quién podría verlo.” |
| Cambio de puesto | “Andrea pasa a Operaciones el próximo mes; revisemos qué cambia.” |
| Baja | “Da de baja a esta persona y comprueba que perdió el acceso.” |

También se pueden configurar roles, herramientas, excepciones y transferir la
responsabilidad de Founder. Esas acciones requieren la autoridad
correspondiente; Panky solo ofrece las que tu cuenta puede solicitar. La
desinstalación local de Panky es distinta de dar de baja a una persona en la
empresa.

## Novedades

- **0.2.44:** prepara el primer chat y los siguientes en Codex dentro de
  ChatGPT Desktop o en Claude Desktop, con el espacio de tu empresa cargado.
  Permite cambiar de aplicación conservando contexto y permisos. Mejora la
  elección de la versión firmada al instalar y la limpieza de sesiones de
  fondo propias al desinstalar en Windows. En macOS, el servicio aparece como
  «Prisma · Sincronización de contexto». Probada mediante UI en ACER con
  instalaciones frescas, chats nuevos, información real del Gateway, upgrade
  desde 0.2.40 y desinstalación desde ambos proveedores.

- **0.2.40:** mejora la sincronización durante consultas lentas y se recupera
  si Windows bloquea momentáneamente su archivo de salud. El diagnóstico ya
  no indica éxito cuando el sincronizador está detenido. Probada en Acer
  Windows con HQ real, actualización firmada, recuperación y permisos
  conservados; también pasó las pruebas nativas de macOS.

- **0.2.38:** las bajas revocan el acceso y limpian automáticamente los archivos
  de empresa, llaves y conexiones de esa copia. Si la computadora está
  desconectada o un archivo está ocupado, la limpieza se reintenta sin repetir
  el proceso. Conserva Personal al retirar a una persona y respeta las otras
  instalaciones. Probada en Mac y Windows y con el servicio real de HQ.

- **0.2.36:** mejora las altas de puestos y personas, conserva las cuentas ya
  registradas y permite que un puesto operativo supervise a otros cuando la
  empresa lo autoriza. Corrige obstáculos de instalación en Windows y retoma
  solicitudes ante interrupciones breves, sin duplicarlas. Validada en Windows
  con el Gateway real, sincronización en marcha y contexto accesible.

- **0.2.35:** las altas de puestos durante el POC ya no requieren aceptar a
  mano cada invitación de GitHub. El servicio acepta solo el repositorio y
  permiso aprobados por la empresa y comprueba el acceso antes de continuar.
  Las demás invitaciones permanecen intactas. Requiere la configuración
  correspondiente del servicio de la empresa; el usuario no necesita una
  cuenta de GitHub en su computadora.

- **0.2.34:** después de aprobar un alta, Panky espera a que quede activa antes
  de continuar con los puestos o personas que dependen de ella. Si la publicación
  tarda, conserva el avance para retomarlo sin repetir la solicitud ni pedirte
  pasos técnicos. Mantiene las comprobaciones de permisos de tu empresa.

- **0.2.33:** evita reinicios sin fin si desaparece la carpeta de una copia de
  Panky o falta un componente de sincronización. Limita los reintentos y permite
  recuperar esa copia sin afectar las demás. Probado con fallos, recuperación y
  limpieza en macOS y Windows.

- **0.2.31:** mejora la recuperación cuando Windows interrumpe el cierre
  de la sincronización durante una actualización. Permite reintentar sin
  dejar una carpeta incompleta que bloquee la versión nueva.
- **0.2.30:** el proyecto de Codex Desktop en Windows toma el nombre de tu
  asistente y tu empresa, por ejemplo «Nora - Empresa Ejemplo». También
  corrige la entrega de avisos para sincronizar los cambios de contexto.
- **0.2.29:** mejora la desinstalación. Si una app mantiene abierta la carpeta
  de Panky, espera a que la libere y termina la limpieza automáticamente.
  Confirma el resultado con un recibo y retira su propia carpeta temporal.
  Conserva tu acceso a la empresa y los demás Pankys de la computadora.
  Probado con un bloqueo real en Windows y con el paquete instalado en macOS.
- **0.2.28:** mejora el cierre de la sincronización en Windows. El kit firmado
  se probó desde cero en una laptop real: un inicio de sesión de Google,
  diagnóstico correcto, saludo automático y un segundo chat en Codex Desktop
  con acceso real a la información autorizada de la empresa.
- **0.2.27:** permite continuar un alta interrumpida cuando ya se descargó
  la estructura de la empresa, pero aún no se creó el contexto del usuario.
- **0.2.26:** recupera el cierre de un chat de verificación lento sin repetir
  las comprobaciones que ya terminaron correctamente.
- **0.2.25:** encuentra las herramientas de Windows sin depender de cómo
  se abrió el instalador y mejora el cierre del servicio de sincronización.
- **0.2.24:** mejora los reintentos al preparar la sincronización y su acceso inicial.
- **0.2.23:** permite retirar archivos de solo lectura al desinstalar esa copia de Panky.
- **0.2.22:** comprueba que una conversación nueva de Codex Desktop conserve
  el contexto y pueda consultar las herramientas autorizadas.

- **0.2.21:** puedes actualizar una instalación con anclaje ausente desde
  el canal firmado, sin volver a descargar el ZIP ni reinstalar. Panky conserva
  tu identidad y contexto y detiene la operación si la confianza no coincide.
  También completa las altas guiadas de departamentos, espacios, roles,
  puestos, personas y recursos conectados, según los permisos de tu cuenta.
  Se probó el ciclo de altas, retiros y revocación en una empresa real.
  [Guía de actualización y recuperación](docs/AGENT_UPGRADE.md).

- **0.2.20:** el paquete firmado permite reparar un anclaje de instalación
  ausente aunque la versión ya esté actualizada, conservando datos e identidad.
  Se probó la reparación sobre 0.2.19 y el upgrade posterior.

- **0.2.19:** corrige la selección de la instalación al abrir un chat desde otra
  carpeta. Distingue fallos del vínculo firmado y del perfil de Google sin
  relajar permisos. Se verificó guardar una guía completa y recuperarla por
  nombre desde otra sesión, además del upgrade firmado desde 0.2.18.

- **0.2.18:** Panky puede incorporar especialidades, como Finance, sin mezclar
  las conexiones ni los datos de distintas empresas. El implementador autorizado
  tiene un onboarding sencillo para preparar el piloto; los empleados siguen
  trabajando normalmente. Las experiencias permanecen en la empresa y las
  mejoras al producto requieren revisión. El flujo se probó de punta a punta,
  incluida la publicación privada y recuperación de experiencias en GitHub.

- **0.2.10:** las guías y los kits nuevos presentan Antigravity como la
  interfaz de Google para instalar y usar Panky.
- **0.2.9:** al terminar una instalación, el agente abre Panky en una nueva
  ventana de VS Code y comprueba el primer saludo en la interfaz de IA elegida.
- **0.2.8:** la empresa puede cambiar el nombre visible de Panky mediante una
  configuración firmada. También puede recuperarse una actualización con un
  kit nuevo cuando una versión instalada aún no conoce ese flujo.
- **0.2.7:** mejora la búsqueda de hechos relacionados entre fuentes que la
  persona ya puede leer, conservando la referencia a cada fuente.
- **0.2.6:** presenta respuestas con bloques enriquecidos de forma coherente
  entre las interfaces de IA compatibles.
- **0.2.5:** equilibra la recuperación de contexto y mejora la corrección de
  hechos publicados.

Las versiones firmadas para macOS y Windows aparecen en la sección
[Releases](https://github.com/Pancracio-Prisma/pancracio-prisma-releases/releases).
Un ZIP preparado para una empresa no debe instalarse en otra.
