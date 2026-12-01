# Can the maxillary sinus be seen in the sound from the nose while humming? (2026-11-25)

`python tools/nasal_spectrum.py` → results/nasal_spectrum.json. 1D vocal/nasal tract of tools/ostium_pressure.py
(lips closed, nose open, left and right lumped; ported from sinus-rescue), sound radiated from the nostrils
|ω U_nostril| for a fixed glottal source. Maxillary sinus = the fictional one of the pages (12.75 mL, ostium 2.8 mm
across and 2.1 mm long, per side) as a Helmholtz side branch 5.5 cm from the velopharyngeal port; resonance 524 Hz.
The sharpness Q of the sinus is not known; Dang & Honda (1996) model both maxillary sinuses as one resonator at
552 Hz with a 108 Hz bandwidth (Q ≈ 5), close to the Q 4 used here.

## Model

Change of the radiated sound against both ostia open (dB):

| case | largest change | at | band with \|change\| > 1 dB |
|---|---|---|---|
| both ostia closed, Q 2 | +6.0 | 1180 Hz | 320–1730 Hz |
| both ostia closed, Q 4 | +5.8 | 1170 Hz | 215–1750 Hz |
| both ostia closed, Q 10 | +10.5 | 530 Hz | 205–1760 Hz |
| both ostia closed, Q 20 | +15.3 | 525 Hz | 205–1760 Hz |
| one side closed, Q 4 | +4.6 | 525 Hz | 450–1345 Hz |
| one side closed, Q 10 | +11.5 | 525 Hz | 470–1345 Hz |
| nasal congestion, cross-section 2.5 → 1.8 cm², Q 4 | −5.7 | 1315 Hz | 265–1945 Hz |
| nasal congestion, 2.5 → 1.2 cm², Q 4 | −12.4 | 1350 Hz | 235–2000 Hz |

Shape (Q 4, both closed minus open): about 0 dB below 450 Hz, a rise starting at the sinus resonance (+3.5 dB at
500 Hz, +5.0 at 525, +5.7 at 550), then a plateau of +4.4 to +5.7 dB up to ~1250 Hz, back to 0 to −2 dB at 1350–1700
Hz. Nasal congestion instead lowers everything from ~300 Hz up without a step (−1.6 dB at 350, −3 at 525, −5 at 1200).

At the harmonics of a steady hum (both closed, Q 4 / Q 10): f0 110 Hz: 440 Hz +0.6/−0.6, 550 Hz +5.7/+9.5,
660 Hz +4.8/+5.2 dB; f0 150 Hz: 450 Hz +0.8/−0.6, 600 Hz +5.4/+6.5 dB; f0 220 Hz: 440 Hz +0.6/−0.6, 660 Hz +4.8/+5.2 dB.

### Reading

- **With the ostia open, the nose radiates 4–6 dB less between the sinus resonance and ~1.3 kHz**, and the edge of
  this dip is the sinus's own antiresonance (a "zero"). The two ostia together are wide enough (12 mm²) to act as a
  shunt on the nasal passage over a broad band above the resonance, not only at it.
- In size, the effect is of the same order as a noticeable change of nasal congestion, but different in shape: the
  sinus gives a step (zero) at its resonance; congestion tilts the whole spectrum above ~300 Hz.
- A steady hum samples the spectrum only at its harmonics (every 110–220 Hz), coarser than the ~100 Hz width of the
  zero. A slow glide (siren) samples every frequency; comparing recordings needs the same distance, loudness and
  glide.
- What the model leaves out: the two nasal passages separately (the real effect per side), sound radiated through the
  cheeks and lips at low frequencies, the other sinuses (frontal zeros 630–2060 Hz in Dang & Honda overlap this band),
  and the tract losses, which set how deep the zero is. The dB values are model values for this fictional anatomy.

## Measurements in the literature (from Dang & Honda 1996, text of the ATR report / JASA paper)

- Dang & Honda (3 subjects, probe microphone in the nasal cavity, decongested, one nostril closed): maxillary-sinus
  zeros at 1100/890, 630/580 and 530/510 (and 400) Hz (left/right). Across sinuses: sphenoid 750–1900 Hz, maxillary
  400–1100 Hz, frontal 630–2060 Hz; strong individual differences and left-right asymmetry. In their 4-resonator
  model, the maxillary sinuses lower the first nasal formant by 72 Hz.
- Earlier work quoted there: Koyama (1966) recorded nasal sounds with and without blocking the maxillary ostia in 8
  people; the spectral valleys moved within 400–1000 Hz. Masuda (1992) did the same in 13 people and put the maxillary
  zero at 1–2 kHz. Maeda (1982) needed a cavity antiresonance near 450 Hz to synthesise natural nasals.
- So the sinus zeros are measurable, but with a probe inside the nose or by deliberately blocking the ostia; whether
  a phone microphone in front of the nose sees a day-to-day change is untested.

## For a self-recording tool

- Reference bands to mark: maxillary 400–1100 Hz (measured; model 525 Hz for the fictional sinus), frontal
  630–2060 Hz, sphenoid 750–1900 Hz.
- Useful comparisons: the same person, the same microphone and distance, a glide over the same range, several takes of
  each condition (to see the take-to-take spread before reading a difference); conditions like "usual", "blocked
  nose (felt)", "one nostril closed by a finger" (each nasal passage alone).
- Not a test of whether a sinus is open: the expected change (≈5 dB) is of the size of take-to-take differences of
  an untrained recording, and congestion changes the same band.
