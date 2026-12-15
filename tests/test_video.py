import json
import math
import subprocess
from statistics import median
from pathlib import Path
import pytest
import numpy as np
import render as r


@pytest.mark.parametrize('j,pasos',list(enumerate([3,3,4])))
def test_euclides(j,pasos):
    """Compara el caso j con la biblioteca y verifica los pasos esperados, incluido el resto cero. No devuelve valor."""
    a,b,v,restos = r.datos['e'][j]
    traza = []
    assert r.mcd(a,b,traza) == v == math.gcd(a,b)
    assert traza == restos and len(traza)==pasos and traza[-1]==0
    if j==0:
        assert r.serie == [1071,462,147,21]


@pytest.mark.parametrize('j,esperado',list(enumerate([(2,3,9,44),(3,3,61,2432),(3,4,125,10307)])))
def test_ack(j,esperado):
    """Verifica el caso j contra la tupla esperada y la mediana guardada, sin exigir tiempos idénticos. No devuelve valor."""
    m,n,v,c,ns,muestras = r.casos[j]
    cuenta = [0]
    assert (m,n,v,c)==esperado
    assert r.ack(m,n,cuenta)==v and cuenta[0]==c
    assert ns==median(muestras) and len(muestras)==31
    if j==2:
        assert round(ns/1e6,3)==0.812


def test_formato():
    """Sin argumentos ni retorno, comprueba ambas pistas y sus duraciones en segundos."""
    v,a = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',r.salida]))['streams']
    assert (v['codec_name'],v['width'],v['height'],v['r_frame_rate'],v['nb_frames'])==('h264',1080,1920,'30/1','1350')
    assert a['codec_name']=='aac' and float(a['duration'])==float(v['duration'])==45


def test_planos(monkeypatch):
    """Intercepta con monkeypatch los textos de cada fotograma sin dibujarlos. Verifica el cierre y el código fijo. No devuelve valor."""
    lineas = []
    def registrar(im,x,y,s,*args,**kwargs):
        """Recibe la imagen, posición, texto y estilo de texto(), guarda la cadena y no devuelve valor."""
        lineas.append(str(s))
    monkeypatch.setattr(r,'texto',registrar)
    for i in range(1350):
        lineas.clear()
        assert (r.cuadro(i) is r.final)==(i>=1260)
        assert not any('inspirado en' in s.lower() for s in lineas)
        assert all((s in lineas)==(600<=i<720) for s in r.codigo)
    assert 'inspirado en' not in Path(r.__file__).read_text().lower()


def test_movimiento():
    """Sin parámetros ni retorno, verifica cambios en ambas gráficas desde el primer par de cuadros."""
    a,b = [np.asarray(r.cuadro(i)) for i in (0,1)]
    for x in [70,550]:
        assert np.any(a[670:1200,x:x+390]!=b[670:1200,x:x+390])
