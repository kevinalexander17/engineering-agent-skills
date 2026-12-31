# Reutilizar un skill en otro proyecto

[Codex busca skills](https://developers.openai.com/codex/skills/) en `.agents/skills/` desde el directorio de trabajo hasta la raíz del repositorio. Mantener la colección en una carpeta hermana no instala sus paquetes en el proyecto consumidor.

## Copia por proyecto

Selecciona una revisión conocida y revisa sus archivos y dependencias. El ejemplo utiliza `ui-ux-design`, todavía en evaluación. Desde la raíz de esta colección, indica en PowerShell la ruta de un proyecto de destino existente.

```powershell
$nombre = 'ui-ux-design'
$proyecto = 'C:\ruta\al\proyecto'
$origen = Join-Path '.agents\skills' $nombre
if (-not (Test-Path -LiteralPath "$origen\SKILL.md" -PathType Leaf)) {
    throw "Paquete no disponible: $nombre"
}
$raiz = (Resolve-Path -LiteralPath $proyecto -ErrorAction Stop).Path
$destino = Join-Path $raiz ".agents\skills\$nombre"
if (Test-Path -LiteralPath $destino) {
    throw "Revisa la copia existente antes de actualizarla: $destino"
}
New-Item -ItemType Directory -Force -Path (Split-Path -Parent $destino) -ErrorAction Stop | Out-Null
Copy-Item -LiteralPath $origen -Destination $destino -Recurse -ErrorAction Stop
```

Comprueba que la raíz del proyecto de destino contiene `.agents/skills/ui-ux-design/SKILL.md` con `references/` y `assets/` a su lado. Las especificaciones, evaluaciones, pruebas y el entorno Python de esta biblioteca se quedan en el origen. Para repetir la [prueba de portabilidad de ui-ux-design](../tests/scripts/ui-ux-design/README.md), ejecuta los comandos en la biblioteca.

Registra en el proyecto consumidor el nombre, el origen y la revisión copiada (`git rev-parse HEAD` en una colección con commits y sin cambios locales). Para actualizar, compara las diferencias y conserva las adaptaciones del consumidor. Revisa también los archivos retirados en la nueva versión.

## Verificar descubrimiento y activación

1. Abre Codex en el proyecto de destino. Comprueba que el selector muestra el nombre y la ruta esperados. Si no aparece, revisa el directorio de trabajo, el encabezado y posibles duplicados. Reinicia la sesión si es necesario.
2. Invoca el skill por nombre, por ejemplo `$ui-ux-design`, con una petición sintética. Verifica qué paquete leyó y qué entregó.
3. En sesiones nuevas prueba una petición pertinente sin nombrarlo y otra fuera de su alcance. Registra las observaciones según la [guía de evaluación](evaluation-strategy.md).

El resultado de la copia acredita la disponibilidad de los archivos. Confirma el descubrimiento en el entorno donde usarás el paquete.
