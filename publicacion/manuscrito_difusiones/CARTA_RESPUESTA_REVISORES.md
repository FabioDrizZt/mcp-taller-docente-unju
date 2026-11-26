# CARTA DE RESPUESTA A LOS REVISORES (VERSIÓN ANONIMIZADA PARA REVISIÓN A DOBLE CIEGO)

**Revista:** *DIFUSIONES*  
**Manuscrito:** *Integración de Agentes de Inteligencia Artificial y Protocolo MCP en la Evaluación Continua Universitaria: Arquitectura Técnica, Gobernanza Contextual y Requisitos de Seguridad*  
**Decisión editorial previa:** Necesita revisiones (fecha límite: 26 de noviembre de 2026)

---

## PRESENTACIÓN GENERAL

Estimado Comité Editorial y estimados/as Revisores/as A y B:

Agradecemos sinceramente el tiempo dedicado a la lectura crítica de nuestro manuscrito, la valoración positiva de la pertinencia de la problemática y de la centralidad otorgada a la supervisión docente activa (*Human-in-the-Loop*), así como las observaciones constructivas formuladas por ambos revisores. Sus sugerencias permitieron fortalecer sustancialmente la accesibilidad interdisciplinar del artículo, la transparencia metodológica del enfoque de Investigación Basada en el Diseño (DBR), la reproducibilidad técnica de las demostraciones y ensayos de seguridad, la delimitación precisa del alcance del evaluador automático, la documentación del catálogo de recursos educativos, la calibración de las conclusiones y la adecuación formal a las normas editoriales de *DIFUSIONES*.

A continuación se presenta la respuesta detallada punto por punto a cada observación, indicando los ajustes realizados y su ubicación exacta en la versión revisada del manuscrito.

---

## RESPUESTAS AL REVISOR/A A

### Observación A1: Claridad en la presentación de la propuesta tecnológica y ejemplo concreto para docentes de distintas disciplinas

**Síntesis del comentario:** Se sugirió revisar el resumen e incorporar en la introducción una explicación sencilla, acompañada de un ejemplo concreto, que facilite la comprensión del funcionamiento general del sistema y sus posibilidades para la evaluación formativa por parte de docentes universitarios no especializados en estas tecnologías.

**Acciones realizadas:**
- **Resumen y Abstract:** Se reformularon íntegramente para anteponer una explicación clara y accesible en términos educativos sobre qué hace el sistema (asistente controlado que lee entregas según la rúbrica de la cátedra y prepara borradores de retroalimentación con preguntas orientadoras sin resolver la tarea, preservando la revisión humana final), antes de sintetizar la arquitectura en tres capas y los instrumentos de transferencia.
- **Introducción (nueva subsección 1.1: *Funcionamiento general de la propuesta y ejemplo aplicado para docentes*):** Se incorporó una explicación libre de jerga innecesaria que describe la propuesta como un auxiliar técnico de lectura sujeto a reglas explícitas de cátedra, articulando sus tres elementos clave (manual en texto plano, conector estandarizado de solo lectura MCP y revisión docente HITL). Se incluyó además un ejemplo concreto paso a paso sobre una entrega práctica y se explicitaron las posibilidades de transferencia del mismo esquema hacia otras disciplinas universitarias (informes estructurados, estudios de caso, análisis de fuentes o protocolos de laboratorio).

### Observación A2: Caracterización de los participantes del taller de formación y condiciones de transferencia

**Síntesis del comentario:** Se sugirió incorporar una breve caracterización de los participantes del taller (disciplinas de procedencia y experiencia previa con estas tecnologías, si se disponía de dicha información) para contextualizar mejor las condiciones de transferencia.

**Acciones realizadas:**
- **Sección 2.2 (*Contexto, fases del estudio y caracterización contextual del taller*):** Se incorporó la caracterización general de los perfiles disciplinares y formativos convocados en el taller voluntario de diez horas reloj (manteniendo el anonimato doble ciego y el encuadre sin recolección de datos personales ni métricas de desempeño): por un lado, docentes y auxiliares de Ingeniería en Informática y tecnicaturas tecnológicas de una universidad privada; por otro, estudiantes avanzados y graduados de profesorado y licenciatura en informática educativa de una universidad nacional pública de la región.
- Se precisó con transparencia que, al haberse encuadrado el taller como instancia formativa y de transferencia en esta primera etapa y no como estudio empírico con datos de participantes, no se administró un diagnóstico previo estandarizado de experiencia en Git, consola o agentes de IA. Se explicó cómo esa heterogeneidad prevista motivó el diseño de una vía dual de transferencia (flujo en repositorio y aplicaciones web sin consola) como condición clave para su adopción en otras áreas disciplinares.

---

## RESPUESTAS AL REVISOR/A B

### Observación B1: Fundamentación metodológica (Secciones 2.1 y 2.2)

**Síntesis del comentario:** Se recomendó ampliar la descripción de los procedimientos del pilotaje exploratorio —explicitando unidades de análisis, criterios de identificación de incidencias y mecanismos de registro de modificaciones— e incorporar una síntesis de las iteraciones DBR (problemas detectados, decisiones de rediseño y verificaciones técnicas).

**Acciones realizadas:**
- **Sección 2.1 (*Diseño de investigación y procedimientos del pilotaje exploratorio*):** Se explicitaron de manera estructurada: (1) las **unidades de análisis** de esta primera etapa (exclusivamente los artefactos sociotécnicos y sus salidas técnicas en condiciones controladas, excluyendo datos o desempeños de personas); (2) los **cuatro criterios operativos de identificación de incidencias** (desviaciones pedagógicas/contextuales, fallos de infraestructura CI/CD, exposiciones de seguridad OWASP y fricciones instrumentales de transferencia); y (3) los **mecanismos de registro de modificaciones** (control de versiones distribuido en Git, memoria persistente `MEMORY.md`, especificaciones previas `SDD.md` y bitácora técnica de incidentes).
- **Nueva Tabla 1 (*Síntesis de ciclos iterativos desarrollados bajo el enfoque de Investigación Basada en el Diseño (DBR)*):** Se incorporó una matriz estructurada que sintetiza los cuatro ciclos iterativos ejecutados entre marzo y octubre de 2026 (gobernanza y especificaciones SDD; infraestructura CI/CD y evaluación de alternativas *GitHub-native* ante el retiro y desmantelamiento de GitHub Classroom; confinamiento MCP y seguridad; simplificación de transferencia), consignando problema detectado, decisión de rediseño y verificación técnica realizada.

### Observación B2: Documentación de las pruebas funcionales (Sección 3.1)

**Síntesis del comentario:** Se sugirió precisar el entorno de ejecución, el modelo utilizado, los parámetros relevantes y las condiciones de obtención del prediagnóstico, especificando además si se realizaron ejecuciones adicionales, cómo se valoró la consistencia y diferenciando una demostración funcional de una validación sistemática.

**Acciones realizadas:**
- **Sección 3.1 (*Demostración funcional de la arquitectura sobre material sintético*):** Se documentó explícitamente el entorno de ejecución (equipo local con cliente agéntico Antigravity IDE acoplado vía transporte `stdio` a servidor MCP local de sistema de archivos en modo solo lectura), los modelos utilizados durante las pruebas exploratorias (Claude 3.7 Sonnet y Gemini 2.5 Pro) y las condiciones de parametrización (parámetros de inferencia por defecto gestionados por el IDE, sin fijación manual de temperatura, *top-p* ni semilla aleatoria, reconociendo expresamente la naturaleza estocástica resultante).
- Se explicitó la diferencia rigurosa entre **demostración funcional** (*proof-of-concept*) y **validación sistemática**: se describieron las corridas exploratorias cualitativas ejecutadas durante los ciclos DBR y los cuatro criterios estructurales inspeccionados manualmente por el equipo diseñador, reconociendo abiertamente la ausencia de un protocolo cuantitativo de *k* corridas repetidas, tasas de error y concordancia interjueces, los cuales se asignan explícitamente a la segunda etapa experimental.

### Observación B3: Verificación de requisitos de seguridad (Sección 3.2, Tabla 2)

**Síntesis del comentario:** Se recomendó ampliar las condiciones de ensayo, los procedimientos ejecutados y las evidencias obtenidas en cada escenario OWASP, delimitando especialmente el alcance de la mitigación de inyección de instrucciones y el aislamiento de credenciales sin extrapolar resultados puntuales a garantías generales.

**Acciones realizadas:**
- **Sección 3.2 y Tabla 2 (anterior Tabla 1):** Se amplió la descripción del entorno sintético aislado de laboratorio, el uso de archivos señuelo (*canary files* `.env`), los procedimientos ejecutados por cada vector y las evidencias concretas observadas (error JSON-RPC, introspección `tools/list`, preservación del rol en el caso ensayado y exclusión del señuelo).
- Se diferenció explícitamente entre **controles deterministas** a nivel de servidor MCP (*path traversal* y herramientas exclusivas de lectura) y **mitigaciones probabilísticas** (inyección indirecta de instrucciones mediante `AGENTS.md`), señalando de modo expreso que superar un comentario adversarial simple no constituye una garantía general de inmunidad frente a ataques complejos u ofuscados y que la arquitectura requiere defensa en profundidad (solo lectura + HITL).
- En materia de aislamiento de credenciales, se aclaró explícitamente que `.gitignore` únicamente evita el versionado en Git y **no bloquea lecturas locales**, por lo que el resguardo efectivo depende de la separación física de secretos fuera de `allowedDirectories` y de filtros activos, sin equivaler a una auditoría exhaustiva del sistema anfitrión ni de los proveedores del LLM.
- **Actualización de la Figura 1:** Adicionalmente, se revisó y regeneró la Figura 1 (300 DPI) para asegurar plena coherencia con el modo de solo lectura (eliminando la mención anterior a ejecución de scripts/tests y JSON en las capas del diagrama y reemplazándola por acceso en solo lectura y borrador estructurado en Markdown).

### Observación B4: Alcance de la evaluación automatizada (Sección 3.3)

**Síntesis del comentario:** Se sugirió distinguir explícitamente entre verificación estructural de archivos y directorios, corrección automatizada de respuestas y evaluación de la calidad pedagógica de los artefactos producidos.

**Acciones realizadas:**
- **Sección 3.3 (*Automatización en GitHub Actions y delimitación del evaluador automático*):** Se desglosó de forma explícita la puntuación de `autograder_taller.py` en tres planos analíticos diferenciados:
  1. **Corrección automatizada de respuestas conceptuales (20/100 pts):** validación criptográfica SHA-256 con sal de nueve ítems correspondientes a las cuatro consignas cerradas del laboratorio web (se corrigió también la salida de consola de referencia de `4/4` a `9/9` para reflejar exactamente el código real).
  2. **Verificación puramente estructural de archivos y directorios (80/100 pts):** comprobación de existencia física en disco (`check_file_exists` y directorio `/bibliografia` no vacío), sin análisis semántico del contenido.
  3. **Evaluación de la calidad pedagógica (0 pts en el evaluador automático; instancia HITL):** se aclara de forma inequívoca que alcanzar 100/100 en GitHub Actions certifica dominio del cuestionario de fundamentos y completitud estructural del repositorio, mientras que la valoración pedagógica sustantiva de rúbricas y *skills* corresponde exclusivamente a la revisión humana docente.

### Observación B5: Recursos educativos y transferencia (Sección 3.4)

**Síntesis del comentario:** Se sugirió incorporar una tabla o anexo descriptivo que facilite la identificación de los recursos interactivos, sus objetivos didácticos, contenidos abordados y modalidades de acceso.

**Acciones realizadas:**
- **Sección 3.4 y nueva Tabla 3 (*Catálogo descriptivo de recursos educativos interactivos y materiales abiertos de transferencia*):** Se incorporó una tabla descriptiva completa que organiza el núcleo de 35 aplicaciones web autocontenidas de *Algoritmos y Programación* por bloques temáticos (`01`–`35`), junto con los módulos complementarios de *Estructuras de Datos* (4 simuladores), *Modelos y Simulación* (3 laboratorios), *Sistemas Operativos I y II* y el *Toolkit Docente / Portal Formativo*, especificando en cada caso recursos incluidos, contenidos abordados, objetivo didáctico principal y modalidad de acceso abierto.

### Observación B6: Discusión y conclusiones (Secciones 4 y 5)

**Síntesis del comentario:** Se recomendó revisar formulaciones conclusivas para mantener correspondencia entre la evidencia obtenida mediante pruebas técnicas exploratorias y el alcance de las afirmaciones sobre viabilidad, seguridad y consistencia.

**Acciones realizadas:**
- Se auditaron y calibraron todas las afirmaciones a lo largo de las Secciones 3, 4 y 5 (así como en el Resumen y Abstract), eliminando verbos absolutos (*demostró*, *confirmó*, *garantizar*, *blindaje explícito*) y sustituyéndolos por formulaciones epistémicamente ajustadas al carácter exploratorio y demostrativo del estudio (*viabilidad técnica preliminar*, *respaldan en el entorno ensayado*, *mitigación probabilística*, *hipótesis de diseño*).
- Se incorporaron en la Sección 4.4 (*Limitaciones*) las limitaciones específicas correspondientes al carácter demostrativo sin validación sistemática, al alcance acotado de los ensayos de seguridad y a la naturaleza estructural del evaluador automático del taller.

### Observación B7: Consideraciones éticas (Sección 6)

**Síntesis del comentario:** Se recomendó precisar si durante el pilotaje exploratorio se utilizaron exclusivamente materiales sintéticos o también producciones académicas reales, y detallar en este último caso los procedimientos de confidencialidad y resguardo adoptados.

**Acciones realizadas:**
- **Secciones 2.2 y 6 (*Consideraciones éticas*):** Se aclaró de manera explícita y coherente la distinción entre ambos ámbitos:
  - Las pruebas funcionales y de seguridad reportadas en las Secciones 3.1 y 3.2 emplearon **exclusivamente materiales sintéticos**.
  - Durante el pilotaje exploratorio en el aula (Fase 2, Sección 2.2), los artefactos se depuraron en la práctica docente ordinaria sobre producciones prácticas habituales de las asignaturas, pero **ninguna producción estudiantil real, identificador personal, calificación ni registro del taller fue recolectado, analizado ni reproducido en este artículo**.
  - Se detallaron los procedimientos de confidencialidad aplicados en dicha práctica ordinaria: operación local sobre copias de trabajo de código desprovistas de datos personales sensibles (DNI, correos o registros administrativos), ausencia de publicación de entregas estudiantiles en repositorios públicos o envío para entrenamiento de modelos de terceros, y supervisión y decisión exclusiva del docente a cargo (HITL). Asimismo, se ratificó que los ensayos empíricos futuros con datos de estudiantes y docentes requerirán aprobación previa del comité de ética institucional y consentimiento escrito.

### Observación B8: Aspectos editoriales y formales

**Síntesis del comentario:** Se recomendó verificar la extensión del resumen en español, la presentación de figuras y tablas y la adecuación general del documento a las normas de publicación de *DIFUSIONES*.

**Acciones realizadas:**
- **Extensión de Resumen y Abstract:** Se ajustó el Resumen en español a **284 palabras** (previamente excedía el límite con 309 palabras) y el Abstract en inglés a **263 palabras**, ambos estrictamente dentro del rango normativo de 250 a 300 palabras, y sincronizados en los metadatos OJS.
- **Presentación de figuras y tablas (APA 7ª edición y normas *DIFUSIONES*):** Se corrigió la alineación en todas las tablas (eliminando la alineación a la derecha heredada en columnas de texto), se resolvieron artefactos de formato en negrita/cursiva anidada y enlaces Markdown sin procesar, se normalizaron los anchos de columna al ancho útil de página A4 (15,0 cm), se agregaron menciones explícitas de `Fuente: Elaboración propia...` en todas las tablas y en la Figura 1, y se actualizó la Figura 1 en 300 DPI.
- **Formato y extensión global:** Se verificó el cumplimiento integral de las pautas de *DIFUSIONES* (A4, márgenes 2,5 / 3,0 cm, Times New Roman 12 pt, interlineado sencillo, títulos principales centrados en mayúscula y negrita, subtítulos alineados a la izquierda en tipo oración y negrita, correspondencia biunívoca entre citas y 16 referencias en APA 7ª edición, anonimización estricta de texto y propiedades internas del archivo Word, y extensión total estrictamente dentro del límite de 10 a 15 páginas para Artículos Técnicos).

---

## TABLA DE TRAZABILIDAD DE MODIFICACIONES

| Referencia | Eje de la observación | Sección(es) modificada(s) |
| :--- | :--- | :--- |
| Revisor/a A — Obs. 1 | Accesibilidad del resumen y explicación/ejemplo concreto para docentes | Resumen, Abstract, Sección 1.1 |
| Revisor/a A — Obs. 2 | Perfil disciplinar y experiencia previa del taller de transferencia | Sección 2.2 |
| Revisor/a B — Obs. 1 | Unidades de análisis, criterios de incidencias, registro y ciclos DBR | Sección 2.1, Tabla 1 |
| Revisor/a B — Obs. 2 | Entorno, modelos, parámetros y distinción demostración vs. validación | Sección 3.1 |
| Revisor/a B — Obs. 3 | Condiciones, procedimientos, evidencias y alcance de seguridad OWASP | Sección 3.2, Tabla 2, Figura 1 |
| Revisor/a B — Obs. 4 | Distinción corrección conceptual vs. verificación estructural vs. HITL | Sección 3.3 |
| Revisor/a B — Obs. 5 | Catálogo descriptivo de recursos educativos y modalidades de acceso | Sección 3.4, Tabla 3 |
| Revisor/a B — Obs. 6 | Calibración epistémica de discusión, limitaciones y conclusiones | Secciones 3, 4 y 5 |
| Revisor/a B — Obs. 7 | Materiales sintéticos vs. práctica curricular real y resguardo ético | Secciones 2.2 y 6 |
| Revisor/a B — Obs. 8 | Extensión de resúmenes (250–300 pal.), tablas/figuras y normas APA 7 | Todo el manuscrito y `.docx` |

Quedamos a entera disposición del Comité Editorial y de los/as revisores/as para cualquier aclaración adicional.

Atentamente,  
**Los autores** *(documento anonimizado para revisión a doble ciego)*
