# MCD y Ackermann v1.0.0

Se verificó en Magi el HEAD de producción `11c7f18d0e0d12877a77053f21c8d12aba79af57` de la rama dev. El commit siguiente incorpora únicamente este informe. Para consultar su propio HEAD se ejecuta `git rev-parse HEAD`, ya que incluir su hash en el archivo cambiaría el commit.

## Verificación del máster

Se ejecutó `python3 -m pytest -q` con resultado de 9 passed. Se obtuvo el MD5 `1106a4cca6b9e000075660ea09909302` de `video/mcd-ackermann-9x16-v100.mp4`.

Se obtuvieron con ffprobe las siguientes pistas.

```
codec_name=h264|width=1080|height=1920|r_frame_rate=30/1|duration=45.000000|nb_frames=1350
codec_name=aac|sample_rate=48000|duration=45.000000|nb_frames=2111
```

Se midió con volumedetect el audio decodificado. Se obtuvo un volumen medio de −20,0 dB y un máximo de −4,9 dB respecto a escala completa, sin recorte. La música original se sintetizó en musica.py y se dedica al dominio público mediante CC0 1.0.

Se leyeron los fotogramas del MP4 en 0, 6, 22, 30, 39 y 43,5 s. Se comprobó el movimiento de ambas columnas entre los fotogramas 0 y 1 del render. El código permanece fijo de 20 a 24 s. El cierre vino ocupa los últimos 90 fotogramas. Se extrajo la portada del MP4 en 30,0 s.

## Mediciones

Para el máximo común divisor se contó cada división, incluida la de resto cero. En pantalla se muestra la sucesión 1071, 462, 147 y 21. Se obtuvo 21 en 3 divisiones. Como controles se obtuvieron 6 en 3 divisiones para (48, 18) y 6 en 4 para (270, 192). Se compararon con math.gcd.

En Ackermann se contó cada entrada a la función, incluida la inicial. Se obtuvo A(2, 3) = 9 en 44 llamadas, A(3, 3) = 61 en 2.432 llamadas y A(3, 4) = 125 en 10.307 llamadas. En el último caso se midió una mediana de 812.345 ns en 31 ejecuciones con contador y sin registrar la pila. Se muestran 0,812 ms para conservar tres decimales. Las muestras se conservan en medidas.json.

## Decisiones y pendientes

Se acortó la pregunta para que se leyera en una línea. Se usó Pillow con Montserrat y DejaVu Sans Mono para el código. La gráfica conserva la profundidad máxima por columna de píxeles. Se dilató el tiempo de reproducción y se sincronizaron los avances para comparar los algoritmos. Las divisiones y las llamadas son operaciones distintas.

El archivo público previsto en GitHub devolvió HTTP 404. Se dejó el enlace señalado para revisión antes de publicar. Solo se envió la rama dev al Gitea privado. Los textos quedan sujetos a revisión de Francisco.

Los crons quedan para el agente principal. No se encontró un servicio de creación de tareas de publicación conectado en esta sesión. Se prevé programar Facebook y YouTube el 25 de enero de 2027 a las 19:00 y X a las 19:15. La publicación en las cinco redes, incluidas Instagram y Threads, corresponde al 25 de febrero de 2027 a las 19:00, hora de Ciudad de México.

## Reproducción

Desde la raíz se ejecutan los comandos siguientes con las mediciones guardadas y Montserrat-Variable.ttf en ~/.fonts. Para una corrida independiente se ejecuta `python3 src/mcd_ackermann/calculo.py` sin sobrescribir el registro original.

```sh
python3 src/mcd_ackermann/musica.py
python3 src/mcd_ackermann/render.py
ffmpeg -y -ss 30 -i video/mcd-ackermann-9x16-v100.mp4 -frames:v 1 video/mcd-ackermann-portada.png
python3 -m pytest -q
```
