"""Ejecutar desde la raíz, después de generar la música y medidas.json."""
import inspect
import json
import math
import subprocess
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from calculo import ack, mcd

datos = json.loads(Path('medidas.json').read_text())
x, y, divisor, restos = datos['e'][0]
serie = [x, y, *restos[:-1]]
casos = datos['a']
trazas = []
for m,n,valor,total,ns,_ in casos:
    traza = []
    assert ack(m,n,[0],traza) == valor and len(traza) == total
    trazas.append(traza)
oro, rosa, blanco, gris = '#CCA757','#FF8295','#FFF9EF','#BDB9BC'
vino, fondo = '#80001E','#131315'
logo = Image.open('assets/logo-v2.png').convert('RGBA')
codigo = inspect.getsource(mcd).splitlines()
codigo.pop(1)
salida = 'video/mcd-ackermann-9x16-v100.mp4'


@lru_cache(128)
def fuente(size,peso):
    """Devuelve la fuente de tamaño en píxeles y peso solicitado. El peso cero reserva la monoespaciada para Python."""
    if not peso:
        return ImageFont.truetype('DejaVuSansMono.ttf',size)
    f = ImageFont.truetype(str(Path.home()/'.fonts/Montserrat-Variable.ttf'),size)
    f.set_variation_by_axes([peso])
    return f


@lru_cache(350)
def rotulo(s,size,color,peso,ancho):
    """Rasteriza el texto s en color y peso dados. Devuelve una capa ajustada al ancho máximo en píxeles."""
    f = fuente(size,peso)
    while f.getlength(s)>ancho:
        size -= 1
        f = fuente(size,peso)
    a,b,c,d = f.getbbox(s)
    capa = Image.new('RGBA',(c-a+4,d-b+4))
    ImageDraw.Draw(capa).text((2-a,2-b),s,color,font=f)
    return capa


def texto(im,cx,cy,s,size,color=blanco,peso=700,ancho=920,izq=False):
    """Pega s en im sin devolver valor. Coordenadas centrales en píxeles salvo izq, que fija el borde izquierdo. Ajusta tamaño, color y peso."""
    capa = rotulo(str(s),size,color,peso,ancho)
    im.paste(capa,(int(cx if izq else cx-capa.width/2),int(cy-capa.height/2)),capa)


def numero(n):
    """Devuelve el entero n con puntos entre grupos de tres cifras."""
    return f'{n:,}'.replace(',','.')


def marca(im,cx,cy,lado):
    """Coloca el circuito en im, centrado en cx,cy con lado en píxeles y máscara circular. No devuelve valor."""
    mascara = Image.new('L',(lado,lado))
    ImageDraw.Draw(mascara).ellipse((0,0,lado-1,lado-1),255)
    im.paste(logo.resize((lado,lado)),(cx-lado//2,cy-lado//2),mascara)


def base():
    """Sin parámetros, devuelve el fondo común con la cabecera y la retícula a resolución final."""
    im = Image.new('RGB',(1080,1920),fondo)
    d = ImageDraw.Draw(im)
    for i in range(0,1080,40):
        for j in range(240,1920,40):
            d.ellipse((i,j,i+2,j+2),'#353135')
    marca(im,388,71,108)
    texto(im,605,72,'REOX LAB',51,blanco,800)
    d.rounded_rectangle((319,137,761,201),32,'#302921',oro,2)
    texto(im,540,169,'Simulado con Python',34,oro,600)
    return im


lienzo = base()
final = Image.new('RGB',lienzo.size,vino)
marca(final,540,575,398)
texto(final,540,924,'¡Suscríbete!',133,oro,800)
texto(final,540,1090,'Ciencia y tecnología sin humo',54)
texto(final,540,1280,'@reoxlab',79,oro)


def barras(im,c,w,p):
    """Dibuja la sucesión de Euclides en im centrada en c con ancho w y avance p en divisiones. No devuelve valor."""
    d = ImageDraw.Draw(im)
    for i,v in enumerate(serie):
        yy = 654+i*155
        a = c-w//2
        avance = min(1,max(0,p-i+1))
        texto(im,a,yy,v,63,blanco if avance else '#756C5C',700,350,True)
        d.rounded_rectangle((a,yy+49,a+w,yy+85),10,'#382F24')
        largo = round(w*v/x*avance)
        if largo:
            d.rounded_rectangle((a,yy+49,a+largo,yy+85),min(10,largo//2),oro)
        if i and i-1<=p<i:
            d.ellipse((a+largo-6,yy+43,a+largo+6,yy+91),blanco)


def grafica(im,c,w,j,k):
    """Traza hasta la llamada k del caso j en im, centro c y ancho w. Conserva el máximo de profundidad por columna. No devuelve valor."""
    d = ImageDraw.Draw(im)
    tr = trazas[j]
    a = c-w//2
    for h in range(0,481,80):
        d.line((a,1185-h,a+w,1185-h),'#483037',2)
    escala = 465/max(tr)
    puntos = []
    for i in range(math.ceil(w*k/len(tr))):
        lo = i*len(tr)//w
        hi = min(k,max(lo+1,(i+1)*len(tr)//w))
        z = 1185-int(max(tr[lo:hi])*escala)
        d.line((a+i,1185,a+i,z),'#80263D')
        puntos.append((a+i,z))
    d.line(puntos,rosa,4)
    u,v = puntos[-1]
    d.ellipse((u-9,v-9,u+9,v+9),blanco)
    texto(im,c,640,'Profundidad de la pila',32,rosa,600,w+20)


def cuadro(i):
    """Devuelve el fotograma RGB de índice i a 30 fps. La reproducción se dilata para leer las llamadas registradas."""
    t = i/30
    if t>=42:
        return final
    im = lienzo.copy()
    d = ImageDraw.Draw(im)
    d.line((0,1770,1080,1770),'#373135',3)
    d.line((0,1770,int(t*1080/42),1770),oro,5)
    if 3<=t<10:
        p = (t-3)/2.333333333
        j = min(2,int(p))
        a,b = serie[j:j+2]
        texto(im,520,328,'Cada resto es menor',77)
        texto(im,520,488,f'EUCLIDES   /   PASO {j+1}',40,oro)
        barras(im,507,830,min(3,p+1))
        texto(im,506,1340,f'{a} = {a//b} × {b} + {restos[j]}',73,oro,700,870)
        texto(im,506,1490,f'Resto de la división: {restos[j]}' if j<2 else f'Resto cero. El MCD es {divisor}.',46,blanco,600,880)
    elif 10<=t<20:
        j = min(2,int((t-10)*.3))
        m,n,r,total = casos[j][:4]
        k = min(total,1+int(total*((t-10)-j*10/3)/2.25))
        texto(im,520,325,'Función de Ackermann',76)
        texto(im,520,490,f'A({m}, {n}) = {r}',79,rosa)
        grafica(im,507,840,j,k)
        texto(im,507,1350,numero(k),144)
        texto(im,507,1500,'llamadas' if k!=1 else 'llamada',51,rosa)
    else:
        p = min(1,(t+.12)/2.85) if t<3 else min(1,(t-20)/4 if t<24 else (t-24)/5.4)
        k = max(1,round(total_final*p))
        titulo = '¿3 pasos o 10.307 llamadas?' if t<3 else ('El resto pasa a ser divisor' if t<24 else ('Dos formas de recurrir' if t<36 else 'El costo de la recursión'))
        texto(im,533,321,titulo,77,blanco,800,987)
        d.line((507,451,507,1395),'#514348',2)
        for c,nombre,color,formula in [(274,'Euclides',oro,f'MCD({x}, {y})'),(747,'Ackermann',rosa,'A(3, 4)')]:
            texto(im,c,465,nombre,58,color,750,415)
            texto(im,c,548,formula,39,blanco,550)
        barras(im,274,363,p*3)
        grafica(im,747,367,2,k)
        texto(im,274,1298,int(p*3),101,oro)
        texto(im,747,1298,numero(k),101,rosa,750,406)
        texto(im,274,1393,'divisiones' if int(p*3)!=1 else 'división',40)
        texto(im,747,1393,'llamadas' if k!=1 else 'llamada',40)
        if 20<=t<24:
            d.rounded_rectangle((45,617,1005,1215),30,'#211F23',oro,3)
            texto(im,94,700,'PYTHON   /   EUCLIDES',34,oro,700,830,True)
            for j,linea in enumerate(codigo):
                texto(im,87,809+79*j,linea,48,rosa if j==4 else blanco,0,870,True)
        elif t>=36:
            texto(im,274,1515,f'MCD = {divisor}',52,oro)
            texto(im,747,1482,f'A(3, 4) = {casos[-1][2]}',48,rosa)
            texto(im,747,1558,f'{casos[-1][4]/1e6:.3f} ms'.replace('.',','),45)
        else:
            if 30<=t<36:
                c = 274 if t<33 else 747
                d.rounded_rectangle((c-213,1220,c+213,1444),28,outline=oro if t<33 else rosa,width=3+int(3*(1+math.sin(4*t))))
            texto(im,274,1520,'Un resto menor',40,oro,600,415)
            texto(im,747,1520,'Llamadas anidadas',40,rosa,600,415)
    return im


total_final = casos[-1][3]
if __name__ == '__main__':
    with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','/tmp/mcd-musica.wav','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',salida],stdin=subprocess.PIPE) as proceso:
        for i in range(1350):
            proceso.stdin.write(cuadro(i).tobytes())
    if proceso.returncode:
        raise SystemExit(proceso.returncode)
