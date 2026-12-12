# Cómo contribuir

Las contribuciones deben mejorar la calidad técnica, la trazabilidad y la utilidad educativa del repositorio.

## Qué se puede aportar

- Correcciones del mapa curricular respaldadas por fuentes institucionales.
- Explicaciones y apuntes originales.
- Ejercicios resueltos y problemas propuestos.
- Simulaciones, código y bancos de prueba.
- Prácticas de laboratorio seguras y reproducibles.
- Bibliografía y documentación oficial.
- Correcciones de enlaces, versiones y licencias.
- Evaluaciones de herramientas gratuitas y de acceso público, con alternativas libres.

## Reglas

1. No presentar material propio como material oficial de la FIE o de una cátedra.
2. No copiar libros, apuntes privados, evaluaciones ni material protegido sin autorización.
3. Citar la fuente de datos, imágenes, diagramas, código y documentación.
4. Identificar versión de software, sistema operativo y requisitos de hardware.
5. Separar resultados medidos de resultados simulados o calculados.
6. Documentar errores, incertidumbre, limitaciones y condiciones de reproducción.
7. No incluir credenciales, claves API, datos personales ni información sensible.
8. Respetar las pautas de [SEGURIDAD.md](SEGURIDAD.md).
9. Toda herramienta o servicio recomendado debe cumplir [POLITICA-DE-HERRAMIENTAS.md](POLITICA-DE-HERRAMIENTAS.md): no puede exigir pagos para la actividad propuesta; deben declararse cuentas, límites gratuitos, dependencias, licencias y funciones premium.

## Estructura sugerida para una materia

```text
materia/
├── README.md
├── objetivos-y-alcance.md
├── teoria/
├── ejercicios/
├── simulaciones/
├── practicas/
├── proyectos/
├── recursos-externos.md
└── bibliografia.md
```

El README de cada materia debe indicar nombre oficial, año según el plan, fuente curricular, estado de verificación, conocimientos previos, objetivos de la guía, herramientas, actividades y bibliografía.

## Flujo recomendado

1. Abrir una Issue describiendo la propuesta o el problema.
2. Crear una rama con un nombre breve y descriptivo.
3. Realizar cambios acotados.
4. Comprobar enlaces, referencias, fórmulas, código y pasos de reproducción.
5. Abrir un Pull Request con resumen, alcance, pruebas realizadas y fuentes.
6. Responder observaciones y actualizar la documentación.

## Evidencia mínima para prácticas

- Herramientas y versiones.
- Pasos de ejecución.
- Datos de entrada o archivos de ejemplo que puedan compartirse legalmente.
- Resultado esperado.
- Resultado obtenido y evidencia.
- Limitaciones y advertencias de seguridad.

Las contribuciones pueden ser rechazadas si no tienen fuentes suficientes, infringen derechos de terceros o proponen usos inseguros.