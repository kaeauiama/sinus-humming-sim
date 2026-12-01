"""Can the maxillary sinus be seen in the sound that comes out of the nose while humming?

Uses the 1D vocal/nasal tract of tools/ostium_pressure.py (lips closed, nose open; ported from sinus-rescue) and
computes the sound radiated from the nostrils, |omega * U_nostril| for a fixed glottal source, as a function of
frequency. Compares cases in dB against the reference (both maxillary ostia open):
  - both maxillary ostia closed, one side closed (half the sinus volume on the lumped two-sided tube),
  - nasal congestion (nasal cavity cross-section 2.5 -> 1.2 cm2 from the port to the front), which a person can feel,
  - the sharpness of the sinus resonance (Q 2 / 4 / 10 / 20; not known, the losses of the ostium and the mucosa).
The maxillary sinus here is the fictional one of the pages (12.75 mL, ostium 2.8 mm across, 2.1 mm long, per side),
not the 15 mL / 4 mm2 / 6 mm of ostium_pressure.py, whose resonance sits near 320 Hz instead of ~580 Hz.
Writes results/nasal_spectrum.json and prints a summary.  Run: python tools/nasal_spectrum.py
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ostium_pressure as op

D, L, V = 2.8e-3, 2.1e-3, 12.75e-6          # per side
AREA = np.pi * D ** 2 / 4

def maxillary(q, sides=2):
    return op.Sinus('maxillary', sides * V, sides * AREA, L, q=q)

def chain(max_sinus, nasal_area=2.5):
    """nasal_chain of ostium_pressure.py with a chosen maxillary sinus (None = ostia closed) and nasal cross-section."""
    A = nasal_area * op.CM2
    ch = op.tube(1 * op.CM, 1.0 * op.CM2, op.LOSS_NASAL)
    ch += op.tube(2.5 * op.CM, A, op.LOSS_NASAL) + [('sinus', op.SPHENOID)]
    ch += op.tube(3.0 * op.CM, A, op.LOSS_NASAL)
    if max_sinus is not None: ch += [('sinus', max_sinus)]
    ch += op.tube(3.0 * op.CM, A, op.LOSS_NASAL)
    ch += op.tube(0.75 * op.CM, 1.2 * op.CM2, op.LOSS_NASAL) + [('wall', 5 * op.CM2)] + op.tube(0.75 * op.CM, 1.2 * op.CM2, op.LOSS_NASAL)
    return ch

def radiated(nasal, f):
    zr = op.radiation(1.2 * op.CM2, f)
    z_or = op.zin(op.ORAL_M, 1e14, f)
    z_na = op.zin(nasal, zr, f)
    z_gl = op.zin(op.PHARYNX, op.parallel(z_or, z_na), f)
    u_gl = op.GLOTTAL_R / (op.GLOTTAL_R + z_gl); p_gl = u_gl * z_gl
    _, p_j = op.forward(op.PHARYNX, p_gl, u_gl, f)
    _, p_end = op.forward(nasal, p_j, p_j / z_na, f)
    return abs(2 * np.pi * f * p_end / zr)

def spectrum_db(nasal, F):
    return 20 * np.log10(np.array([radiated(nasal, f) for f in F]))

def feature(d, F):
    """largest |dB| change, its frequency and the band where |change| > 1 dB"""
    i = int(np.argmax(np.abs(d))); band = F[np.abs(d) > 1.0]
    return {'max_db': round(float(d[i]), 2), 'at_hz': int(F[i]),
            'band_1db_hz': [int(band.min()), int(band.max())] if len(band) else None}

def main():
    F = np.arange(80, 2001, 5)
    s = maxillary(4.0)
    f0 = 1 / (2 * np.pi * np.sqrt(s.mass * s.compliance))
    print(f'maxillary resonance (fictional sinus, both sides lumped): {f0:.0f} Hz')
    ref = {q: spectrum_db(chain(maxillary(q)), F) for q in (2.0, 4.0, 10.0, 20.0)}
    closed = spectrum_db(chain(None), F)
    out = {'what': 'dB change of the sound radiated from the nostrils, humming [m] (tools/nasal_spectrum.py)',
           'f0_hz': round(f0), 'freqs_hz': F.tolist(), 'cases': {}}
    print('\ncase                                   largest change   at      band with |change| > 1 dB')
    def show(name, d):
        ft = feature(d, F); out['cases'][name] = {**ft, 'db': np.round(d, 2).tolist()}
        b = f"{ft['band_1db_hz'][0]}-{ft['band_1db_hz'][1]} Hz" if ft['band_1db_hz'] else '-'
        print(f'{name:38s} {ft["max_db"]:+7.2f} dB  {ft["at_hz"]:5d} Hz   {b}')
    for q in (2.0, 4.0, 10.0, 20.0):
        show(f'both ostia closed, Q {q:g}', closed - ref[q])
    show('one side closed, Q 4', spectrum_db(chain(maxillary(4.0, sides=1)), F) - ref[4.0])
    show('one side closed, Q 10', spectrum_db(chain(maxillary(10.0, sides=1)), F) - ref[10.0])
    show('nasal congestion 2.5 -> 1.2 cm2, Q 4', spectrum_db(chain(maxillary(4.0), 1.2), F) - ref[4.0])
    show('nasal congestion 2.5 -> 1.8 cm2, Q 4', spectrum_db(chain(maxillary(4.0), 1.8), F) - ref[4.0])
    out['reference_db'] = np.round(ref[4.0], 2).tolist()
    # what a hum at a fixed pitch sees: the change at its harmonics only
    print('\nchange at the harmonics of a steady hum (both ostia closed, Q 4 / Q 10):')
    for fh in (110, 150, 220):
        hs = [h for h in range(fh, 1500, fh)]
        a = [(h, closed[np.argmin(abs(F - h))] - ref[4.0][np.argmin(abs(F - h))], closed[np.argmin(abs(F - h))] - ref[10.0][np.argmin(abs(F - h))]) for h in hs]
        big = [x for x in a if max(abs(x[1]), abs(x[2])) > 0.5]
        print(f'  f0 {fh} Hz: ' + (', '.join(f'{h} Hz {x:+.1f}/{y:+.1f} dB' for h, x, y in big) if big else 'no harmonic changes by more than 0.5 dB'))
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'nasal_spectrum.json')
    json.dump(out, open(path, 'w', encoding='utf-8'))
    print('wrote', path)

if __name__ == '__main__':
    main()
