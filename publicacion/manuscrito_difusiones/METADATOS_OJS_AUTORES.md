# Metadatos del Manuscrito para Carga en Plataforma OJS (Revista DIFUSIONES — Versión Revisada)

> **Nota:** Según las directrices de DIFUSIONES, estos datos **NO** deben figurar en el documento Word (.docx) que se envía a revisión (para garantizar la evaluación a doble ciego). Deben mantenerse sincronizados únicamente en los campos de metadatos del sistema OJS.

---

### SECCIÓN DE ENVÍO EN OJS
- **Sección / Tipo de Contribución:** **Artículos Técnicos** (Extensión normativa: 10 a 15 páginas)

---

### TÍTULO Y RESUMEN (SINCRONIZADOS CON LA VERSIÓN REVISADA)

- **Título en Español:** Integración de Agentes de Inteligencia Artificial y Protocolo MCP en la Evaluación Continua Universitaria: Arquitectura Técnica, Gobernanza Contextual y Requisitos de Seguridad

- **Título en Inglés:** Integration of Artificial Intelligence Agents and the Model Context Protocol in Continuous University Assessment: Technical Architecture, Contextual Governance, and Security Requirements

- **Resumen (284 palabras — rango normativo: 250 a 300 palabras):**
  > La expansión de los Modelos de Lenguaje de Gran Escala (LLM) plantea desafíos relevantes para la evaluación formativa universitaria, especialmente cuando las cátedras numerosas dificultan ofrecer devoluciones oportunas y personalizadas. Este artículo técnico comunica los resultados de la primera etapa (diseño e implementación) de un proyecto en curso orientado a asistir la evaluación continua en asignaturas de programación; la evaluación empírica de su impacto corresponde a la etapa siguiente. En términos educativos, el sistema propuesto funciona como un asistente controlado que lee entregas prácticas según la rúbrica de la cátedra y prepara borradores de devolución con preguntas orientadoras —sin entregar soluciones resueltas—, preservando siempre la revisión y decisión final del docente (*Human-in-the-Loop*, HITL). Técnicamente, la arquitectura se estructura en tres capas: gobernanza contextual mediante archivos de texto plano (`AGENTS.md`, `MEMORY.md`, rúbricas analíticas y especificaciones de habilidades), interoperabilidad mediante un servidor local del Protocolo de Contexto de Modelo (*Model Context Protocol*, MCP) restringido a rutas permitidas en modo solo lectura, y supervisión humana activa. Bajo un enfoque de Investigación Basada en el Diseño (DBR), se documentan cuatro ciclos iterativos de refinamiento, una demostración funcional sobre material sintético y ensayos exploratorios de seguridad conforme a las recomendaciones de OWASP, diferenciando controles deterministas de mitigaciones probabilísticas. Asimismo, se describen los instrumentos de transferencia: un repositorio abierto con evaluador automático en Python e integración continua en GitHub Actions —delimitando su alcance estructural frente a la evaluación pedagógica—, un taller docente de diez horas reloj y un catálogo de 35 aplicaciones web interactivas autocontenidas junto con módulos afines. Las limitaciones derivan del carácter exploratorio y preliminar de las verificaciones técnicas; se concluye que la arquitectura conforma una base auditable cuya eficacia pedagógica deberá validarse empíricamente en la siguiente etapa.

- **Palabras Clave:** Evaluación formativa, Agentes de inteligencia artificial, Protocolo de contexto de modelo (MCP), Formación docente, Educación en ciencias de la computación.

- **Abstract (263 palabras — rango normativo: 250 a 300 palabras):**
  > The expansion of Large Language Models (LLMs) raises significant challenges for formative assessment in higher education, especially when large cohorts hinder timely and personalized feedback. This technical paper reports the first stage (design and implementation) of an ongoing project aimed at supporting continuous assessment in university programming courses; empirical evaluation of educational impact corresponds to the subsequent stage. From an educational standpoint, the proposed system operates as a governed assistant that inspects student submissions against course rubrics and drafts diagnostic feedback with guiding questions—without providing complete solutions—while keeping final review and pedagogical judgment under teacher control (Human-in-the-Loop, HITL). Technically, the architecture comprises three layers: contextual governance through plain-text files (`AGENTS.md`, `MEMORY.md`, analytical rubrics, and formal skill specifications), protocolized interoperability via a local Model Context Protocol (MCP) filesystem server restricted to allowed read-only directories, and active teacher supervision. Following a Design-Based Research (DBR) approach, the study documents four iterative refinement cycles, a functional demonstration on synthetic material, and exploratory security tests aligned with OWASP guidelines, explicitly distinguishing deterministic safeguards from probabilistic mitigations. It also details the transfer instruments developed: an open template repository with a Python autograder and GitHub Actions continuous integration workflow—clarifying its structural verification scope versus qualitative pedagogical evaluation—a ten-hour faculty training workshop, and a descriptive catalog of 35 self-contained interactive web applications plus complementary course modules. Main limitations stem from the exploratory and preliminary scope of technical checks. We conclude that the architecture provides a traceable and auditable technical foundation whose pedagogical effectiveness, scoring consistency, and learning impact will be empirically evaluated in the next project stage under formal ethical oversight.

- **Keywords:** Formative assessment, Artificial intelligence agents, Model Context Protocol (MCP), Teacher training, Computer science education.

---

### DATOS DE LOS AUTORES (Orden Oficial - Máximo 5 Autores)

> [!IMPORTANT]
> Correos institucionales y ORCID del autor de correspondencia ya cargados. Pendiente: ORCID de los cuatro coautores (recomendado por la revista, no obligatorio). Verificar que la forma del nombre coincida con la registrada en ORCID.

#### 1. Autor Principal y de Correspondencia
- **Nombre y Apellido:** Fabio Damián Argañaraz Azua
- **Correo Institucional:** fabiodamian.arganarazazua@ucse.edu.ar
- **País:** Argentina
- **Institución de Afiliación:** Universidad Católica de Santiago del Estero (UCSE) – Departamento Académico San Salvador (DASS)
- **ORCID:** https://orcid.org/0009-0004-7725-0152
- **Biografía Académica (máx. 150 palabras):**
  Ingeniero en Informática graduado con Medalla al Mejor Promedio por la Universidad Nacional de Jujuy (UNJu). Cuenta con más de ocho años de trayectoria en docencia universitaria de grado en ciencias de la computación, desempeñándose actualmente como profesor en asignaturas de programación y desarrollo de software en la Universidad Católica de Santiago del Estero (UCSE - DASS). Es Director del proyecto de investigación "Agentes de IA y Protocolo MCP para evaluación continua y autoevaluación en materias de Ingeniería en Informática" (Convocatoria DASS-UCSE 2025). Se especializa en tecnología educativa (EdTech), diseño de arquitecturas sociotécnicas, integración de agentes de inteligencia artificial en la didáctica de la programación y automatización de la evaluación continua.

#### 2. Coautora
- **Nombre y Apellido:** Gabriela Bejarano
- **Correo Institucional:** gabriela.bejarano@ucse.edu.ar
- **País:** Argentina
- **Institución de Afiliación:** Universidad Católica de Santiago del Estero (UCSE) – Departamento Académico San Salvador (DASS)
- **ORCID:** *(Completar con ORCID recomendado)*
- **Biografía Académica (máx. 150 palabras):**
  Especialista en gestión de proyectos ágiles, ingeniería de software y ciencia de datos. Cuenta con la prestigiosa acreditación de Educadora Internacional de Ingeniería (ING.PAED.IGIP) otorgada por la IGIP, y la certificación "Scrum Master Professional Certificate" (CertiProf), respaldando su amplia experiencia en la facilitación de equipos de desarrollo. Actualmente cursa la Maestría en Ciencia de Datos en la UCASAL. Combina su práctica profesional en la gestión pública con un fuerte perfil académico, siendo miembro activo del Gabinete de Investigación en Informática y Tecnología de la UCSE-DASS. Su enfoque garantiza la calidad metodológica, el rigor analítico y la correcta implementación de procesos en el desarrollo de software.

#### 3. Coautora (Estudiante Investigadora)
- **Nombre y Apellido:** Samara Zamar
- **Correo Institucional:** samarazamar@alumnos.ucse.edu.ar
- **País:** Argentina
- **Institución de Afiliación:** Universidad Católica de Santiago del Estero (UCSE) – Departamento Académico San Salvador (DASS)
- **ORCID:** *(Completar con ORCID)*
- **Biografía Académica (máx. 150 palabras):**
  Estudiante avanzada de la carrera de Ingeniería en Informática en la Universidad Católica de Santiago del Estero (UCSE - DASS). Becaria e investigadora en formación en el marco del proyecto DASS UCSE 2025, colaborando en el diseño y prueba de agentes de IA y entornos de evaluación continua.

#### 4. Coautor (Estudiante Investigador)
- **Nombre y Apellido:** Mariano Sumbaino
- **Correo Institucional:** marianoalfredo.sumbaino@alumnos.ucse.edu.ar
- **País:** Argentina
- **Institución de Afiliación:** Universidad Católica de Santiago del Estero (UCSE) – Departamento Académico San Salvador (DASS)
- **ORCID:** *(Completar con ORCID)*
- **Biografía Académica (máx. 150 palabras):**
  Estudiante avanzado de la carrera de Ingeniería en Informática en la Universidad Católica de Santiago del Estero (UCSE - DASS). Becario e investigador en formación en el proyecto DASS UCSE 2025, enfocado en el desarrollo de arquitecturas basadas en el Protocolo MCP y automatización con GitHub Actions.

#### 5. Coautor (Estudiante Investigador)
- **Nombre y Apellido:** Gino Grosso
- **Correo Institucional:** ginoangelogrosso@alumnos.ucse.edu.ar
- **País:** Argentina
- **Institución de Afiliación:** Universidad Católica de Santiago del Estero (UCSE) – Departamento Académico San Salvador (DASS)
- **ORCID:** *(Completar con ORCID)*
- **Biografía Académica (máx. 150 palabras):**
  Estudiante avanzado de la carrera de Ingeniería en Informática en la Universidad Católica de Santiago del Estero (UCSE - DASS). Becario e investigador en formación en el proyecto DASS UCSE 2025, participando en el desarrollo de simuladores interactivos web y análisis de telemetría educativa.

---

### DECLARACIÓN DE CONFLICTO DE INTERESES (Formato breve solicitado por la revista)

```text
Los autores declaran no tener conflictos de interés institucionales, profesionales, financieros ni personales en relación con este trabajo.
```

---

### INFORMACIÓN DE FINANCIAMIENTO INSTITUCIONAL (Para campos de metadatos OJS)

```text
Entidad Financiadora: Universidad Católica de Santiago del Estero (UCSE) – Departamento Académico San Salvador (DASS)

Convocatoria / Programa: Convocatoria DASS-UCSE 2025 – Concurso de Proyectos de Iniciación a la Investigación (Disposición del Consejo del DASS N.º 441-2025)

Resolución de adjudicación: Disposición N.º 691-2025 del Consejo del Departamento Académico San Salvador (22 de diciembre de 2025), Anexo 1, orden de mérito N.º 08

Período de ejecución: 22 de diciembre de 2025 al 22 de diciembre de 2026

Director del proyecto: Ing. Fabio Damián Argañaraz Azua

Proyecto: Agentes de IA y Protocolo MCP para evaluación continua y autoevaluación en materias de Ingeniería en Informática
```

---

### COMENTARIOS PARA EL EDITOR — REENVÍO DE VERSIÓN REVISADA (Para copiar directamente en OJS)

```text
Estimado Comité Editorial de la Revista DIFUSIONES:

Remitimos la versión revisada del manuscrito en la categoría de Artículo Técnico titulado "Integración de Agentes de Inteligencia Artificial y Protocolo MCP en la Evaluación Continua Universitaria: Arquitectura Técnica, Gobernanza Contextual y Requisitos de Seguridad", junto con la carta detallada de respuesta punto por punto a las observaciones de los/as Revisores/as A y B y la versión actualizada de la Figura 1 en alta resolución (300 DPI).

En atención a las devoluciones recibidas, se han incorporado mejoras sustanciales:

1. Accesibilidad y contexto educativo (Revisor/a A): se revisó el Resumen (ajustado a 284 palabras) y el Abstract (263 palabras), y se incorporó la subsección 1.1 con una explicación accesible y un ejemplo concreto del flujo formativo y su transferibilidad interdisciplinar.
2. Caracterización contextual del taller (Revisor/a A): se caracterizaron los perfiles disciplinares convocados (docentes de Ingeniería en Informática/tecnicaturas y estudiantes avanzados/graduados de formación docente en informática educativa), explicitando la ausencia de diagnóstico previo estandarizado y el encuadre sin datos empíricos de participantes.
3. Rigor metodológico DBR (Revisor/a B): se explicitaron unidades de análisis, criterios de identificación de incidencias y mecanismos de registro (Git, MEMORY.md, SDD.md), añadiendo la Tabla 1 con los cuatro ciclos iterativos DBR.
4. Reproducibilidad de pruebas funcionales y seguridad OWASP (Revisor/a B): se precisaron entorno, modelos, parámetros por defecto y la distinción entre demostración funcional y validación sistemática (Sección 3.1); se ampliaron condiciones, procedimientos, evidencias y límites de los ensayos OWASP diferenciando controles deterministas de mitigaciones probabilísticas (Sección 3.2, Tabla 2 y Figura 1 actualizada).
5. Alcance del autograder y catálogo de recursos (Revisor/a B): se distinguió explícitamente entre corrección conceptual (20 pts), verificación estructural (80 pts) y evaluación pedagógica HITL (Sección 3.3), y se incorporó la Tabla 3 con el catálogo descriptivo de las 35 aplicaciones web interactivas, módulos complementarios y modalidades de acceso (Sección 3.4).
6. Calibración de conclusiones, consideraciones éticas y normas editoriales (Revisor/a B): se moderaron las formulaciones conclusivas en consonancia con el carácter exploratorio, se precisó la distinción entre materiales sintéticos y resguardo en la práctica curricular ordinaria (Sección 6), y se verificó la adecuación completa a APA 7ª edición, extensión reglamentaria (15 páginas), formatos de tablas/figuras y anonimización doble ciego.

Ratificamos la originalidad del trabajo, la ausencia de conflictos de interés, la declaración actualizada sobre uso de IA y los datos de financiamiento institucional (Convocatoria DASS-UCSE 2025, Disposición N.º 691-2025) consignados en los metadatos de la plataforma OJS.

Agradecemos nuevamente la rigurosa evaluación y quedamos a su entera disposición.
```

---

### LISTA DE CONTROL PREVIA AL REENVÍO EN OJS (CHECKLIST)

- [x] **Sección en OJS:** Artículos Técnicos (extensión estrictamente verificada dentro de 10 a 15 páginas en Microsoft Word).
- [x] **Archivo principal (.docx):** `Articulo_Tecnico_Anonimizado.docx` anonimizado exhaustivamente (sin nombres, afiliaciones ni metadatos internos identificatorios; Times New Roman 12 pt, A4, márgenes 2,5 / 3,0 cm, interlineado sencillo).
- [x] **Carta de respuesta a revisores:** `CARTA_RESPUESTA_REVISORES.docx` anonimizada con trazabilidad punto por punto (Revisor/a A y Revisor/a B).
- [x] **Resumen y Abstract:** Cumplen estrictamente con el rango de 250 a 300 palabras (Resumen: 284 palabras; Abstract: 263 palabras) y están sincronizados entre manuscrito y metadatos OJS.
- [x] **Tablas y Figuras (APA 7ª edición):** 3 tablas (Tabla 1: Ciclos DBR; Tabla 2: Seguridad OWASP; Tabla 3: Catálogo de recursos interactivos) con anchos fijos, alineación izquierda y mención explícita de fuente; 1 figura (Figura 1 actualizada en 300 DPI, 1800 × 1260 px, incrustada a 12,4 cm con texto alternativo y adjunta como PNG independiente).
- [x] **Referencias APA 7ª edición:** 16 referencias verificadas con correspondencia biunívoca 100 % respecto de las citas en el texto.
- [x] **Declaraciones obligatorias:** Financiamiento anonimizado, Declaración sobre uso de IA en formato oficial y Consideraciones éticas precisando materiales sintéticos vs. práctica curricular ordinaria.
