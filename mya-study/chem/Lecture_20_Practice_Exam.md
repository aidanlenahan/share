# Chemistry Practice Exam: Lecture 20 — Rotational (Microwave) Spectroscopy and NMR

**Summary**

Rotational spectroscopy treats a molecule as a rigid rotor with moment of inertia I = µRₑ². Its levels, E_J = hBJ(J + 1), are not evenly spaced, but the allowed transitions (ΔJ = ±1, permanent dipole needed) give equally spaced lines 2B apart, from which bond lengths follow. Microwave ovens heat food by exciting the rotation of polar water. NMR spectroscopy detects nuclear spins (¹H, ¹³C) flipping in a magnetic field. Each spectrum gives three key pieces of information: chemical shift (environment), integration (how many H) and spin–spin coupling (neighbors).

- I = µRₑ²; E_J = hBJ(J + 1), B = h/8π²I; degeneracy 2J + 1; lines at 2B, 4B, 6B …
- Rotational spectra need a permanent dipole; the photon's angular momentum gives ΔJ = ±1
- Microwave oven: 2.45 GHz; hot spots λ/2 apart give an estimate of c
- NMR: spin up/down split by the field (radio frequency); shielding; TMS; δ in ppm
- Electronegative groups and sp² carbons deshield; effects add up; counting ¹³C signals
- Integration ∝ number of H; n neighbors give n + 1 lines (doublet 1:1, triplet 1:2:1, quartet 1:3:3:1)

## Rotations of Molecules

**1.** How are molecules treated in rotational spectroscopy?

- A. As rigid bodies that do not vibrate on the timescale of rotation, rotating about their center of gravity
- B. As flexible chains that vibrate during rotation
- C. As points with no size
- D. As rotating about one end
- E. As if electrons rotate but nuclei don't

**2.** What is the moment of inertia of a diatomic molecule?

- A. I = µ/Rₑ²
- B. I = m₁ + m₂
- C. I = µRₑ², where µ is the reduced mass and Rₑ the bond length
- D. I = ½µv²
- E. I = hB

**3.** What is the moment of inertia the rotational analogue of?

- A. Velocity
- B. Energy
- C. Charge
- D. Mass: it describes how difficult it is to induce rotation about an axis
- E. Frequency

**4.** In HCl, why does H effectively rotate about Cl?

- A. Because Cl is much heavier, µ ≈ the mass of H, so the light atom rotates about the heavy one.
- B. Because H is more electronegative
- C. Because Cl has more electrons
- D. Because the bond is ionic
- E. Because H has a dipole

**5.** What are the quantized rotational energies of a linear molecule?

- A. E_J = hBJ, J = 1, 2, 3, …
- B. E_J = hν(J + ½)
- C. E_J = –R_E/J²
- D. E_J = hBJ², J = 0, 1, 2, …
- E. E_J = (h²/8π²I)J(J + 1) = hBJ(J + 1), J = 0, 1, 2, …

**6.** What is the degeneracy of rotational level J?

- A. J
- B. 2J + 1
- C. J²
- D. 1 for all levels
- E. J + 1

**7.** The figure shows the lowest rotational levels. What are the energies of J = 1, 2 and 3 (in units of hB)?

![Rotational energy levels J = 0 to 4 with allowed absorptions](chem/img/l20/rot-levels.svg)

- A. 2, 6, 12
- B. 1, 2, 3
- C. 1, 4, 9
- D. 2, 4, 6
- E. 1.5, 2.5, 3.5

**8.** Are rotational energy levels evenly spaced?

- A. Yes, like a harmonic oscillator.
- B. Yes, every gap is 2B.
- C. No, they get closer together as J increases.
- D. No: because of the J(J + 1) term, the spacing increases with J.
- E. There is only one level.

**9.** What is the frequency of the J → J + 1 absorption?

- A. ν = B(J + 1)
- B. ν = 2BJ
- C. ν = BJ²
- D. ν = 2B(J + 1), so the lines are at 2B, 4B, 6B …
- E. ν = B/(J + 1)

**10.** What does a rotational spectrum look like, and what information does it give?

- A. A single line, giving the force constant
- B. Lines that get closer together, giving the ionization energy
- C. Equally spaced lines with spacing 2B; B gives I and therefore the bond length Rₑ
- D. Random lines, giving the dipole moment
- E. A continuous band, giving the temperature

**11.** In which region do rotational transitions occur?

- A. Far infrared and microwave
- B. Ultraviolet
- C. Visible
- D. X-ray
- E. FM radio

**12.** What is required for a molecule to absorb radiation in a rotational transition?

- A. A change in dipole moment during vibration
- B. Unpaired electrons
- C. A permanent dipole moment
- D. A π bond
- E. A center of symmetry

**13.** Why is a permanent dipole required?

- A. Because the molecule must be ionic
- B. Because nonpolar molecules cannot rotate
- C. Because the dipole adds mass
- D. Because only dipoles vibrate
- E. A rotating molecule with a permanent dipole looks like an oscillating dipole that light's oscillating electric field can interact with; with no dipole there is nothing that fluctuates as it rotates.

**14.** Which molecule shows a pure rotational (microwave) spectrum?

- A. N₂
- B. O₂
- C. HCl
- D. CO₂
- E. H₂

**15.** What is the origin of the selection rule ΔJ = ±1?

- A. Conservation of mass
- B. The Pauli principle
- C. The photon has angular momentum ("spin" 1), so the molecule's angular momentum must change by a corresponding amount.
- D. The molecule's dipole
- E. Hund's rule

**16.** What is the spacing between adjacent lines in a rotational spectrum?

- A. B
- B. 2B
- C. 4B
- D. hB
- E. It increases with J.

**17.** What is the frequency of the J = 2 → J = 3 absorption?

- A. 2B
- B. 4B
- C. 6B
- D. 12B
- E. 3B

**18.** If a molecule's bond length increases (same µ), what happens to its rotational constant B and its line spacing?

- A. Both increase.
- B. Both decrease (I = µRₑ² increases and B = h/8π²I decreases).
- C. B increases; the spacing decreases.
- D. Neither changes.
- E. B decreases; the spacing increases.

## The Microwave Oven

**19.** How does a microwave oven heat food?

- A. By exciting electronic transitions in food
- B. By breaking bonds in water
- C. By vibrating C–H bonds
- D. Microwaves excite rotations of polar water molecules; rotating molecules hit others and make them translate, turning the radiation into heat.
- E. By ionizing water

**20.** Why do microwave ovens have hot spots, and why do they rotate the food?

- A. Because the magnetron is uneven
- B. Because food absorbs only certain colors
- C. Because water is nonpolar
- D. Because standing waves form in the cavity, giving hot spots; rotating the food evens out the heating
- E. Because the microwaves travel at different speeds

**21.** In the chocolate experiment, hot spots are 8 cm apart in a 2.45 GHz microwave. What estimate of c does this give?

- A. 2.0 × 10⁸ m s⁻¹
- B. 1.96 × 10⁸ m s⁻¹
- C. 3.0 × 10⁸ m s⁻¹
- D. 3.1 × 10¹¹ m s⁻¹
- E. About 4 × 10⁸ m s⁻¹

## NMR Basics

**22.** Which nuclei are described in the lecture as having spin ±½?

- A. ¹²C and ¹⁶O
- B. All nuclei
- C. ¹⁴N and ¹⁶O
- D. Only ¹²C
- E. ¹H and ¹³C

**23.** What happens to nuclear spin states in a magnetic field?

- A. Up and down spins stay degenerate.
- B. All spins flip to "down."
- C. The degeneracy is removed; the energy difference is proportional to the field strength and corresponds to the FM radio frequency region.
- D. The energy difference corresponds to X-rays.
- E. The spins disappear.

**24.** Why is ¹H NMR the most widely used NMR technique?

- A. ¹H is about 100% abundant and the technique is very sensitive.
- B. ¹H has spin 1.
- C. ¹H is radioactive.
- D. ¹H needs no magnetic field.
- E. ¹H is the heaviest nucleus.

**25.** If the energy difference depended only on the applied magnetic field, why would NMR be much less useful?

- A. Because the signals would be too strong
- B. Because all protons in a molecule would resonate at the same frequency
- C. Because the field would destroy the molecule
- D. Because only carbon would be detected
- E. Because spins would not flip

## Chemical Shift

**26.** What causes protons in different environments to resonate at different frequencies?

- A. Different numbers of neutrons
- B. Different masses of the protons
- C. Electrons around the nucleus set up an internal magnetic field that opposes (shields) the applied field, so each proton feels a slightly different field
- D. Different temperatures
- E. Different vibrational frequencies

**27.** How do electronegative substituents affect the protons near them?

- A. They increase electron density, so the protons are more shielded.
- B. They have no effect.
- C. They make the protons radioactive.
- D. They reduce electron density around the H atoms, so the protons experience a greater magnetic field (deshielded, larger δ).
- E. They remove the protons.

**28.** What is the internal standard for ¹H NMR, and what is its chemical shift?

- A. Chloroform, δ = 0.0 ppm
- B. Water, δ = 0.0 ppm
- C. Benzene, δ = 7.3 ppm
- D. Tetramethylsilane, (CH₃)₄Si (TMS), δ = 0.0 ppm
- E. Ethanol, δ = 1.0 ppm

**29.** What is the definition of the chemical shift?

- A. δ = ν – ν_ref in Hz
- B. δ = [(ν – ν_ref)/ν_ref] × 10⁶ ppm
- C. δ = ν/ν_ref
- D. δ = (ν_ref – ν) × 10⁶
- E. δ = B₀/ν

**30.** Why is the chemical shift (δ) used instead of the frequency?

- A. Because frequencies cannot be measured
- B. Because δ is in Hz
- C. Because δ depends on the magnet
- D. Because δ is larger
- E. Because δ is dimensionless and does not depend on the size of the magnetic field, so it is the same on different spectrometers

**31.** Unlike IR, the frequency of an NMR transition depends on the instrument. Why?

- A. Because the splitting is proportional to the strength of the spectrometer's magnet
- B. Because NMR uses visible light
- C. Because the sample changes
- D. Because IR depends on the magnet too
- E. Because TMS changes

**32.** A proton resonates 1200 Hz from TMS on a 400 MHz spectrometer. What is δ?

- A. 1.2 ppm
- B. 3.0 ppm
- C. 0.33 ppm
- D. 4.8 ppm
- E. 300 ppm

**33.** That proton is measured on a 600 MHz spectrometer. What happens?

- A. δ is still 3.0 ppm, but the shift from TMS becomes 1800 Hz.
- B. δ becomes 4.5 ppm.
- C. δ becomes 2.0 ppm.
- D. The shift from TMS stays 1200 Hz.
- E. The signal disappears.

**34.** Rank the methyl protons from least to most shielded: CH₃F, CH₃OCH₃, CH₃N(CH₃)₂, CH₃CH₃, Si(CH₃)₄.

- A. Si(CH₃)₄ < CH₃CH₃ < CH₃N(CH₃)₂ < CH₃OCH₃ < CH₃F
- B. CH₃CH₃ < CH₃F < CH₃OCH₃ < Si(CH₃)₄ < CH₃N(CH₃)₂
- C. All are equally shielded.
- D. CH₃OCH₃ < CH₃F < CH₃CH₃ < Si(CH₃)₄ < CH₃N(CH₃)₂
- E. CH₃F (4.3) < CH₃OCH₃ (3.2) < CH₃N(CH₃)₂ (2.2) < CH₃CH₃ (0.9) < Si(CH₃)₄ (0.0)

**35.** CHCl₃ appears at δ 7.3, CH₂Cl₂ at 5.3 and CH₃Cl at 3.1. What does this show?

- A. Chlorine shields protons.
- B. The effect of substituents is cumulative: more electronegative groups means more deshielding.
- C. Chemical shift depends only on the number of H.
- D. Carbon atoms cause the shifts.
- E. Only the first Cl has an effect.

**36.** Why do benzene (δ 7.3) and ethylene (δ 5.3) protons appear downfield of ethane protons (δ 0.9)?

- A. Because protons attached to sp² carbons are less shielded than those attached to sp³ carbons
- B. Because benzene is heavier
- C. Because ethane is polar
- D. Because sp³ carbons are more electronegative
- E. Because benzene has more H

## Counting Signals

**37.** How many ¹³C NMR signals does benzene give, and how many does fluorobenzene (C₆H₅F) give?

- A. 6 and 6
- B. 1 and 6
- C. 1 and 4
- D. 6 and 1
- E. 2 and 3

**38.** How many ¹³C signals does 1,4-difluorobenzene (para) give?

- A. 1
- B. 4
- C. 3
- D. 6
- E. 2

**39.** How many ¹³C signals does 1,3-difluorobenzene (meta) give?

- A. 2
- B. 3
- C. 6
- D. 4
- E. 1

**40.** How many signals (different proton environments) appear in the ¹H NMR spectrum of ethanol, CH₃CH₂OH, and what is their integration ratio?

- A. 2; 3:3
- B. 3; 3:2:1
- C. 6; 1:1:1:1:1:1
- D. 3; 1:1:1
- E. 1; 6

## Integration and Coupling

**41.** What does the integration (area under a peak) tell you?

- A. The chemical shift
- B. The number of neighboring protons
- C. The magnetic field strength
- D. The molar mass
- E. The number of protons responsible for the signal (area is directly proportional to it)

**42.** Between which protons is coupling (splitting) observed?

- A. Between chemically equivalent protons only
- B. Only between protons and carbon
- C. Between all protons in the molecule
- D. Only between protons on the same carbon
- E. Between chemically inequivalent adjacent protons; coupling is not observed between equivalent nuclei

**43.** The figure shows splitting patterns. Which pattern does a signal show if it has an adjacent CH₂ group (two equivalent neighboring H)?

![Singlet, doublet 1:1, triplet 1:2:1 and quartet 1:3:3:1](chem/img/l20/splitting.svg)

- A. Singlet
- B. Doublet 1:1
- C. Quartet 1:3:3:1
- D. Triplet 1:2:1
- E. Quintet

**44.** Why does an adjacent CH₃ group split a signal into a 1:3:3:1 quartet?

- A. Because CH₃ has three carbons
- B. Because the three neighboring spins can be arranged as 3 down (1 way), 2 down 1 up (3 ways), 1 down 2 up (3 ways) or 3 up (1 way), giving four different local fields in a 1:3:3:1 ratio
- C. Because of the chemical shift
- D. Because of integration
- E. Because CH₃ is electronegative

**45.** The figure shows a ¹H NMR spectrum: a quartet at δ 3.5 (2H) and a triplet at δ 1.5 (3H). Which compound fits?

![1H NMR: quartet at 3.5 ppm (2H) and triplet at 1.5 ppm (3H)](chem/img/l20/nmr-ethyl.svg)

- A. CH₃CH₂Cl (chloroethane)
- B. CH₃Cl
- C. CH₃OCH₃
- D. CH₃CH₃
- E. CH₂Cl₂

**46.** In the same spectrum, why is the CH₂ quartet at higher δ than the CH₃ triplet?

![1H NMR: quartet at 3.5 ppm (2H) and triplet at 1.5 ppm (3H)](chem/img/l20/nmr-ethyl.svg)

- A. Because CH₂ has fewer H
- B. Because the CH₂ is next to the CH₃
- C. Because CH₂ protons are attached to an sp² carbon
- D. Because quartets always appear downfield
- E. Because the CH₂ is attached directly to the electronegative Cl, so its protons are more deshielded

**47.** At high resolution, what are the patterns in the ¹H spectrum of ethanol (CH₃CH₂OH), per the lecture?

- A. CH₃ triplet; CH₂ doublet of quartets; OH triplet
- B. CH₃ quartet; CH₂ triplet; OH singlet
- C. All singlets
- D. CH₃ doublet; CH₂ triplet; OH doublet
- E. CH₃ triplet; CH₂ singlet; OH quartet

**48.** What are the three most important pieces of information from a basic NMR spectrum?

- A. Mass, charge and color
- B. Chemical shift (different environments), integration (number of nuclei in each) and spin–spin coupling (neighboring groups)
- C. Wavelength, frequency and intensity
- D. Bond length, bond angle and dipole moment
- E. Melting point, boiling point and density

## Review

**49.** Which statement is FALSE?

- A. Rotational lines are equally spaced by 2B.
- B. Microwave heating works because water is polar.
- C. NMR frequencies depend on the spectrometer's magnet.
- D. Electronegative groups shield nearby protons (lower δ).
- E. An adjacent CH group splits a signal into a 1:1 doublet.

**50.** A ¹H NMR signal appears at δ 9.5. Using the lecture's chemical-shift tables, which type of proton is it most likely?

- A. H on an alkyl carbon, H–C–R (0.9–1.8 ppm)
- B. H on a carbon bonded to O, H–C–O (3.3–3.7 ppm)
- C. An aldehyde H, H–C(=O) (9–10 ppm)
- D. An aromatic H, H–Ar (6.5–8.5 ppm)
- E. A vinyl H, C=C–H (4.5–6.5 ppm)

## Answer Key

**1. A.** Molecules are treated as rigid bodies that don't vibrate on the timescale of rotation. They rotate about their center of gravity.

**2. C.** For a diatomic, I = µRₑ², where µ = m₁m₂/(m₁ + m₂) and Rₑ is the bond length. Rotational energy is E = ½Iω².

**3. D.** The moment of inertia is the rotational analogue of mass: it describes how hard it is to set an object rotating about an axis, just as mass relates kinetic energy to speed.

**4. A.** If one atom is very heavy, µ is about the mass of the lighter atom, so the light atom rotates about the heavy one.

**5. E.** E_J = (h²/8π²I)J(J + 1) = hBJ(J + 1), with J = 0, 1, 2, … and B = h/8π²I, the rotational constant.

**6. B.** Each rotational level is 2J + 1 degenerate. For example, J = 2 is 5-fold degenerate.

**7. A.** J(J + 1): J = 1 → 2; J = 2 → 6; J = 3 → 12 (in units of hB). J = 0 is 0.
C uses J²; D uses 2J.

**8. D.** The J(J + 1) term makes the gaps grow: 2, 4, 6, 8 hB. They are not evenly spaced, unlike harmonic vibrational levels.

**9. D.** E_{J+1} – E_J = hB[(J + 1)(J + 2) – J(J + 1)] = 2hB(J + 1), so ν = 2B(J + 1). The lines appear at 2B, 4B, 6B, …

**10. C.** The ΔJ = ±1 lines are equally spaced by 2B. Measuring B gives I = h/8π²B, and with µ known, the bond length Rₑ.

**11. A.** Rotational spacings are small and correspond to far infrared and microwave radiation.

**12. C.** A molecule must have a permanent dipole moment to absorb in a rotational transition (gross selection rule).

**13. E.** Light interacts with an oscillating electric dipole. A rotating molecule with a permanent dipole looks like one, a "handle" to stir the field. A nonpolar molecule shows no fluctuation as it rotates, so light can't excite its rotation.

**14. C.** HCl is polar (permanent dipole).
- N₂, O₂ and H₂ are homonuclear (no dipole).
- CO₂ is linear and symmetric (no dipole).

**15. C.** A photon carries angular momentum ("spin" 1). To conserve angular momentum, the molecule's rotational angular momentum must change by one unit: ΔJ = ±1.

**16. B.** Adjacent lines at 2B(J + 1) and 2B(J + 2) differ by 2B: equally spaced lines.

**17. C.** ν = 2B(J + 1) with J = 2 → 6B.
D (12B) is the energy of the J = 3 level, not the transition.

**18. B.** Longer Rₑ means larger I = µRₑ², so B = h/8π²I is smaller and the line spacing (2B) is smaller.

**19. D.** Water is polar, so microwaves excite its rotations. The rotating molecules collide with others, making them translate, which converts the radiation into heat.

**20. D.** Standing waves form inside the cavity, creating fixed hot spots. That is why the food is rotated, to even out the heating.

**21. E.** Hot spots are half a wavelength apart: λ = 2 × 8 cm = 0.16 m.
c = νλ = (2.45 × 10⁹ Hz)(0.16 m) = 3.9 × 10⁸ ≈ 4 × 10⁸ m s⁻¹, "not a bad estimate for a simple experiment."

**22. E.** ¹H and ¹³C nuclei have spin ±½ ("up" and "down," α and β), like tiny magnets pointing in opposite directions.

**23. C.** With no field, up and down have the same energy. A magnetic field removes the degeneracy. ΔE is proportional to the field strength and falls in the FM radio frequency region.

**24. A.** ¹H is about 100% abundant, and the technique is very sensitive.

**25. B.** If ΔE depended only on the applied field, every proton in a molecule would resonate at the same frequency, and the spectrum would show nothing about structure.

**26. C.** Circulating electrons set up a field B′ that opposes the applied field B₀ and reduces the field at the nucleus (shielding). Different environments are shielded differently, so they resonate at different frequencies.

**27. D.** Electronegative substituents pull electron density away from nearby H atoms. Less shielding means the protons feel a greater field and appear at a larger δ (deshielded).

**28. D.** Tetramethylsilane, (CH₃)₄Si (TMS), is the internal standard, set at δ = 0.0 ppm. Its protons are among the most shielded.

**29. B.** δ = [(ν – ν_ref)/ν_ref] × 10⁶, in parts per million.

**30. E.** δ is dimensionless and independent of the magnetic field strength, so it is a constant for a given proton on any spectrometer.

**31. A.** The NMR splitting is proportional to the magnet's field strength, so the absolute frequency depends on the instrument. That is why NMR needs an internal reference and the δ scale. IR frequencies don't depend on the instrument.

**32. B.** δ = (1200 Hz / 400 × 10⁶ Hz) × 10⁶ = 3.0 ppm.

**33. A.** δ doesn't change (3.0 ppm). The shift in hertz scales with the spectrometer frequency: 3.0 × 600 = 1800 Hz.

**34. E.** The more electronegative the substituent, the less shielded the protons:
F (4.3) > O (3.2) > N (2.2) > C (0.9) > Si (0.0).
A has the order reversed.

**35. B.** Each extra Cl pulls more electron density away: CH₃Cl 3.1 → CH₂Cl₂ 5.3 → CHCl₃ 7.3 ppm. The effect of substituents is cumulative.

**36. A.** Protons attached to sp² carbons (benzene 7.3, ethylene 5.3) are less shielded than those on sp³ carbons (ethane 0.9).

**37. C.** All six carbons of benzene are equivalent, so 1 signal. Fluorobenzene has four kinds of carbon (C–F, ortho, meta, para), so 4 signals.

**38. E.** In 1,4-difluorobenzene the two C–F carbons are equivalent and the four C–H carbons are equivalent: 2 signals.

**39. D.** 1,3-Difluorobenzene has a mirror plane through C2 and C5. The C–F carbons (C1/C3), C2, C4/C6 and C5 give 4 signals. This matches the lecture's slide.

**40. B.** Ethanol has three environments, CH₃, CH₂ and OH, with integration 3 : 2 : 1 (low resolution shows three peaks in this ratio).

**41. E.** The relative area under a peak (integration) is directly proportional to the number of protons giving that signal.

**42. E.** The splitting depends on the number of chemically inequivalent adjacent protons. Coupling is not observed between equivalent nuclei.

**43. D.** Two equivalent neighbors can be ↑↑ (1 way), ↑↓ (2 ways) or ↓↓ (1 way): three local fields in a 1 : 2 : 1 ratio, a triplet. (n neighbors → n + 1 lines.)

**44. B.** Three equivalent neighbors give four combinations of their spins, with 1, 3, 3 and 1 ways to arrange them. The signal splits into four lines with intensities 1 : 3 : 3 : 1.

**45. A.** A 2H quartet means a CH₂ next to a CH₃. A 3H triplet means a CH₃ next to a CH₂. Together that is an ethyl group. The CH₂ at 3.5 ppm is next to an electronegative atom: CH₃CH₂Cl fits.
CH₃Cl, CH₃OCH₃, CH₃CH₃ and CH₂Cl₂ each give a single singlet.

**46. E.** The CH₂ is bonded directly to Cl, which pulls electron density away and deshields it (higher δ). The CH₃ is one carbon further away, so it is more shielded.

**47. A.** At high resolution:
- CH₃: triplet (coupled to CH₂).
- CH₂: a doublet of quartets (coupled to CH₃ and OH).
- OH: triplet (coupled to CH₂).

**48. B.** The three key pieces of information:
1. **Chemical shift:** the number of different environments.
2. **Integration:** the number of nuclei in each environment.
3. **Spin–spin coupling:** information about neighboring groups.

**49. D.** False: electronegative groups deshield nearby protons (reduce the electron density around them), so δ increases. A, B, C and E are true.

**50. C.** Aldehyde protons appear at δ 9–10, far downfield. Only carboxylic acid OH (10–13) comes close, and it is not an option. Aromatic H are 6.5–8.5, vinyl H 4.5–6.5, H–C–O 3.3–3.7 and alkyl H 0.9–1.8.

## Must Memorize

### Rotational (microwave) spectroscopy

| Quantity | Expression |
|---|---|
| Moment of inertia (diatomic) | **I = µRₑ²**, µ = m₁m₂/(m₁ + m₂) |
| Rotational energy | **E_J = hBJ(J + 1)**, J = 0, 1, 2 … |
| Rotational constant | **B = h/8π²I** |
| Degeneracy | **2J + 1** |
| Absorption J → J + 1 | **ν = 2B(J + 1)** → lines at 2B, 4B, 6B … (spacing **2B**) |

- Levels (×hB): 0, **2, 6, 12, 20**: not evenly spaced (spacing grows).
- Requires a **permanent dipole** (HCl yes; N₂, O₂, H₂, CO₂ no). **ΔJ = ±1** (the photon has spin 1).
- Region: **far IR / microwave**. Gives **bond lengths** (B → I → Rₑ).
- **Microwave oven**: rotates polar H₂O → collisions → heat. Standing waves → hot spots **λ/2** apart; 2.45 GHz with 8 cm spots → c ≈ 4 × 10⁸ m/s.

### Spectroscopy summary

| Transition | Region | Requirement |
|---|---|---|
| Electronic | UV-vis | — |
| Vibrational | IR | **Dipole change**, Δv = ±1 |
| Rotational | Microwave | **Permanent dipole**, ΔJ = ±1 |
| Nuclear spin (NMR) | **FM radio** | Magnetic field; ¹H, ¹³C spin ½ |

### NMR

- ΔE ∝ field strength, so frequency depends on the magnet → use **δ = [(ν – ν_ref)/ν_ref] × 10⁶ ppm** (dimensionless, instrument-independent) vs **TMS (δ 0)**.
- **Shielding**: circulating electrons oppose B₀. **Electronegative groups deshield (higher δ)**; the effect is **cumulative**; **sp² C–H** is deshielded vs sp³.

| Methyl compound | δ (ppm) | | Chlorides | δ |
|---|---|---|---|---|
| CH₃F | 4.3 | | CHCl₃ | 7.3 |
| CH₃OCH₃ | 3.2 | | CH₂Cl₂ | 5.3 |
| CH₃N(CH₃)₂ | 2.2 | | CH₃Cl | 3.1 |
| CH₃CH₃ | 0.9 | | Benzene H | 7.3 |
| Si(CH₃)₄ (TMS) | 0.0 | | Ethylene H | 5.3 |

- **Integration** ∝ number of H (ethanol 3 : 2 : 1).
- **Coupling**: n equivalent neighboring H (on adjacent, inequivalent carbons) → **n + 1 lines** (Pascal's triangle): CH → doublet 1:1; CH₂ → triplet 1:2:1; CH₃ → quartet 1:3:3:1. Equivalent protons don't split each other.
- **Ethyl group** = 2H quartet + 3H triplet (CH₃CH₂Cl: 3.5 q, 1.5 t). Ethanol (high resolution): CH₃ t, CH₂ doublet of quartets, OH t.
- ¹³C signals: benzene 1; C₆H₅F 4; p-C₆H₄F₂ 2; m-C₆H₄F₂ 4; o-C₆H₄F₂ 3.
- **Three NMR clues**: chemical shift (environments), integration (how many), coupling (neighbors). Application: **MRI**.
- Shift ranges (ppm): alkyl H–C–R 0.9–1.8 · H–C–C=O 2.1–2.5 · H–C–O 3.3–3.7 · H–C–Cl 3.1–4.1 · vinyl 4.5–6.5 · aromatic 6.5–8.5 · **aldehyde 9–10** · **COOH 10–13**.

![Splitting patterns](chem/img/l20/splitting.svg)
