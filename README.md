# Parcial01_MariaClara

**Nombre:** María Clara  
**Materia:** Tópicos Especiales en ingenieria de Software
---
Respuesta a la pregunta de análisis : 

Si el microservicio tuviera que comunicarse con otro servicio que almacene el historial de cálculos en una base de datos externa, se mantendría la responsabilidad del cálculo en este servicio y se agregaría una llamada HTTP al segundo servicio una vez que se obtenga el resultado. Este nuevo servicio va a recibir los datos (número, factorial, etiqueta y fecha) y los guardaría en su propia base de datos. La comunicación se haría por medio de una URL configurada por una variable de entorno , donde garantice la  flexibilidad entre entornos. Con esta modificación se lograría mantener un bajo acoplamiento , escalabilidad independiente y facilidad para evolucionar o reemplazar el servicio de almacenamiento sin afectar el funcionamiento del servicio de cálculo.

---

## Descripción

Este microservicio, desarrollado con Flask, recibe un número por URL y devuelve una respuesta en formato JSON con la siguiente información:

- El número recibido.  
- Su factorial.  
- Una etiqueta que indica si el número es "par" o "impar".  

Ejemplo de respuesta:

```json
{
  "numero": 5,
  "factorial": "120",
  "etiqueta": "impar"
}
