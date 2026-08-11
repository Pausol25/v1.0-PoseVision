# PoseVision

Base inicial para un proyecto de visión por computador enfocado en pose estimation, geometría y ejercicios corporales.

## Objetivo

Crear una arquitectura modular y escalable para ir incorporando progresivamente:

- MediaPipe Pose
- OpenCV
- NumPy
- matplotlib para gráficas
- pandas para estadísticas
- ejercicios y análisis de movimiento

## Estructura propuesta

```text
src/
camera/
vision/
    pose/
    geometry/
    exercises/
ui/
analytics/
utils/
main.py
```

## Tecnologías base

- Python 3.11+
- OpenCV
- MediaPipe
- NumPy
- matplotlib
- pandas

## Inicio rápido

1. Crear un entorno virtual
2. Instalar dependencias desde requirements.txt
3. Ejecutar la versión de escritorio:

```bash
python -m src.main
```

## Usar la cámara del móvil

El móvil y el ordenador deben estar conectados a la misma red Wi-Fi. Inicia el
servidor web desde el directorio del proyecto:

```bash
python -m src.web.server
```

La consola mostrará una dirección como `http://192.168.1.25:8000`. Ábrela desde
el navegador del móvil y pulsa **Activar cámara**. El móvil captura el vídeo y
el ordenador realiza la detección de pose; nada se envía fuera de la red local.

Los navegadores móviles pueden exigir HTTPS para dar acceso a la cámara. El
servidor admite un certificado y una clave PEM si eso ocurre:

```bash
python -m src.web.server --certfile certificado.pem --keyfile clave.pem
```

Acepta el certificado en el navegador y abre la dirección `https://` que se
muestra. Si Windows pregunta por el firewall, permite el acceso en redes
privadas para que el móvil pueda conectarse.
