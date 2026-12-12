# Guía de uso del repositorio

Esta guía explica cómo recorrer y utilizar este repositorio como complemento de estudio de Ingeniería Electrónica de la Facultad de Ingeniería del Ejército (FIE / UNDEF).

> **Importante:** este es un proyecto independiente y no oficial. No reemplaza las clases, los programas analíticos, las indicaciones docentes ni la bibliografía de las cátedras. La estructura curricular se organiza tomando como referencia la documentación institucional enlazada en este repositorio.

## 1. Objetivo

El repositorio reúne y organiza:

- El mapa de materias de los cinco años de la carrera.
- Las dos orientaciones: **Control y Guiado** y **Guerra Electrónica**.
- Recursos de estudio, software y repositorios técnicos.
- Plantillas para organizar asignaturas, prácticas y proyectos.
- Material complementario que se irá desarrollando y verificando.

Las relaciones entre asignaturas, herramientas y actividades son propuestas pedagógicas independientes; no deben interpretarse como recomendaciones oficiales de la FIE.

## 2. Recorrido inicial

Si es la primera vez que utilizás el repositorio, seguí este orden:

1. Leé el [README principal](README.md) para conocer el alcance y la organización.
2. Consultá el [mapa curricular](PLAN-OFICIAL/mapa-curricular.md) para ubicar las materias por año y orientación.
3. Abrí el índice del año que estás cursando: [primero](PRIMER-ANIO/README.md), [segundo](SEGUNDO-ANIO/README.md), [tercero](TERCER-ANIO/README.md), [cuarto](CUARTO-ANIO/README.md) o [quinto](QUINTO-ANIO/README.md).
4. Entrá en la ficha de la asignatura que querés estudiar.
5. Consultá los recursos y herramientas vinculados, comprobando siempre su documentación, versión y licencia.
6. Utilizá las plantillas para registrar ejercicios, prácticas y proyectos.

También podés consultar directamente los índices de [Control y Guiado](ORIENTACIONES/CONTROL-Y-GUIADO/README.md) y [Guerra Electrónica](ORIENTACIONES/GUERRA-ELECTRONICA/README.md).

## 3. Cómo trabajar con una asignatura

Se recomienda aplicar el siguiente procedimiento:

1. **Identificar la materia:** localizarla en el año y orientación correspondientes.
2. **Conseguir el programa analítico vigente:** solicitarlo a la cátedra o a la Secretaría Académica. No asumir que el mapa curricular contiene el programa completo.
3. **Contrastar contenidos:** revisar objetivos, unidades, carga horaria, correlatividades y bibliografía contra el documento oficial.
4. **Preparar el estudio:** ordenar teoría, apuntes propios, bibliografía y recursos complementarios.
5. **Resolver ejercicios:** registrar el planteo, desarrollo, unidades, resultados y verificaciones.
6. **Simular cuando corresponda:** guardar archivos fuente, versión del programa, parámetros y resultados.
7. **Documentar prácticas:** describir materiales, procedimiento, mediciones, incertidumbres, resultados y conclusiones.
8. **Revisar:** comprobar cálculos, fuentes y reproducibilidad antes de considerar terminada una actividad.

Una ficha de asignatura es un punto de partida organizativo. Su existencia no significa que la materia tenga ya todos sus contenidos desarrollados.

## 4. Cómo usar las plantillas

En la carpeta [plantilla de asignatura](PLANTILLAS/ASIGNATURA.md) se encuentran los modelos reutilizables:

- [Asignatura](PLANTILLAS/ASIGNATURA.md): para registrar datos de la materia, objetivos, unidades, bibliografía, recursos y estado de validación.
- [Práctica de laboratorio](PLANTILLAS/PRACTICA-LABORATORIO.md): para documentar objetivos, elementos utilizados, procedimiento, mediciones, resultados y conclusiones.
- [Proyecto](PLANTILLAS/PROYECTO.md): para describir el problema, requisitos, diseño, implementación, pruebas y resultados.

Al crear material nuevo, conservar la estructura de la plantilla y completar únicamente información respaldada por fuentes o por trabajo efectivamente realizado. Identificar claramente las propuestas y los datos pendientes de validar.

## 5. Cómo encontrar y utilizar herramientas externas

El catálogo de [recursos y repositorios](RECURSOS/repositorios-y-herramientas.md) sirve como índice para explorar herramientas de cálculo, simulación, diseño electrónico, sistemas digitales, sistemas embebidos y procesamiento de señales.

La regla del repositorio es que toda herramienta recomendada debe ser gratuita y de acceso público para la actividad propuesta. Consultá la [política de herramientas](POLITICA-DE-HERRAMIENTAS.md).

Antes de instalar o utilizar una herramienta:

- Confirmá que la función necesaria no exige pago, suscripción, prueba temporal ni créditos pagos.
- Revisá si requiere cuenta, API key, conexión permanente o hardware adicional.
- Identificá límites del nivel gratuito y funciones reservadas a planes premium.
- Verificá licencia, documentación, compatibilidad y requisitos de tu equipo.
- Registrá versión y fecha de verificación.
- Si solo una parte del servicio es gratuita, indicá exactamente qué funciones se pueden usar sin pagar.
- No confundas la inclusión en este catálogo con un aval institucional.

Cuando una actividad requiera hardware, instrumental o instalaciones, no sustituyas una medición real por una simulación sin indicarlo expresamente.

## 6. Cómo navegar desde GitHub

No necesitás instalar programas para leer el repositorio:

- **Consultar:** abrí los archivos y carpetas desde la página de GitHub.
- **Buscar:** utilizá la búsqueda de GitHub para localizar materias, conceptos o herramientas.
- **Descargar:** desde la página principal, utilizá **Code → Download ZIP** para obtener una copia.
- **Trabajar localmente:** descomprimí el ZIP o cloná el repositorio si tenés Git instalado.
- **Proponer cambios:** creá una rama, modificá los archivos y abrí un Pull Request para revisión.

Para una primera lectura, alcanza con el navegador del celular o de la computadora.

## 7. Cómo aportar contenido

Los aportes deben ser trazables y reproducibles:

1. Identificá el archivo y la materia a la que corresponde el aporte.
2. Citá la fuente de los datos y agregá enlaces estables cuando sea posible.
3. Respetá los derechos de autor: no subas libros, apuntes privados ni documentos institucionales sin autorización.
4. Diferenciá material propio, material externo y contenido oficial.
5. En prácticas y simulaciones, incluí archivos fuente, instrucciones, versiones y resultados observados.
6. Describí qué verificaste y qué queda pendiente.
7. Proponé los cambios mediante Pull Request para que puedan revisarse.

Consultá [CONTRIBUTING.md](CONTRIBUTING.md), [LICENCIAS.md](LICENCIAS.md) y [SEGURIDAD.md](SEGURIDAD.md) antes de publicar aportes.

## 8. Estados de los contenidos

Para evitar confusiones, interpretá las etiquetas de esta manera:

- **Oficial / fuente institucional:** dato tomado de un documento o sitio institucional identificado. Verificá su fecha y vigencia.
- **Complementario / propuesto:** recurso, ejercicio o actividad sugerida por este proyecto; no implica aval de una cátedra.
- **Pendiente de validar:** falta contrastar el dato con el programa vigente, comprobar una fuente o ejecutar una prueba.
- **Reproducido:** la práctica o simulación fue ejecutada y se documentaron el entorno y la evidencia.
- **Revisado:** otra persona realizó una revisión técnica o pedagógica documentada.

No marques como reproducida una simulación que solo fue descrita, ni como revisada una actividad que no tuvo revisión independiente.

## 9. Seguridad y uso responsable

Las actividades de electrónica, radiofrecuencia y Guerra Electrónica deben mantenerse dentro de un marco académico y autorizado: fundamentos, simulaciones, señales sintéticas o autorizadas, instrumentación y equipos propios. No publiques procedimientos destinados a interferir, suplantar, degradar o atacar sistemas reales. Consultá [SEGURIDAD.md](SEGURIDAD.md).

## 10. Qué falta para completar el contenido académico

La estructura del repositorio y las fichas iniciales organizan el recorrido, pero no equivalen a cursos completos. Para desarrollar cada asignatura todavía se necesitan, según corresponda:

- Programas analíticos oficiales y vigentes.
- Bibliografía identificada y verificada.
- Apuntes y ejercicios originales.
- Simulaciones con archivos y resultados reproducibles.
- Prácticas ejecutadas y evidencia.
- Revisión técnica y pedagógica.

El [ROADMAP](ROADMAP.md) y el [estado del proyecto](ESTADO.md) permiten seguir estos pendientes. A medida que se obtengan los programas analíticos, se podrán completar las fichas sin inventar contenidos ni atribuirlos a la institución.

## 11. Fuentes institucionales

- [Plan de estudios de Ingeniería Electrónica (PDF)](https://www.fie.undef.edu.ar/wp-content/uploads/2025/10/Plan-de-estudio-Electronica.pdf)
- [Carrera de Ingeniería Electrónica — FIE](https://www.fie.undef.edu.ar/ingenieria-electronica/)
- [Campus Virtual FIE](https://campus.fie.undef.edu.ar/)

La documentación institucional puede actualizarse. Comprobá siempre que el documento consultado sea el vigente para tu cohorte.
