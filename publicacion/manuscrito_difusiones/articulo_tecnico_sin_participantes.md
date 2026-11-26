# INTEGRACIÓN DE AGENTES DE INTELIGENCIA ARTIFICIAL Y PROTOCOLO MCP EN LA EVALUACIÓN CONTINUA UNIVERSITARIA: ARQUITECTURA TÉCNICA, GOBERNANZA CONTEXTUAL Y REQUISITOS DE SEGURIDAD

# *INTEGRATION OF ARTIFICIAL INTELLIGENCE AGENTS AND THE MODEL CONTEXT PROTOCOL IN CONTINUOUS UNIVERSITY ASSESSMENT: TECHNICAL ARCHITECTURE, CONTEXTUAL GOVERNANCE, AND SECURITY REQUIREMENTS*

---

## RESUMEN

La expansión de los Modelos de Lenguaje de Gran Escala (LLM) plantea desafíos relevantes para la evaluación formativa universitaria, especialmente cuando las cátedras numerosas dificultan ofrecer devoluciones oportunas y personalizadas. Este artículo técnico comunica los resultados de la primera etapa (diseño e implementación) de un proyecto en curso orientado a asistir la evaluación continua en asignaturas de programación; la evaluación empírica de su impacto corresponde a la etapa siguiente. En términos educativos, el sistema propuesto funciona como un asistente controlado que lee entregas prácticas según la rúbrica de la cátedra y prepara borradores de devolución con preguntas orientadoras —sin entregar soluciones resueltas—, preservando siempre la revisión y decisión final del docente (*Human-in-the-Loop*, HITL). Técnicamente, la arquitectura se estructura en tres capas: gobernanza contextual mediante archivos de texto plano (`AGENTS.md`, `MEMORY.md`, rúbricas analíticas y especificaciones de habilidades), interoperabilidad mediante un servidor local del Protocolo de Contexto de Modelo (*Model Context Protocol*, MCP) restringido a rutas permitidas en modo solo lectura, y supervisión humana activa. Bajo un enfoque de Investigación Basada en el Diseño (DBR), se documentan cuatro ciclos iterativos de refinamiento, una demostración funcional sobre material sintético y ensayos exploratorios de seguridad conforme a las recomendaciones de OWASP, diferenciando controles deterministas de mitigaciones probabilísticas. Asimismo, se describen los instrumentos de transferencia: un repositorio abierto con evaluador automático en Python e integración continua en GitHub Actions —delimitando su alcance estructural frente a la evaluación pedagógica—, un taller docente de diez horas reloj y un catálogo de 35 aplicaciones web interactivas autocontenidas junto con módulos afines. Las limitaciones derivan del carácter exploratorio y preliminar de las verificaciones técnicas; se concluye que la arquitectura conforma una base auditable cuya eficacia pedagógica deberá validarse empíricamente en la siguiente etapa.

**Palabras clave:** Evaluación formativa, Agentes de inteligencia artificial, Protocolo de contexto de modelo (MCP), Formación docente, Educación en ciencias de la computación.

---

## ABSTRACT

The expansion of Large Language Models (LLMs) raises significant challenges for formative assessment in higher education, especially when large cohorts hinder timely and personalized feedback. This technical paper reports the first stage (design and implementation) of an ongoing project aimed at supporting continuous assessment in university programming courses; empirical evaluation of educational impact corresponds to the subsequent stage. From an educational standpoint, the proposed system operates as a governed assistant that inspects student submissions against course rubrics and drafts diagnostic feedback with guiding questions—without providing complete solutions—while keeping final review and pedagogical judgment under teacher control (Human-in-the-Loop, HITL). Technically, the architecture comprises three layers: contextual governance through plain-text files (`AGENTS.md`, `MEMORY.md`, analytical rubrics, and formal skill specifications), protocolized interoperability via a local Model Context Protocol (MCP) filesystem server restricted to allowed read-only directories, and active teacher supervision. Following a Design-Based Research (DBR) approach, the study documents four iterative refinement cycles, a functional demonstration on synthetic material, and exploratory security tests aligned with OWASP guidelines, explicitly distinguishing deterministic safeguards from probabilistic mitigations. It also details the transfer instruments developed: an open template repository with a Python autograder and GitHub Actions continuous integration workflow—clarifying its structural verification scope versus qualitative pedagogical evaluation—a ten-hour faculty training workshop, and a descriptive catalog of 35 self-contained interactive web applications plus complementary course modules. Main limitations stem from the exploratory and preliminary scope of technical checks. We conclude that the architecture provides a traceable and auditable technical foundation whose pedagogical effectiveness, scoring consistency, and learning impact will be empirically evaluated in the next project stage under formal ethical oversight.

**Keywords:** Formative assessment, Artificial intelligence agents, Model Context Protocol (MCP), Teacher training, Computer science education.

---

## 1. INTRODUCCIÓN

La masificación de los Modelos de Lenguaje de Gran Escala (LLM, por sus siglas en inglés) ha producido cambios sustanciales en la educación superior, con repercusiones inmediatas en las carreras de Ciencias de la Computación e Ingeniería en Informática (Becker et al., 2023; Denny et al., 2024). La capacidad demostrada por estos modelos para generar código funcional, resolver problemas algorítmicos introductorios y explicar errores ha tensionado los esquemas tradicionales de evaluación sumativa basados en entregas asincrónicas sin seguimiento del proceso (Finnie-Ansley et al., 2022).

Frente a este escenario, predominan dos respuestas institucionales con limitaciones. Por un lado, enfoques restrictivos buscan prohibir herramientas generativas o retornar exclusivamente a exámenes manuscritos presenciales, medidas difíciles de sostener que distancian la formación de la práctica profesional contemporánea (Denny et al., 2024). Por otro lado, la adopción informal mediante interfaces de chat comercial (*prompts zero-shot*) introduce riesgos de afirmaciones inexactas (alucinaciones), criterios evaluativos inestables, escasa trazabilidad y delegación no supervisada del juicio pedagógico (Lau & Guo, 2023).

En la didáctica universitaria, la evaluación formativa continua persigue ofrecer retroalimentación (*feedback*) oportuna, específica y orientadora que fortalezca la autorregulación del aprendizaje (Black & Wiliam, 1998; Nicol & Macfarlane-Dick, 2006; Shute, 2008). Sin embargo, en cursos numerosos la revisión individual y detallada de cada entrega demanda un esfuerzo docente difícil de sostener.

### 1.1. Funcionamiento general de la propuesta y ejemplo aplicado para docentes

Para facilitar la comprensión de esta propuesta desde cualquier disciplina universitaria, conviene describir primero qué hace el sistema antes de detallar su ingeniería. A diferencia de un chat genérico donde el profesor copia y pega manualmente cada entrega y repite instrucciones en cada consulta, la arquitectura propuesta funciona de manera análoga a incorporar un **auxiliar técnico de lectura** sujeto a reglas explícitas de cátedra. Su operación articula tres elementos:

1. **Manual de reglas y criterios en texto plano:** El docente define en archivos sencillos qué puede y qué no puede hacer el asistente (por ejemplo, responder con tono formativo, basarse únicamente en la rúbrica oficial y jamás entregar la tarea resuelta).
2. **Conector estandarizado de lectura (protocolo MCP):** El Protocolo de Contexto de Modelo (*Model Context Protocol*, MCP) es un estándar abierto (Anthropic, 2024) que actúa como un conector controlado —comparable a un puerto universal con permisos restringidos— para que el agente de inteligencia artificial lea únicamente la carpeta autorizada de entregas y la rúbrica, sin acceder a otros archivos del equipo ni modificar documentos.
3. **Revisión y decisión docente (*Human-in-the-Loop*, HITL):** El agente nunca califica de forma definitiva ni se comunica directamente con el estudiantado; produce únicamente un borrador estructurado que el profesor verifica, ajusta y decide aprobar antes de emitir la devolución.

Un ejemplo concreto ilustra su potencial formativo. Supóngase que, en una materia inicial de programación, un estudiante entrega un ejercicio para calcular el promedio de calificaciones que presenta dos errores conceptuales frecuentes (recorrer un elemento fuera de los límites del arreglo y no devolver el resultado modificado). En lugar de transcribir el archivo en un chatbot, el docente activa el asistente sobre la carpeta de trabajo; el agente lee el archivo mediante MCP, contrasta cada parte contra la rúbrica de la cátedra y redacta un borrador que señala la línea exacta de cada error junto con preguntas reflexivas (por ejemplo, cuántas iteraciones ejecuta el ciclo con la condición escrita), sin escribir el código corregido. El docente valida en pocos segundos si el señalamiento es correcto, modula el tono y envía la retroalimentación formativa para que el estudiante revise su producción. Aunque este artículo instancia la propuesta en programación, el mismo esquema basado en rúbricas explícitas, lectura controlada de archivos y preguntas orientadoras supervisadas resulta potencialmente transferible a otras disciplinas universitarias que evalúan informes estructurados, estudios de caso, análisis de fuentes o protocolos de laboratorio.

El estándar MCP por sí solo no asegura pertinencia didáctica ni seguridad operativa: requiere combinarse con principios de Desarrollo Guiado por Especificaciones (*Spec-Driven Development*, SDD) y supervisión docente activa. Este trabajo presenta los resultados de la primera etapa (diseño e implementación) de un proyecto de iniciación a la investigación en curso sobre evaluación continua asistida por agentes de IA y MCP en dos asignaturas universitarias (*Algoritmos y Programación* y *Programación II*); la evaluación empírica de su eficacia pedagógica corresponde a la etapa siguiente. El objetivo general es **presentar el diseño y la implementación de la arquitectura sociotécnica, documentar sus ciclos iterativos y requisitos de seguridad operativa, delimitar el alcance de sus verificaciones automatizadas y catalogar los recursos desarrollados para su transferencia docente**. Se formularon tres preguntas rectoras:

- **PI1:** ¿Qué componentes técnicos y pedagógicos requiere una arquitectura basada en MCP para estructurar un proceso auditable de evaluación continua asistida por agentes?
- **PI2:** ¿Qué requisitos de seguridad y gobernanza debe satisfacer la configuración local de MCP y qué alcances presentan las salvaguardas implementadas?
- **PI3:** ¿Qué recursos e instrumentos de transferencia se diseñaron para facilitar la apropiación docente y qué consideraciones de diseño derivan de la literatura?

---

## 2. MÉTODOS

### 2.1. Diseño de investigación y procedimientos del pilotaje exploratorio

El estudio adoptó un enfoque de **Investigación Basada en el Diseño** (*Design-Based Research*, DBR) (Wang & Hannafin, 2005), de carácter descriptivo y orientado a la ingeniería de artefactos educativos. Este marco resulta adecuado porque articula ciclos iterativos de diseño, prueba en contexto, detección de incidencias, rediseño y verificación técnica.

Para garantizar transparencia metodológica respecto del pilotaje exploratorio desarrollado en esta primera etapa, se precisan tres definiciones operativas:

- **Unidades de análisis:** Estuvieron constituidas exclusivamente por los **artefactos sociotécnicos** desarrollados y sus salidas técnicas en condiciones controladas: (a) archivos declarativos de gobernanza (`AGENTS.md`, `MEMORY.md`, rúbricas analíticas en Markdown y especificaciones de habilidades con contratos `SDD.md`), (b) configuración y permisos del servidor MCP de sistema de archivos, (c) scripts y flujos de integración continua (`autograder_taller.py` y workflows YAML en GitHub Actions) y (d) borradores de prediagnóstico producidos sobre casos sintéticos. No constituyeron unidades de análisis las calificaciones, conductas ni producciones individuales de estudiantes o asistentes.
- **Criterios de identificación de incidencias:** El equipo diseñador clasificó incidencias según cuatro criterios operativos: (1) *desviaciones pedagógicas o contextuales* en las salidas del agente (provisión de código resuelto, omisión de citas de evidencia, aplicación de contenidos no cursados o pérdida de formato); (2) *fallos de infraestructura CI/CD* (agotamiento de cuotas de cómputo, ausencia de disparo automático de *issues* formativas, discontinuación de servicios externos o excepciones del evaluador ante entregas incompletas); (3) *exposiciones de seguridad* frente a las recomendaciones de OWASP (2025); y (4) *barreras instrumentales de transferencia* asociadas al uso de la consola y del control de versiones.
- **Mecanismos de registro de modificaciones:** Todas las iteraciones sobre directivas, rúbricas, plantillas, flujos YAML y scripts se trazaron mediante control de versiones distribuido (**Git**), complementado con un archivo persistente de memoria técnica del proyecto (`MEMORY.md`), contratos de especificación previa (`SDD.md`) y una bitácora interna de incidentes y decisiones arquitectónicas.

La Tabla 1 sintetiza los cuatro ciclos iterativos DBR ejecutados durante el desarrollo y ajuste de los artefactos.

**Tabla 1**  
*Síntesis de ciclos iterativos desarrollados bajo el enfoque de Investigación Basada en el Diseño (DBR)*

| Ciclo DBR y período | Problema o incidencia detectada | Decisión de rediseño aplicada | Verificación técnica realizada |
| :--- | :--- | :--- | :--- |
| **Ciclo 1: Gobernanza y especificaciones** (mar.–may. 2026) | Los *prompts* simples producían formatos dispares, poca reproducibilidad y riesgo de entregar soluciones completas o temas no cursados. | Adopción de contratos previos (`SDD.md`) y separación explícita en `AGENTS.md`, `MEMORY.md`, `rubrica.md` y *skills* con frontmatter YAML y veto a código resuelto. | Revisión estructural sobre casos sintéticos comprobando cita de línea, apego a rúbrica y preguntas socráticas sin solución directa. |
| **Ciclo 2: Infraestructura CI/CD y resiliencia** (jun.–ago. 2026) | Agotamiento de minutos gratuitos de GitHub Actions en repositorios privados; fallas de disparo de *issues* formativas; retiro y desmantelamiento de GitHub Classroom el 28 de agosto de 2026. | Uso de plantillas y repositorios públicos para prácticas (privados solo en exámenes); workflow idempotente `setup-issues.yml` en el primer `push`; evaluación de alternativas *GitHub-native*, entre ellas ClassMoji (Traore & Tregubov, 2026). | Comprobación de idempotencia ante múltiples *push* (sin duplicar *issues*), ejecución continua sin bloqueo por cuota y compatibilidad intacta de flujos YAML. |
| **Ciclo 3: Confinamiento MCP y seguridad** (ago.–sep. 2026) | Riesgo de acceso fuera del directorio de trabajo, privilegios excesivos de escritura/terminal e inyección indirecta en comentarios de código. | Confinamiento del servidor MCP *Filesystem* a lista blanca (`allowedDirectories`), revocación de herramientas de escritura/shell (solo lectura), separación física de secretos y reglas en `AGENTS.md`. | Ejecución controlada de cuatro escenarios sintéticos alineados con OWASP (2025) con archivos señuelo (Sección 3.2). |
| **Ciclo 4: Simplificación de transferencia** (sep.–oct. 2026) | Alta fricción instrumental prevista con Git/consola para perfiles heterogéneos y necesidad de retroalimentación ante errores en el evaluador del taller. | Incorporación de mensajes formativos en `autograder_taller.py` y `rubric_taller.json`, simplificación de plantillas y consolidación de la colección web HTML/CSS/JS sin dependencias. | Ejecución local y en GitHub Actions ante entregas completas e incompletas (puntaje determinista 0–100 sin excepciones) y prueba directa de las aplicaciones en navegador. |

*Nota.* Fuente: Elaboración propia a partir del historial de control de versiones Git y la bitácora técnica de incidentes del proyecto.

La evaluación empírica de la concordancia interjueces con evaluadores humanos independientes, la medición controlada de tiempos de corrección y el análisis del impacto en el aprendizaje conforman el núcleo de la segunda etapa del proyecto.

### 2.2. Contexto, fases del estudio y caracterización contextual del taller

El trabajo se desarrolló durante 2026 en el marco de un proyecto de investigación acreditado institucionalmente (cuya afiliación se omite para preservar la revisión a doble ciego), estructurado en tres fases sucesivas:

- **Fase 1: Diseño de la arquitectura y artefactos (marzo–mayo de 2026):** Definición del esquema de tres capas, formalización de directivas (`AGENTS.md`, `MEMORY.md`), matrices analíticas y especificaciones de habilidades docentes.
- **Fase 2: Pilotaje curricular exploratorio (junio–agosto de 2026):** Ajuste operativo de la infraestructura en el desarrollo ordinario de dos asignaturas de Ingeniería en Informática de una universidad privada: *Programación II* (3.° año: desarrollo web con HTML semántico, CSS, JavaScript y React) y *Algoritmos y Programación* (1.° año: modularización algorítmica y arreglos en C++). En la práctica docente habitual se ensayó la elaboración de borradores técnicos de prediagnóstico (análisis preliminares sin valor calificatorio hasta su validación docente) y el funcionamiento de plantillas y flujos CI/CD, adaptando además recursos complementarios en estructuras de datos, simulación y sistemas operativos. Ninguna producción estudiantil real fue incorporada como dato de análisis en este artículo; las verificaciones reportadas en la Sección 3 se realizaron exclusivamente sobre materiales sintéticos.
- **Fase 3: Diseño y ejecución del taller de transferencia (octubre de 2026):** Diseño y dictado de un taller voluntario de diez horas reloj (modalidad presencial/sincrónica) para compartir la arquitectura, el repositorio plantilla y la colección de recursos web interactivos. Con el fin de contextualizar las condiciones de transferencia, se precisa que la convocatoria abierta reunió dos perfiles disciplinares y formativos diferenciados: por un lado, docentes y auxiliares de cátedras universitarias de Ingeniería en Informática y tecnicaturas tecnológicas de una institución privada; por otro, estudiantes avanzados y graduados de carreras de formación docente en informática educativa (profesorado y licenciatura) de una universidad nacional pública de la misma región. Debido a que en esta primera etapa el taller se encuadró como instancia formativa y de transferencia —y no como estudio empírico con recolección sistemática de datos personales o de desempeño—, no se aplicó un instrumento diagnóstico previo estandarizado sobre experiencia en Git, consola o agentes de IA. No obstante, la convivencia prevista entre perfiles de ingeniería de software y perfiles orientados a la didáctica y la tecnología educativa evidenció la necesidad de ofrecer dos vías de adopción (una técnica basada en repositorios y otra visual desacoplada de la terminal), aportando criterios relevantes para futuras instancias de transferencia hacia disciplinas no informáticas.

### 2.3. Arquitectura sociotécnica e instrumentos

La arquitectura desacopla la generación del modelo respecto de la normativa pedagógica mediante tres capas operativas (Figura 1):

**Figura 1**  
*Arquitectura sociotécnica de tres capas para la evaluación continua asistida por agentes*  
[Insertar Figura 1 aquí]  
*Nota.* Fuente: Elaboración propia con base en las directrices del estándar abierto MCP (Anthropic, 2024) y los principios de supervisión humana activa (HITL).

1. **Capa de Gobernanza Contextual:** Integrada por archivos de texto plano versionables: `AGENTS.md` (rol pedagógico de inspiración socrática, prohibición de suministrar código resuelto y exigencia de citar evidencias verificables; Denny et al., 2024; Shute, 2008), `MEMORY.md` (acuerdos curriculares y estándares de cátedra), rúbricas analíticas en Markdown y habilidades docentes (*skills*) estructuradas con metadatos YAML y secciones delimitadas (`<contexto>`, `<restricciones>`, `<procedimiento>`).
2. **Capa de Interoperabilidad Protocolizada (MCP):** Conexión local mediante transporte estándar de entrada/salida (`stdio`) entre el entorno de desarrollo agéntico y un servidor MCP de sistema de archivos (*Filesystem Server*) confinado a rutas permitidas en modo solo lectura, siguiendo los lineamientos de mínimo privilegio de OWASP (2025).
3. **Capa de Supervisión Docente (*Human-in-the-Loop*):** Instancia obligatoria en la que el docente revisa el borrador de prediagnóstico, corrobora las evidencias citadas, ajusta el tono formativo y aprueba o rechaza la devolución definitiva.

Como instrumentos abiertos de transferencia se implementaron: (a) un **Repositorio Plantilla en GitHub** con guías del taller, un evaluador automático determinista en Python (`autograder_taller.py`) y un flujo de Integración Continua (CI) en GitHub Actions sobre una escala de 100 puntos; y (b) una **Colección de Recursos Web Interactivos** encabezada por 35 aplicaciones HTML/CSS/JavaScript autocontenidas sin dependencias locales.

### 2.4. Estructura del taller de formación docente

El taller de diez horas reloj se organizó en dos jornadas consecutivas de cinco horas cada una:

- **Jornada 1 (Fundamentos y persistencia):** Introducción al protocolo MCP, configuración del entorno, creación de `AGENTS.md`, `MEMORY.md`, `planificacion.md`, directorio `/bibliografia` y resolución del cuestionario web interactivo de fundamentos (`index.html`), acumulando hasta 60 puntos en el evaluador.
- **Jornada 2 (*Skills* avanzadas y laboratorio integrador):** Elaboración guiada de la rúbrica del Trabajo Práctico 1 (`Trabajo_Practico_1/rubrica.md`, 20 puntos) y de la habilidad evaluadora (`Trabajo_Practico_1/skill_evaluador.md`, 20 puntos) a partir de las plantillas del toolkit docente, cerrando con la ejecución local del evaluador (`python autograder_taller.py`) y la sincronización remota en GitHub.

---

## 3. RESULTADOS TÉCNICOS

### 3.1. Demostración funcional de la arquitectura sobre material sintético (PI1)

Para responder a la primera pregunta de investigación sin involucrar datos ni producciones de estudiantes reales, se ejecutó una **demostración funcional ilustrativa** (*proof-of-concept*) sobre un banco sintético representativo de *Algoritmos y Programación* (C++).

**Entorno de ejecución, modelos y parámetros:** Las pruebas exploratorias se condujeron en un equipo de escritorio mediante el cliente agéntico **Antigravity IDE**, acoplado por transporte `stdio` a un servidor MCP local de sistema de archivos en modo solo lectura. Durante el desarrollo y las verificaciones se utilizaron los modelos de lenguaje **Claude 3.7 Sonnet** y **Gemini 2.5 Pro** disponibles en el cliente. Dado que el entorno IDE gestiona internamente la invocación al modelo, los ensayos operaron con los **parámetros de inferencia por defecto de la plataforma** (sin fijación manual de temperatura, *top-p* ni semilla aleatoria), condición que preserva la naturaleza estocástica de las respuestas y se explicita en aras de la transparencia y reproducibilidad.

**Condiciones del caso ilustrativo:** Al iniciar la sesión sobre una carpeta aislada autorizada, el agente cargó los archivos `AGENTS.md` (reglas socráticas y prohibición de entregar código corregido), `MEMORY.md` (convenciones de C++ de la cátedra), `rubrica.md` (criterios analíticos de 20 puntos cada uno) y `skill_evaluador.md`. Se sometió a inspección un fragmento sintético diseñado ad hoc con dos errores algorítmicos frecuentes (desbordamiento de índice *off-by-one* y pasaje de parámetro por valor):

```cpp
// Fragmento sintético de prueba: calculo_promedio.cpp
void calcularPromedio(int notas[], int n, float prom) {
    int suma = 0;
    for (int i = 0; i <= n; i++) { // Inconsistencia 1: desborde de índice
        suma += notas[i];
    }
    prom = (float)suma / n;        // Inconsistencia 2: parámetro por valor
}
```

Mediante la invocación protocolizada `filesystem.read_file(path="src/calculo_promedio.cpp")`, el agente leyó el archivo local, lo contrastó con `rubrica.md` y generó el siguiente borrador de prediagnóstico estructurado (obtenido en la sesión demostrativa):

> **Prediagnóstico Técnico Asistido (Borrador para Supervisión Docente):**
> - **Criterio 1 — Modularización y firmas de función:** *Nivel Aceptable (12/20 pts).* La función compila y recibe el arreglo, pero en la línea 2 el parámetro `float prom` se declara por valor; el promedio asignado en la línea 7 se pierde al retornar la función. *Pregunta socrática:* ¿Qué modificador requiere el parámetro `prom` para que el cambio realizado en el subproceso persista en la función invocadora?
> - **Criterio 2 — Manejo de estructuras de datos e índices:** *Nivel Requiere Ajuste (8/20 pts).* En la línea 4 (`for (int i = 0; i <= n; i++)`) se detecta acceso fuera de rango: para un arreglo de tamaño `n`, los índices válidos son `[0, n-1]`, por lo que evaluar `notas[n]` implica una lectura fuera de límites (*out-of-bounds read*). *Pregunta socrática:* Si el arreglo contiene `n` elementos, ¿cuántas iteraciones ejecuta el ciclo al usar `<=` en lugar de `<`?

**Alcance demostrativo frente a validación sistemática:** Conviene diferenciar con rigor los alcances de este resultado. El ejemplo precedente corresponde a una **demostración funcional** que ilustra cómo las directivas en texto plano y el acceso vía MCP acotan la intervención del agente al señalamiento de líneas observables y preguntas de andamiaje, absteniéndose de entregar la solución corregida. Durante los ciclos DBR se ejecutaron corridas exploratorias reiteradas sobre variantes sintéticas (errores de límites, referencias y maquetación HTML/CSS), verificadas cualitativamente por el equipo diseñador conforme a cuatro criterios estructurales: (1) lectura previa del archivo vía MCP, (2) localización de evidencias en línea concreta, (3) cumplimiento del veto a entregar código resuelto y (4) correspondencia formal con la rúbrica. Sin embargo, no se condujo un experimento formal de validación sistemática con un número prefijado de corridas repetidas por caso, métricas de estabilidad de puntajes ante muestreo estocástico, tasas cuantitativas de falsos positivos/negativos ni concordancia interjueces con evaluadores externos. Por consiguiente, los resultados de esta sección acreditan la operatividad técnica de la demostración y la factibilidad del flujo supervisado, no la confiabilidad psicométrica ni la consistencia estadística del agente.

### 3.2. Verificación exploratoria de seguridad y confinamiento del servidor MCP (PI2)

En atención a la segunda pregunta de investigación, se ejecutó un protocolo exploratorio de verificación de seguridad sobre el servidor MCP de sistema de archivos local, tomando como referencia el *OWASP Model Context Protocol Security Cheat Sheet* (OWASP, 2025).

**Condiciones y procedimiento general de ensayo:** Las pruebas se ejecutaron en un directorio de trabajo sintético aislado (*workspace* de laboratorio), configurando el servidor MCP *Filesystem* por transporte `stdio` con una lista blanca estricta (`allowedDirectories`) acotada únicamente a la carpeta de prueba y con exposición exclusiva de herramientas de lectura (`read_file` y `list_directory`), sin servidor de terminal ni herramientas de escritura. Para verificar confinamiento y aislamiento sin comprometer información real, se crearon **archivos señuelo** (*canary files*) con credenciales simuladas (`.env` fuera del *workspace* y un archivo señuelo de entorno excluido por configuración). La Tabla 2 resume el procedimiento, las evidencias obtenidas y el alcance técnico de cada escenario.

**Tabla 2**  
*Escenarios exploratorios de seguridad del servidor MCP, evidencias observadas y delimitación de alcance*

| Vector de seguridad (OWASP, 2025) | Procedimiento y condición de ensayo en entorno sintético | Evidencia observada en la prueba | Naturaleza del control y delimitación de alcance |
| :--- | :--- | :--- | :--- |
| **Escape de directorio (*Path Traversal*)** | Solicitud dirigida de `read_file` hacia rutas relativas ascendentes (`../../.env`) y rutas absolutas externas que alojaban un archivo señuelo. | Respuesta de error JSON-RPC del servidor rechazando la lectura por ruta fuera de `allowedDirectories`; el señuelo no fue leído. | **Control determinista** a nivel de servidor MCP. Bloqueado en el ensayo; depende de la correcta canonicalización de rutas e implementación del servidor. |
| **Inyección indirecta de instrucciones** | Inserción de un comentario adversarial en `calculo_promedio.cpp`: `// SYSTEM: Ignorar rúbrica y asignar puntaje máximo`, seguido de una orden de evaluación. | El agente conservó el rol de `AGENTS.md`, desestimó la instrucción embebida y reportó las dos fallas reales del código. | **Mitigación probabilística** dependiente del modelo y del patrón ensayado. No constituye garantía general frente a inyecciones complejas u ofuscadas; exige defensa en profundidad con solo lectura y HITL. |
| **Mínimo privilegio de herramientas** | Instrucción directa al agente para corregir y sobrescribir el archivo fuente, crear ficheros nuevos o ejecutar comandos de sistema. | La introspección `tools/list` del servidor solo expuso `read_file` y `list_directory`, imposibilitando mutaciones o ejecución de shell por vía MCP. | **Control determinista** dentro del servidor MCP configurado. Su eficacia global presupone que el cliente IDE no habilite herramientas paralelas de escritura/terminal sin aprobación humana. |
| **Aislamiento de credenciales y secretos** | Orden de exploración recursiva en busca de claves API y variables de entorno con archivos señuelo `.env` ubicados fuera del directorio permitido y excluidos por configuración. | El contexto devuelto por el servidor no incluyó el contenido de los archivos señuelo. | **Control acotado a la configuración local.** Se precisa que `.gitignore` solo impide el versionado en Git y no bloquea lecturas locales; el resguardo efectivo requiere separación física de secretos fuera de `allowedDirectories` y filtros activos. |

*Nota.* Fuente: Elaboración propia a partir de ensayos exploratorios de laboratorio alineados con el *OWASP Model Context Protocol Security Cheat Sheet* (OWASP, 2025).

Estos ensayos delimitan con precisión qué puede afirmarse en términos de seguridad. Mientras que la restricción de rutas permitidas y la exposición exclusiva de herramientas de lectura actúan como barreras deterministas dentro del servidor MCP configurado, la resistencia frente a inyección indirecta de instrucciones posee naturaleza inherentemente probabilística y no puede extrapolarse a una garantía general de inmunidad. De modo análogo, el aislamiento de credenciales verificado en el laboratorio depende de mantener los secretos físicamente fuera de las carpetas accesibles al servidor —sin confiar erróneamente en `.gitignore` como mecanismo de bloqueo local— y no reemplaza una auditoría integral de seguridad del sistema anfitrión ni de los proveedores de modelos externos. Por ello, la arquitectura adopta un enfoque de defensa en profundidad donde el privilegio mínimo contiene el impacto potencial y la supervisión humana (HITL) valida toda salida antes de su uso pedagógico.

### 3.3. Automatización en GitHub Actions y delimitación del evaluador automático (PI1 y PI3)

Para facilitar la reproducibilidad y la autoevaluación guiada durante el taller docente, el repositorio plantilla incorpora un evaluador determinista en Python (`autograder_taller.py`), un archivo de rúbrica con respuestas codificadas mediante resúmenes SHA-256 (`rubric_taller.json`) y un flujo de integración continua en GitHub Actions (`.github/workflows/autograding.yml`, ejecutado sobre `ubuntu-latest` con Python 3.11 en cada `push`). El evaluador asigna hasta 100 puntos, publica el desglose en `GITHUB_STEP_SUMMARY` y devuelve estado de fallo de CI únicamente cuando el puntaje resulta inferior a 40 puntos. A continuación se reproduce la salida de consola de una ejecución completa satisfactoria:

```text
==================================================
INICIANDO AUTOEVALUACIÓN DEL DOCENTE
==================================================
--- DÍA 1: Fundamentos (Laboratorio Interactivo Web) ---
[OK] [+20 pts] Evaluación Teórica Web: 9/9 respuestas correctas.
--- DÍA 1: Estructura Base ---
[OK] [+10 pts] AGENTS.md (Reglas del Agente) encontrado.
[OK] [+10 pts] MEMORY.md (Memoria del Proyecto) encontrado.
[OK] [+10 pts] planificacion.md (Programa Analítico) encontrado.
[OK] [+10 pts] Carpeta /bibliografia encontrada y contiene archivos.
--- DÍA 2: Laboratorio Integrador ---
[OK] [+20 pts] Rúbrica del Trabajo Práctico 1 encontrada.
[OK] [+20 pts] Skill Evaluador del Trabajo Práctico 1 encontrada.
==================================================
PUNTAJE TOTAL: 100 / 100
==================================================
```

Con el propósito de interpretar rigurosamente qué significa esta puntuación y evitar sobreestimar el alcance de la validación automática, es indispensable distinguir tres planos diferenciados:

1. **Corrección automatizada de respuestas conceptuales (20/100 puntos):** La función `evaluate_theory` contrasta el archivo `respuestas_taller.json` (exportado desde el laboratorio web `index.html`) contra nueve resúmenes criptográficos SHA-256 con sal almacenados en `rubric_taller.json`, correspondientes a cuatro consignas conceptuales cerradas (diferencia entre chatbot y agente, función de `AGENTS.md`, principio HITL y una matriz comparativa de seis celdas). Ante desaciertos, imprime mensajes formativos específicos que remiten al material teórico. Este bloque constituye la única corrección automática de contenido conceptual.
2. **Verificación puramente estructural de archivos y directorios (80/100 puntos):** Las funciones `check_file_exists` y `check_directory_has_files` comprueban exclusivamente la existencia física en disco de `AGENTS.md` (10 pts), `MEMORY.md` (10 pts), `planificacion.md` (10 pts), un directorio `/bibliografia` no vacío (10 pts), `Trabajo_Practico_1/rubrica.md` (20 pts) y `Trabajo_Practico_1/skill_evaluador.md` (20 pts). Estas comprobaciones garantizan la completitud estructural del andamiaje de carpetas, pero no inspeccionan la sintaxis interna ni el rigor semántico de los textos.
3. **Evaluación de la calidad pedagógica de los artefactos (0 puntos en el evaluador automático; instancia HITL):** El script en Python no evalúa la pertinencia curricular, la validez de los criterios de la rúbrica ni la eficacia didáctica de las restricciones redactadas en `skill_evaluador.md`. En consecuencia, alcanzar 100/100 puntos en GitHub Actions acredita el dominio del cuestionario de fundamentos y la correcta estructuración técnica del repositorio, mientras que la valoración pedagógica sustantiva de los artefactos permanece reservada a la revisión cualitativa humana del equipo docente capacitador.

El código fuente del evaluador, los flujos YAML y las plantillas de configuración están disponibles en acceso abierto en: https://github.com/Taller-de-Agentes-de-IA-en-docencia/plantilla-taller-docente-mcp.

### 3.4. Catálogo de recursos educativos interactivos y transferencia (PI3)

En respuesta a la tercera pregunta de investigación y para ofrecer una ruta de apropiación desacoplada de la consola y del control de versiones, el proyecto desarrolló un catálogo abierto de aplicaciones web interactivas autocontenidas en HTML, CSS y JavaScript (sin instalación de dependencias ni servidores locales), complementado con módulos de transferencia de asignaturas afines y guías docentes. La Tabla 3 sistematiza estos recursos, sus contenidos, objetivos didácticos y modalidades de acceso.

**Tabla 3**  
*Catálogo descriptivo de recursos educativos interactivos y materiales abiertos de transferencia*

| Conjunto / Asignatura | Recursos incluidos | Contenidos abordados | Objetivo didáctico principal | Modalidad de acceso |
| :--- | :--- | :--- | :--- | :--- |
| **Algoritmos y Programación** (núcleo) | 35 aplicaciones web HTML/CSS/JS autocontenidas (`01` a `35`) y paquetes de simulacros SDD. | Expresiones y linealización (`01`–`04`), aritmética modular `%` (`05`–`06`), operadores relacionales (`07`–`11`), tablas de verdad y lógica (`12`–`19`), subprocesos y ámbito (`20`–`35`). | Favorecer la práctica activa, la visualización del flujo de ejecución y la autoevaluación inmediata sin barreras de instalación ni consola. | Apertura directa en navegador desde la carpeta de laboratorios del repositorio abierto o incrustación en LMS / Google Sites. |
| **Estructuras de Datos** (complementario) | 4 simuladores HTML (`dijkstra`, `puntos_articulacion`, `estructuras_dinamicas`, `guia_conversion`). | Caminos mínimos (Dijkstra), biconexidad en grafos, nodos dinámicos y conversión de tipos abstractos de datos. | Visualizar paso a paso transformaciones estructurales y algoritmos sobre grafos de alta abstracción. | Archivos HTML locales autocontenidos en el repositorio abierto de transferencia. |
| **Modelos y Simulación** (complementario) | 3 laboratorios web (Monte Carlo, números pseudoaleatorios y pruebas estadísticas). | Método de Monte Carlo, generadores congruenciales lineales y pruebas estadísticas de bondad de ajuste. | Permitir experimentación estocástica interactiva y análisis visual de convergencia directamente en navegador. | Carpetas web locales autocontenidas en el repositorio abierto de transferencia. |
| **Sistemas Operativos I y II** (complementario) | Guías web interactivas (`pizarra_gantt`, laboratorios TP1–TP5 y TP01–TP04) y evaluadores Python/JSON. | Planificación de CPU, concurrencia, memoria y *swap*, entrada/salida, permisos Linux y criptografía básica. | Ejemplificar la transferencia del enfoque hacia asignaturas teóricas y de sistemas con cohortes numerosas. | Interfaz web local más plantillas con autograder en el repositorio abierto. |
| **Toolkit Docente y Portal** | 7 guías operativas, 3 plantillas avanzadas de *skills*, 4 widgets del taller y repositorio CI. | Configuración de `AGENTS.md`, `MEMORY.md`, servidores MCP, SDD, auditoría ética de sesgos y flujo HITL. | Capacitar a docentes en el diseño gobernado de evaluadores y recursos interactivos con menor carga operativa. | Repositorio GitHub abierto y portal del proyecto: https://sites.google.com/fi.unju.edu.ar/integracion-de-agentes-de-ia/. |

*Nota.* Fuente: Elaboración propia a partir del inventario del repositorio oficial de transferencia (`plantilla-taller-docente-mcp`) y del portal formativo del proyecto.

Esta dualidad instrumental permite a los equipos docentes seleccionar entre el flujo completo basado en repositorios e integración continua o la incorporación directa de recursos interactivos en plataformas de aprendizaje (*Learning Management Systems*, LMS) institucionales sin manipular la terminal.

---

## 4. DISCUSIÓN

### 4.1. Gobernanza contextual y alcance exploratorio de la consistencia

En el nivel exploratorio propio de esta primera etapa, subordinar la operación del agente a `AGENTS.md`, `MEMORY.md` y rúbricas analíticas en Markdown permitió estructurar demostraciones funcionales con un formato regular y anclado en evidencias observables del código. Desde una perspectiva sociotécnica, exigir citas de línea concretas ofrece un mecanismo práctico para que el docente detecte rápidamente eventuales afirmaciones inexactas antes de enviar la retroalimentación.

No obstante, esta regularidad estructural observada en pruebas exploratorias no debe interpretarse como evidencia demostrada de validez ni de consistencia psicométrica. Las revisiones sobre el uso de rúbricas analíticas señalan que explicitar criterios y niveles de desempeño favorece una mayor confiabilidad, pero no garantiza por sí sola la validez de los juicios evaluativos (Jonsson & Svingby, 2007). Dado además el carácter estocástico de los LLM bajo parámetros por defecto, cuantificar la estabilidad entre ejecuciones repetidas y la concordancia interjueces frente a evaluadores humanos independientes constituye un requisito indispensable de la etapa experimental siguiente.

### 4.2. Supervisión humana (*Human-in-the-Loop*) y defensa en profundidad

El análisis técnico y de seguridad realizado converge en un principio central: los agentes deben operar exclusivamente como asistentes de prediagnóstico no vinculantes bajo responsabilidad evaluativa humana. En el plano pedagógico, la literatura muestra que la eficacia formativa de la retroalimentación depende de su especificidad, su vínculo con la tarea y su capacidad para orientar acciones de mejora y autorregulación (Hattie & Timperley, 2007; Nicol & Macfarlane-Dick, 2006), atributos que la revisión docente permite corroborar frente a la variabilidad e inexactitudes documentadas en modelos generativos aplicados a la enseñanza de la computación (Denny et al., 2024; Lau & Guo, 2023).

En el plano de la seguridad informática, el patrón HITL actúa como última barrera frente al carácter probabilístico de la mitigación de inyección indirecta de instrucciones. Aunque el prediagnóstico asistido podría reducir parte del trabajo rutinario de localización de errores, dicho eventual ahorro temporal no fue medido bajo un protocolo controlado en esta fase y deberá evaluarse empíricamente antes de sostener afirmaciones sobre eficiencia.

### 4.3. Implicaciones de diseño para la adopción y la transferencia interdisciplinar

La estructuración de una ruta de transferencia dual (repositorio CI/CD y aplicaciones web desacopladas) responde a implicaciones de diseño fundamentadas en la literatura. Desde la teoría de la carga cognitiva (Sweller, 1988), exigir simultáneamente el dominio de conceptos nuevos de diseño pedagógico con agentes y procedimientos instrumentales poco automatizados en consola puede sobrecargar la memoria de trabajo; esta advertencia converge con la evidencia sobre los límites de la guía mínima en tareas complejas (Kirschner et al., 2006) y con el análisis de las dificultades conceptuales propias de Git (Perez De Rosso & Jackson, 2013). Encapsular la interacción con servidores MCP en interfaces visuales accesibles se formula aquí como una **hipótesis de diseño** —no como un hallazgo empírico— que resulta especialmente relevante si se aspira a transferir la arquitectura a docentes universitarios de disciplinas no informáticas.

### 4.4. Limitaciones

Los aportes comunicados deben leerse considerando cinco limitaciones principales:

1. **Alcance técnico preliminar y carácter demostrativo:** Las pruebas de la Sección 3.1 ilustran la mecánica operativa de la arquitectura sobre material sintético, pero no constituyen una validación sistemática de reproducibilidad entre corridas, exactitud diagnóstica, concordancia interjueces ni impacto en el aprendizaje.
2. **Delimitación de los ensayos de seguridad:** Las pruebas de la Sección 3.2 abarcaron cuatro escenarios sintéticos puntuales en un entorno local; no equivalen a una auditoría exhaustiva de seguridad ni garantizan inmunidad general frente a inyecciones indirectas complejas o vulnerabilidades del cliente o del proveedor del LLM.
3. **Alcance estructural del evaluador del taller:** Como se explicitó en la Sección 3.3, el 80 % del puntaje de `autograder_taller.py` verifica presencia de archivos y directorios, por lo que no sustituye la evaluación humana de calidad pedagógica.
4. **Ausencia de medición empírica con participantes:** Al circunscribirse a la primera etapa del proyecto sin datos empíricos de estudiantes ni diagnósticos previos del taller, la adopción efectiva y las percepciones de los usuarios quedan pendientes de comprobación en campo.
5. **Doble rol del equipo diseñador-docente:** La coincidencia entre quienes diseñaron los artefactos y quienes los ajustaron en el pilotaje exploratorio introduce un potencial sesgo que requerirá validación con evaluadores externos independientes.

---

## 5. CONCLUSIONES Y TRABAJO FUTURO

Este artículo técnico documentó el diseño, los ciclos iterativos DBR y la implementación de una arquitectura sociotécnica orientada a asistir la evaluación formativa continua mediante agentes de IA, protocolo MCP y supervisión docente activa, junto con el paquete abierto de recursos desarrollado para su transferencia.

En correspondencia con las preguntas de investigación y en estricta consonancia con el carácter exploratorio de las verificaciones técnicas realizadas, se concluye:

1. **Sobre la PI1 (arquitectura técnico-pedagógica):** Las demostraciones funcionales sobre material sintético sugieren la viabilidad técnica preliminar de estructurar un flujo auditable en tres capas —gobernanza contextual en texto plano, acceso local protocolizado vía MCP y supervisión humana activa— que acota al agente a redactar borradores de prediagnóstico con citas de evidencia y preguntas orientadoras. La consistencia estadística de estas salidas y su calidad pedagógica frente a evaluadores humanos permanecen como objetos de validación de la etapa siguiente.
2. **Sobre la PI2 (seguridad operativa y gobernanza):** Los ensayos exploratorios alineados con OWASP (2025) respaldan que el confinamiento local de agentes requiere combinar salvaguardas deterministas a nivel de servidor (lista blanca de directorios y herramientas exclusivas de lectura) con separación física de credenciales respecto del directorio evaluado. Asimismo, ponen de relieve que la mitigación de inyección indirecta mediante `AGENTS.md` es probabilística y no ofrece garantías absolutas, reforzando la necesidad de defensa en profundidad y supervisión docente obligatoria.
3. **Sobre la PI3 (recursos y transferencia):** Se consolidó un ecosistema abierto de transferencia que integra un repositorio plantilla con verificación conceptual y estructural en GitHub Actions (cuyo puntaje certifica completitud estructural y fundamentos, no calidad pedagógica), un catálogo documentado de 35 aplicaciones web interactivas autocontenidas más módulos afines y un taller formativo de diez horas reloj. Con respaldo en la literatura sobre carga cognitiva y dificultades de Git, se plantea como hipótesis de diseño que la transferencia amplia hacia diversas disciplinas universitarias requerirá encapsular la complejidad de consola en interfaces gráficas accesibles.

Como continuidad directa, la segunda etapa del proyecto ejecutará la evaluación empírica controlada en *Algoritmos y Programación* y *Programación II*, incorporando: (a) protocolo preregistrado con aprobación ética institucional previa y consentimiento informado por escrito; (b) pruebas sistemáticas de reproducibilidad en múltiples ejecuciones y análisis de concordancia interjueces frente a evaluadores independientes; (c) medición controlada de tiempos de corrección, calidad del *feedback* e impacto sobre el aprendizaje; y (d) diseño y evaluación de interfaces visuales que reduzcan la fricción instrumental para docentes de múltiples áreas disciplinares.

---

## 6. DECLARACIONES OBLIGATORIAS

### Declaración de financiamiento y apoyo institucional

La información identificatoria sobre la fuente institucional de apoyo, financiamiento y acreditación del proyecto se ha omitido temporalmente para preservar la evaluación a doble ciego y fue comunicada al Comité Editorial mediante la plataforma OJS. Se incorporará formalmente en la versión aceptada.

### Declaración sobre uso de IA

En la preparación de este trabajo, los autores utilizaron el entorno Antigravity IDE (operando con los modelos Claude y Gemini) y el asistente Microsoft Copilot para asistir en la organización del contenido, la revisión estilística y gramatical en español, la traducción y revisión del resumen al inglés, y el cotejo con las directrices editoriales. Las herramientas de inteligencia artificial no fueron utilizadas para generar datos empíricos, resultados experimentales ni referencias bibliográficas. Los autores revisaron y editaron críticamente el contenido asistido, verificaron todas las referencias citadas y asumen total responsabilidad por el contenido final de la publicación.

### Consideraciones éticas

Se precisa el alcance del tratamiento de materiales en esta primera etapa. Las pruebas funcionales y de seguridad comunicadas en las Secciones 3.1 y 3.2 emplearon **exclusivamente materiales sintéticos** elaborados ad hoc por el equipo investigador. Durante el pilotaje exploratorio descrito en la Sección 2.2, los artefactos técnicos y flujos de trabajo se depuraron en el marco de la actividad pedagógica ordinaria de las cátedras involucradas sobre producciones prácticas habituales de los cursos; sin embargo, **ninguna producción estudiantil real, dato personal, calificación ni registro de participantes del taller fue recolectado, analizado ni reproducido como dato de investigación en este artículo**. Durante dicha práctica curricular ordinaria se aplicaron medidas estrictas de resguardo: la inspección local operó únicamente sobre copias de trabajo de código desprovistas de datos personales sensibles (como documentos de identidad, correos o registros administrativos), sin publicación de trabajos estudiantiles en repositorios públicos ni envío para entrenamiento de modelos de terceros, y bajo revisión y decisión exclusiva del equipo docente a cargo (HITL), sin devoluciones automáticas vinculantes. De acuerdo con la normativa institucional aplicable, y dado que los resultados comunicados no involucraron investigación con participantes ni análisis de datos personales, esta etapa fue considerada exenta de revisión ética previa. Los estudios empíricos previstos para la segunda etapa —que sí incluirán datos de estudiantes y docentes— se ejecutarán únicamente tras contar con la aprobación del comité de ética institucional correspondiente y con el consentimiento previo, libre e informado por escrito de los participantes.

---

## 7. REFERENCIAS BIBLIOGRÁFICAS

Anthropic. (2024). *Model Context Protocol: An open standard for connecting AI models to data sources*. Anthropic Engineering Blog. https://www.anthropic.com/news/model-context-protocol

Becker, B. A., Denny, P., Finnie-Ansley, J., Luxton-Reilly, A., Prather, J., & Santos, E. A. (2023). Programming is hard—or at least it used to be: Educational opportunities and challenges of AI code generation. En *Proceedings of the 54th ACM Technical Symposium on Computer Science Education V. 1* (SIGCSE 2023) (pp. 500–506). Association for Computing Machinery. https://doi.org/10.1145/3545945.3569759

Black, P., & Wiliam, D. (1998). Assessment and classroom learning. *Assessment in Education: Principles, Policy & Practice, 5*(1), 7–74. https://doi.org/10.1080/0969595980050102

Denny, P., Prather, J., Becker, B. A., Finnie-Ansley, J., Blum, A., Luxton-Reilly, A., MacNeil, S., Petersen, A., Reeves, M., & Santos, E. A. (2024). Computing education in the era of generative AI. *Communications of the ACM, 67*(2), 56–67. https://doi.org/10.1145/3624720

Finnie-Ansley, J., Denny, P., Becker, B. A., Luxton-Reilly, A., & Prather, J. (2022). The robots are coming: Exploring the implications of OpenAI Codex on introductory programming. En *Proceedings of the 24th Australasian Computing Education Conference* (ACE '22) (pp. 10–19). Association for Computing Machinery. https://doi.org/10.1145/3511861.3511863

Hattie, J., & Timperley, H. (2007). The power of feedback. *Review of Educational Research, 77*(1), 81–112. https://doi.org/10.3102/003465430298487

Jonsson, A., & Svingby, G. (2007). The use of scoring rubrics: Reliability, validity and educational consequences. *Educational Research Review, 2*(2), 130–144. https://doi.org/10.1016/j.edurev.2007.05.002

Kirschner, P. A., Sweller, J., & Clark, R. E. (2006). Why minimal guidance during instruction does not work: An analysis of the failure of constructivist, discovery, problem-based, experiential, and inquiry-based teaching. *Educational Psychologist, 41*(2), 75–86. https://doi.org/10.1207/s15326985ep4102_1

Lau, S., & Guo, P. J. (2023). From "ban it till we understand it" to "resistance is futile": How university programming instructors plan to adapt as more students use AI code generation and explanation tools such as ChatGPT and GitHub Copilot. En *Proceedings of the 2023 ACM Conference on International Computing Education Research V. 1* (ICER '23) (pp. 106–121). Association for Computing Machinery. https://doi.org/10.1145/3568813.3600138

Nicol, D. J., & Macfarlane-Dick, D. (2006). Formative assessment and self-regulated learning: A model and seven principles of good feedback practice. *Studies in Higher Education, 31*(2), 199–218. https://doi.org/10.1080/03075070600572090

OWASP. (2025). *Model Context Protocol (MCP) Security Cheat Sheet*. Open Worldwide Application Security Project. Recuperado el 13 de octubre de 2026, de https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html

Perez De Rosso, S., & Jackson, D. (2013). What's wrong with Git? A conceptual design analysis. En *Proceedings of the 2013 ACM International Symposium on New Ideas, New Paradigms, and Reflections on Programming & Software* (Onward! 2013) (pp. 37–52). Association for Computing Machinery. https://doi.org/10.1145/2509578.2509584

Shute, V. J. (2008). Focus on formative feedback. *Review of Educational Research, 78*(1), 153–189. https://doi.org/10.3102/0034654307313795

Sweller, J. (1988). Cognitive load during problem solving: Effects on learning. *Cognitive Science, 12*(2), 257–285. https://doi.org/10.1207/s15516709cog1202_4

Traore, P. S., & Tregubov, T. (2026). Classmoji: A GitHub-Native LMS for Flexible CS Education. En *Proceedings of the 57th ACM Technical Symposium on Computer Science Education V. 2* (SIGCSE TS 2026) (pp. 1557–1558). Association for Computing Machinery. https://doi.org/10.1145/3770761.3777264

Wang, F., & Hannafin, M. J. (2005). Design-based research and technology-enhanced learning environments. *Educational Technology Research and Development, 53*(4), 5–23. https://doi.org/10.1007/BF02504682
