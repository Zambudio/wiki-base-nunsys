---
tags: [concepts, alarmas, diagnostico]
updated: 2026-12-03
fuentes: [RAW/Manual_Fresadora_X200.md, RAW/Nota_Taller_Alarma12.md]
---

# Alarmas de la fresadora X200

Qué significa cada alarma de la [fresadora X200](../Entities/Fresadora_X200.md) y qué hacer.

| Código | Mensaje | Causa | Qué hacer |
|---|---|---|---|
| 07 | Presión de aire baja | La red de aire ha bajado de 5,5 bar. | Comprobar la toma y el regulador. No arranca hasta recuperar la presión. |
| 12 | Temperatura del cabezal alta | El cabezal pasa de 60 °C: falta taladrina o el filtro está sucio. | Parar el programa, comprobar el nivel de taladrina y limpiar el filtro. Esperar 15 minutos antes de rearmar. |
| 21 | Herramienta no encontrada | El programa pide una posición vacía del almacén. | Revisar la tabla de herramientas y cargar la herramienta. |

## Alarma 12 con el nivel de taladrina correcto

Si salta la alarma 12 y el nivel está bien, la causa más probable es el **filtro de taladrina taponado**. En marzo de 2026 la alarma se repitió tres noches seguidas por un filtro sin limpiar desde hacía tres semanas; tras limpiarlo no volvió a aparecer en dos semanas (nota de taller del 12/03/2026). Desde entonces la limpieza del filtro está en la ronda semanal: ver [Mantenimiento preventivo](Mantenimiento_Preventivo_X200.md).

## Cross-references

- [Fresadora X200](../Entities/Fresadora_X200.md): datos de la máquina.
- [Mantenimiento preventivo](Mantenimiento_Preventivo_X200.md): limpieza del filtro y demás tareas.

## Fuentes

- [Manual de operación de la X200 (extracto)](../RAW/Manual_Fresadora_X200.md)
- [Nota de taller sobre la alarma 12](../RAW/Nota_Taller_Alarma12.md)
