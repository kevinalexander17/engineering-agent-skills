# Principios de la biblioteca

- **Una capacidad por paquete.** Delimita qué petición lo activa, qué entrega y cuándo debe dejar paso a otra capacidad. Comparte información mediante artefactos que se puedan revisar.
- **Portabilidad.** Usa rutas relativas al paquete. Incluye las referencias que necesita para operar sin el resto de la colección. Mantén reglas y datos de negocio en el proyecto consumidor.
- **Contexto bajo demanda.** El nombre y la descripción sirven para seleccionar el skill. El cuerpo explica las decisiones esenciales. Carga los ejemplos extensos solo cuando sean útiles.
- **Automatización proporcional.** Usa un script para trabajo repetible cuando evite errores o reduzca coste. Mide antes de incorporar herramientas o separar agentes.
- **Control de efectos.** Usa los permisos mínimos. Valida entradas antes de escribir y evita duplicar cambios al repetir una operación. Ante errores persistentes, informa del estado parcial y de cómo recuperarlo.
- **Evidencia.** Describe lo observado y los límites de la comprobación. Compara con una ejecución equivalente sin el skill antes de atribuirle una mejora.
- **Privacidad.** Usa ejemplos ficticios. Mantén datos personales, documentos corporativos y credenciales fuera de Git, las evaluaciones públicas y los servicios externos.
