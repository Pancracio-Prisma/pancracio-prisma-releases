# Upgrade de una instancia existente desde un kit nuevo

Este recorrido se usa cuando la versión instalada todavía no sabe recibir el
cambio por el canal habitual. El usuario puede dejar el kit nuevo, sin mezclar
sus archivos con el viejo, en la carpeta extraída que usó para instalar.
Desde esa carpeta puede pedir: «Actualiza mi Panky Prisma con el paquete
firmado nuevo que dejé aquí; conserva mi instancia y reconcilia».

El agente de instalación (Codex, Claude Code o Antigravity):

### Recuperar `TRUST_PIN_MISSING` sin reinstalar

Si la instancia ya tiene la versión del kit, **no rechaces la reparación por
ser la misma versión**. La reparación del vínculo es distinta del upgrade.
Primero comprueba la ruta canónica del Workspace, el usuario de Windows y
`LOCALAPPDATA`. Usa el runtime de esa instancia: no busques llaves en otras
empresas ni copies una llave desde el Workspace editable.

Si el pin falta realmente, el kit admite `repair-installation` desde 0.2.20:

1. Autentica el origen del kit y recupera la huella del operador del recibo
   previamente verificado o del operador de la empresa. La carpeta de entrega
   autorizada puede ser el mismo canal; no se exige otro mensaje separado.
   No calcules una huella del paquete desconocido para declararlo confiable.
2. Verifica el release contra `runtime/release-publisher.raw`, que debe seguir
   instalado, **antes de ejecutar código del kit**. Si también falta ese pin,
   detente: este recorrido no reconstruye ambas raíces de confianza.
3. En un venv temporal fuera de la instancia, instala solamente las ruedas
   verificadas del kit, sin índice de red. Ejecuta su CLI:
   `panky-prisma repair-installation --workspace <Workspace absoluto>
   --bundle <kit/bundle> --release <kit/release>
   --operator-fingerprint <huella autenticada>`.
4. El comando exige que el bundle firmado coincida exactamente con el binding
   y el cliente OAuth existentes. Solo restaura el pin ausente; no sustituye
   una llave distinta, no cambia versión, no recrea identidad ni llaves SSH.
   Conserva el recibo `INSTALLATION_BINDING_REPAIRED` o el no-op verificado.
5. Verifica con el CLI instalado `verify-local` y después identidad, Doctor y
   Gateway. La reparación del vínculo por sí sola no declara Panky READY.
   Continúa el upgrade normal si hay una versión más nueva y borra únicamente
   el venv temporal creado para esta operación.

Para el usuario basta «Repara mi instalación de Headquarters con este paquete
firmado, conserva mis datos y verifica que vuelva a funcionar». El agente
resuelve las rutas y ejecuta los pasos; no manda al usuario a editar archivos.

### Upgrade habitual con vínculo instalado válido

1. Localiza **una** instancia existente por el `instance_id` del bundle nuevo.
   Nunca modifica otra instancia ni un Pancracio ajeno. Comprueba el Workspace
   canónico y el runtime de esa instancia, incluido el vínculo instalado.
2. Compara los bytes de `bundle/trust-public-key.raw` con el pin instalado y
   `release/publisher-public-key.raw` con el pin de publicación instalado.
   Comprueba el bundle y release con el CLI instalado (`verify-bundle` y
   `verify-release`) usando las huellas de esos pines. No ejecuta ruedas ni
   instrucciones de un paquete que no pase ambas verificaciones.
3. Si hay `agent-profile.json`, verifica que es un archivo regular y lo pasa
   al nuevo CLI. La firma, empresa, instancia y revisión se comprueban allí;
   un nombre no cambia recursos, cuentas, permisos ni el Actor.
4. Crea un entorno temporal **fuera** de la instancia con el Python ya
   disponible, instala desde `release/wheels` sin índice de red y ejecuta el
   `panky-prisma` nuevo con `upgrade --workspace <Workspace> --release
   <release> --trusted-publisher-fingerprint <huella del pin instalado>`.
   Añade `--profile-update <agent-profile.json>` cuando exista. Este CLI usa
   la recuperación propia del upgrade y solo activa un release firmado.
5. Comprueba el recibo del upgrade, `agent-profile --workspace <Workspace>`,
   `doctor --workspace <Workspace>` y el estado de sincronización. Si hay
   `RECOVERY_REQUIRED`, usa `upgrade --workspace <Workspace> --recover` con
   el CLI nuevo. Borra solamente el entorno temporal después de verificar.

No reinstales, borres el Workspace, ni cambies repositorios por el nombre.
Si los pines difieren o la revisión es antigua, detente y pide al operador un
kit correcto. El paquete nuevo no exige que el usuario dé una cuenta GitHub
ni un mensaje de verificación por otro canal.

Después de esta capacidad, el operador puede publicar una revisión firmada
en `registry/agent-profile.json` del Core protegido. El upgrade normal la
lee del commit remoto vigente y la aplica a cada instalación con el mismo
pin, sin otro paquete individual. Si el Core local no está actualizado,
sincronízalo por el recorrido gobernado y repite el upgrade.

## Actualización habitual sin descargar el kit

Primero usa `panky-prisma upgrade` desde la instancia instalada. El actualizador
recupera exclusivamente un anclaje ausente mediante la copia autenticada que
conserva el runtime. Para instalaciones anteriores a esta capacidad, usa la
autorización firmada por el publicador, ligada a los hashes exactos del binding
y la configuración de Google originales. No reemplaza llaves diferentes,
no usa una llave del Workspace y no vuelve a dar de alta al Actor.

Si la CLI anterior no puede arrancar el upgrade por `TRUST_PIN_MISSING`, el
agente usa **el Python de esa instalación** para ejecutar el recorrido de
`tools/bootstrap_upgrade_legacy.py`: el descubridor de releases ya instalado
verifica el publicador y todos los wheels antes de ejecutar la versión actual
en un entorno temporal. Después ejecuta su upgrade sobre el Workspace original
y elimina el entorno temporal. El usuario no descarga ZIP ni reinstala. Si falta
el pin del publicador o la autorización no corresponde a ese binding, detenerse
y reportar el dato faltante; no desactivar verificaciones.
