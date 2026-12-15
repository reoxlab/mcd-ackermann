"""Composición original para este vídeo, dedicada al dominio público bajo CC0 1.0."""
import numpy as np
import wave


def componer():
    """Sin argumentos, escribe una mezcla mono a 48 kHz y devuelve nada. El fundido precede a la normalización eficaz."""
    sr = 48000
    mezcla = np.zeros(45 * sr)
    rng = np.random.default_rng(21)
    for i in range(120):
        acorde = [(50,57,60,65,69),(46,53,57,62,65),(48,55,58,64,67),(45,52,55,60,64)][i//8%4]
        inicio = i*18000
        t = np.arange(min(2*sr,len(mezcla)-inicio))/sr
        parte = mezcla[inicio:inicio+len(t)]
        for nota, amplitud, caida in [(acorde[[1,3,2,4,3,1,4,2][i%8]]+12,.21,4),
                                       (acorde[0]-12,.44 if i%4==0 else 0,1.9),
                                       *[(n,.082 if i%4==0 else 0,1.55) for n in acorde[1:]]]:
            fase = 2*np.pi*440*2**((nota-69)/12)*t
            parte += amplitud*(np.sin(fase)+.21*np.sin(2.003*fase))*np.exp(-caida*t)*(1-np.exp(-110*t))*np.minimum(1,(2-t)*20)
        if i%2==0:
            parte += .42*np.sin(2*np.pi*(48*t+2*(1-np.exp(-40*t))))*np.exp(-14*t)
        parte += rng.normal(size=len(t))*.035*np.exp(-43*t)
    mezcla[-sr:] *= np.linspace(1,0,sr)
    mezcla *= min(.1/np.std(mezcla),.85/max(abs(mezcla)))
    with wave.open('/tmp/mcd-musica.wav','wb') as f:
        f.setparams((1,2,sr,0,'NONE',''))
        f.writeframes((32767*mezcla).astype('<i2').tobytes())


if __name__ == '__main__':
    componer()
