# Proceso: probar una táctica antes de recomendarla

## Filtro de entrada (¿vale la pena probarla?)
Una táctica no entra al playbook como recomendación si su única evidencia:
- reordena candidatos que ya estaban presentes (no mide recuperación real);
- usa el mismo modelo para optimizar y evaluar;
- no controla que los hechos sigan siendo ciertos;
- no repite corridas ni reporta variabilidad;
- es un ejemplo aislado, una captura o material de un vendor;
- cambia varias cosas a la vez sin control (contenido, enlaces, PR y directorios juntos).

## Diseño mínimo
1. **Hipótesis** en una frase: "Añadir X a páginas tipo Y aumenta Z en la superficie S".
2. **Páginas tratadas y control**: grupo parecido sin tocar. Si no hay control, decirlo y bajar la confianza.
3. **Preguntas fijas** (congeladas) y preguntas nuevas aparte, para ver si la mejora sobrevive a consultas no vistas y a otro idioma.
4. **Línea base** 7-14 días con repeticiones; guardar nulos y fallos.
5. **Un cambio a la vez** por grupo de páginas.
6. **Guardas**: fact-lock, quote-lock, URL-lock; la versión nueva no puede perder recuperación (revisar Search Console y el panel).
7. **Re-medición** a los 60 días.
8. **Reporte por consulta**: ganancia media, peor caso, % de consultas sin empeorar; resultados por superficie; negocio aparte.

## Registro (memoria de estrategias)
Cada táctica probada se anota en `sitios/<sitio>/experimentos.md` (o en el archivo general si es genérica) con: motor, país, idioma, intención, efecto, fallos, fecha, réplicas y estado: `candidata`, `validada`, `derivó` (dejó de funcionar) o `retirada`. Plantilla: `plantillas/experimento.md`.
