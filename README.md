# Gestor de personal

Fichas de personal con especialidad y disponibilidad, pensado para armar el
equipo de un ejercicio sin descubrir a última hora que falta una especialidad.

## Problema que resuelve

Una lista de nombres no responde "¿tenemos a alguien de comunicaciones
disponible?". Aquí se consulta por especialidad, se ve la cobertura
(disponibles/total) de cada una y se listan las especialidades sin nadie
disponible. También se rechazan duplicados y fichas vacías.

## Cómo ejecutar

```bash
python3 main.py
python3 test_main.py
```

Sin dependencias (solo biblioteca estándar).

## Ejemplo

Con los datos de ejemplo: comunicaciones 1/2, sanidad 1/1, logística 1/2, y
ninguna especialidad queda sin cobertura.

## Nota

Proyecto de práctica de Carlos Destrades (nonenine6534), serie de 70 repos.
Datos de ejemplo inventados; gestión educativa, sin datos reales.
