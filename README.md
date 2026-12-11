# PoC - Arquitectura Medallion con DuckDB y dbt

## 1. Descripción del proyecto

Este repositorio contiene una prueba de concepto (PoC) cuyo objetivo es diseñar e implementar una arquitectura de datos basada en el patrón Medallion, utilizando tecnologías de código abierto.

El proyecto parte de seis ficheros CSV de ejemplo que representan información de clientes, pedidos, artículos, productos, tiendas y suministros.

A partir de estos datos se construirá un flujo ELT que permita separar la ingesta, la transformación y la exposición de los datos para su análisis.

## 2. Objetivos

- Implementar una arquitectura Medallion con capas Bronze, Silver y Gold.
- Utilizar DuckDB como motor analítico local.
- Utilizar Python para la ingesta inicial de los ficheros CSV.
- Utilizar dbt Core para desarrollar y gestionar las transformaciones SQL.
- Incorporar controles de calidad y documentación de los modelos.
- Gestionar el código y su evolución mediante Git y GitHub.

## 3. Tecnologías

- Python
- DuckDB
- dbt Core
- SQL
- DBeaver
- Git y GitHub

## 4. Arquitectura prevista

- **Bronze:** almacenamiento de los datos originales procedentes de los ficheros CSV.
- **Silver:** limpieza, normalización y transformación de los datos.
- **Gold:** modelos de datos preparados para su explotación analítica.

## 5. Estado del proyecto

Proyecto en fase inicial de desarrollo.

Actualmente se dispone de los seis ficheros CSV originales, el entorno Python, la base de datos DuckDB y la estructura inicial del repositorio.

Las fases de ingesta, transformación, validación y documentación se desarrollarán progresivamente.