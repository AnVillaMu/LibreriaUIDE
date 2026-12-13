# Librería LecturaViva — Sistema de Gestión de Inventario y Análisis de Lectura

## Integrantes
* **Angel Sebastian Villamil Muñoz** — Estudiante de Lógica de Programación

## Fecha
* Diciembre 2026

## Objetivo del Sistema
Desarrollar una solución informática modular en Python que permita a una librería independiente automatizar el control de su catálogo de libros, gestionar ventas con reglas de descuento por fomento lector, emitir alertas tempranas de reposición de inventario y analizar patrones de demanda por género y formato (físico vs. digital).

## Descripción de Funcionalidades
1. **Registro y validación de catálogo:** Permite dar de alta libros con código único, título, autor, género, formato, precio y *stock*, validando que no existan códigos duplicados ni valores negativos.
2. **Carga de datos de demostración:** Incorpora un catálogo inicial representativo para verificar las consultas y métricas de forma inmediata.
3. **Procesamiento de ventas:** Calcula subtotales, aplica automáticamente un 10 % de descuento por compras de 3 o más ejemplares, suma el IVA (15 %) y actualiza el inventario en tiempo real.
4. **Control condicional de inventario:** Clasifica cada título como *Disponible*, *Stock Crítico* ($\le 3$ unidades) o *Agotado*.
5. **Análisis de patrones y proyección:** Agrupa las ventas por género literario y formato (físico vs. digital) para identificar tendencias de consumo y proyectar ingresos trimestrales.

## Estructura del Repositorio
* `main.py`: Código fuente completo y comentado del proyecto.
* `diagramas/`: Diagramas de arquitectura, casos de uso y flujo.
* `docs/`: Documento escrito y presentación final.
* `README.md`: Documentación general del proyecto.

## Ejecución
```bash
python main.py