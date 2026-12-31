# Brief de diseño · {vista, flujo o componente}

<!-- Elige uno de los dos formatos. Sustituye las indicaciones entre llaves y elimina las secciones que no apliquen. Conserva los identificadores del proyecto cuando existan. -->

## Formato puntual

**Elemento y alcance** · {Quién usa el elemento, qué intenta hacer y qué parte del diseño aprobado se conserva.}

**Decisión** · {Qué desencadena el cambio, qué ve la persona y qué acción puede realizar. Para un error, incluye el mensaje exacto y cómo se asocia al campo.}

**Recuperación y comprobación** · {Cómo continuar, qué datos se conservan y cómo comprobar que el problema se resolvió.}

## Formato de flujo

### Necesidad y alcance

- **Usuario y tarea** · {Quién necesita hacer qué y en qué contexto.}
- **Acción principal** · {Acción que debe destacar y señal visible de que se logró el objetivo.}
- **Alcance** · {Vistas y variantes solicitadas, límites del encargo y elementos que deben conservarse.}
- **Requisitos confirmados** · {Identificador o fuente y comportamiento acordado.}
- **Restricciones** · {Reglas, dispositivos, idioma, componentes, estilos o condiciones técnicas que afectan al diseño.}

### Propuesta visual y de interacción

- **Recorrido** · {Punto de entrada, pasos, destino y qué se conserva al volver o cancelar.}
- **Jerarquía** · {Qué se percibe primero, dónde está la acción principal y cómo se ordena el contenido secundario.}
- **Dirección visual** · {Qué estilos y componentes se reutilizan. Si falta una identidad definida, propone una dirección provisional y justifica cómo ayuda a la tarea.}
- **Adaptación y accesibilidad** · {Qué cambia con el espacio disponible y cómo se accede a las acciones mediante teclado, foco y etiquetas.}
- **Comprobación** · {Criterio de origen, decisión de diseño y resultado observable que permitiría verificarla.}

## Secciones opcionales para ambos formatos

### Supuestos y dudas

- **Supuesto reversible** · {Qué se propone provisionalmente, por qué y qué cambiaría si se descarta.}
- **Decisión pendiente** · {Pregunta concreta si hay conflicto sobre permisos, acción principal o resultado. Explica qué depende de la respuesta y qué parte común puede avanzar.}

### Estados de {vista o componente}

<!-- Conserva solo las filas aplicables. Para un único campo basta el formato puntual si ya cubre el estado solicitado. -->

| Estado | Desencadenante | Respuesta visible | Acción disponible | Continuación o recuperación |
| --- | --- | --- | --- | --- |
| Carga | {Operación iniciada} | {Señal de progreso} | {Acciones que siguen disponibles} | {Cómo finaliza la espera} |
| Resultados | {Operación completada con datos} | {Contenido y confirmación} | {Acción principal} | {Destino y contexto conservado al volver} |
| Vacío | {Operación válida sin coincidencias} | {Explicación del vacío} | {Ajustar consulta o filtros} | {Qué se conserva al cambiar la búsqueda} |
| Error | {Validación fallida o fallo de operación} | {Mensaje y vínculo con el elemento afectado} | {Corregir o reintentar} | {Datos conservados y señal de recuperación} |
