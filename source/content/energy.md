=== plan | exam | The final exam plan | What the lecturer published: topics and marks | Final exam marks distribution (Moodle)
::: rule Final exam, 40 marks
| Question | Part | Topic | Marks | Study it here |
|---|---|---|---|---|
| **1** (10) | A | Magnetism | 3 | [Lecture 1](#lec1), [Sheets 1 and 2](#sheet1) |
| | B | Induction machine | 7 | [Lecture 4](#lec4), [Lecture 5](#lec5) |
| **2** (15) | A | Magnetism | 4 | [Lecture 1](#lec1) |
| | B | Magnetism | 3 | [Lecture 1](#lec1) |
| | C | Synchronous machine | 8 | [Lecture 6](#lec6), [Sheet 9](#sheet9) |
| **3** (15) | A | Induction machine | 7 | [Lecture 4](#lec4), [Sheets 6 to 8](#sheet6) |
| | B | DC machine | 8 | [Lecture 7](#lec7) |
:::
::: watch Transformers are excluded
The published plan says **transformers, ideal and practical, are not in the final**. Everything else is included. Lectures 2 and 3 and Sheets 3, 4 and 5 are kept here for completeness, but study them last. **Careful**: hysteresis and Faraday's law are in the Lecture 2 file, and both came in past finals, so do not skip those two.
:::
So the marks are: magnetism 10, induction machine 14, synchronous 8, DC 8.

::: rule How the lecturer says to prepare
Solve the lecture examples, the sheets, the quizzes and the posted exams. All of them are solved on this site.
:::

## What came in the last three finals
| Topic | Fall 2025 | Fall 2024 | Fall 2023 |
|---|---|---|---|
| Magnetism | square core with a gap: gap area, length, $H$ | T-shape, split flux: $H$ | three arms, split flux: $B$ |
| Faraday | find the time | find the final flux | find the time |
| Theory | **hysteresis loop** with 3 names | | |
| IM | full circuit + efficiency, equal losses + slip, power flow drawing | slip, $P_m$, $P_g$, full circuit | equivalent circuit drawing, power flow drawing, full circuit, speeds |
| Synchronous | $E_f$, new $I_a$, power factor, torque | the same four steps | $E_f$, $P_{max}$, rating |
| DC | **shunt** motor + drawing | lap winding + **series** drawing | shunt + **separately excited** drawing |

::: tip Drawings give easy marks
Expect to draw at least one of these: hysteresis loop, IM equivalent circuit, IM power flow, a DC machine connection. Practise them until you can draw each in one minute with all the names.
:::

## Course conventions (use these to match the marking)
::: rule The house rules
1. Round to **two decimals** and always write the **unit**. The unit alone is worth 0.5 in most parts.
2. $1\text{ hp}=746$ W and $\mu_0=4\pi\times10^{-7}$ H/m.
3. Air gap: $A_g=1.1\,A_c$ **unless the question says neglect fringing**.
4. Three phase, connection not mentioned: take **star (Y)**. In Y divide **every** voltage by $\sqrt3$. In Δ use it as it is.
5. The only exception: $I_a=\dfrac{S_r}{\sqrt3V_t}$ in the synchronous machine always takes the line voltage as it is.
6. $|I_1|=|I_0|+|I_2'|$, adding sizes.
:::
::: watch Three places where the course and textbook physics differ
**Angular speed.** The induction machine slides and all exam model answers use $\omega=2\pi\dfrac nf$. The real formula is $\omega=\dfrac{2\pi n}{60}$. At 60 Hz they are equal. **At 50 Hz they differ by 20%.** To match the marking write the course formula and show it clearly. The answers here use it and give the true value next to it when it matters.
**Adding currents.** $|I_1|=|I_0|+|I_2'|$ is an approximation. The exact current is a phasor sum and is smaller.
**Angles.** Some model answers read the angle from $\tan^{-1}$ and land in the wrong quadrant. Those places are marked below. If you can, ask the lecturer which one he wants.
:::

=== lec1 | lectures | Lecture 1 | Magnetic circuits | Lecture 1, 30 slides. In the final: 10 marks of magnetism
## The five quantities
| Symbol | Name | Unit | Formula |
|---|---|---|---|
| $\varphi$ | magnetic flux | Wb | $\varphi=BA$ |
| $B$ | flux density | T = Wb/m² | $B=\dfrac{\varphi}{A}$ |
| $H$ | field intensity | At/m | $H=\dfrac{B}{\mu_0\mu_r}$ |
| $F$ | magnetomotive force (mmf) | At | $F=IN$ |
| $\Re$ | reluctance | At/Wb | $\Re=\dfrac{l}{\mu A}$ |

**Ferromagnetic** materials (iron, nickel, cobalt, steel) guide the flux. Right-hand rule: fingers follow the current in the coil, the thumb points along the flux.

::: rule A magnetic circuit is an electric circuit
| Electric | Magnetic |
|---|---|
| $V=IR$ | $F=\varphi\Re$ |
| voltage $V$ | mmf $F=IN$ |
| current $I$ | flux $\varphi$ |
| resistance $R$ | reluctance $\Re$ |

Flux in a series path is the **same everywhere**. At a joint, flux **splits** like current: $\varphi_1=\varphi_2+\varphi_3$.
:::

## Two corrections to the area
- **Fringing**: at an air gap the flux spreads out, so $A_g=1.1A_c$ and $B_g$ is smaller than $B_c$.
- **Laminated core**: thin sheets with varnish between them. Only a part is iron: $A_{eff}=K_{st}A$, where $K_{st}$ is the stacking factor (below 1).

::: ex Quick ones {Lecture 1, examples 1 to 6}
(1) 600 mWb through 2 m²: $B$? (2) A core has $A_1=2\times10^{-2}$, $A_2=1\times10^{-2}$ m², $B_1=0.4$ T: $B_2$? (3) A 2.5 × 3 cm core with a 0.1 mm gap has $B_c=0.86$ T: $B_g$? (4) Laminated 0.05 × 0.03 m, factor 0.9, flux 1.4 mWb: $A_{eff}$ and $B$? (5) Symmetrical core, centre arm 25 cm², $B_1=0.4$ T: fluxes? (6) $\Re=12\times10^4$, 0.5 A, 300 turns: flux?
---
1. (1) $B=0.6/2=\mathbf{0.3}$ T
2. (2) Same flux: $B_1A_1=B_2A_2$, so $B_2=\mathbf{0.8}$ T
3. (3) $B_g=\dfrac{B_cA_c}{1.1A_c}=\dfrac{0.86}{1.1}=\mathbf{0.78}$ T
4. (4) $A_{eff}=0.9(0.05)(0.03)=1.35\times10^{-3}$ m², $B=\mathbf{1.04}$ T
5. (5) $\varphi_1=0.4(25\times10^{-4})=1$ mWb, $\varphi_2=\varphi_3=\mathbf{0.5}$ mWb
6. (6) $F=150$ At, $\varphi=150/(12\times10^4)=\mathbf{1.25}$ mWb
:::

## Ampere's circuital law
::: rule Ampere's law
$$\sum IN=\sum Hl$$
Go around the loop. Each piece of material and each gap gives one drop $Hl$.
:::
!fig core | One loop: the coil is the source, every part is a drop. Lengths are measured along the middle line.
::: rule The six steps for any core question
1. Draw the **mean path** (dashed line in the middle of the material).
2. **Length** of each part, on the mean path. Take out the gap.
3. **Area** of each part = width × depth. Laminated: × $K_{st}$. Gap: × 1.1.
4. $B=\dfrac{\varphi}{A}$ for each part.
5. $H=\dfrac{B}{\mu_0\mu_r}$, or read it from the B–H curve. Gap: $\mu_r=1$.
6. $IN=\sum Hl$. Solve for what is missing.
:::
::: watch Units kill this question
cm to m: × 10⁻². cm² to m²: × **10⁻⁴**. mWb: × 10⁻³. Do it as soon as you write the number.
:::
::: tip Mean length of a rectangle
Outer size $a\times b$ with thickness $c$ on the sides and $d$ on top and bottom: $l=2(b-c)+2(a-d)$. You subtract **half a thickness at each end**.
:::

::: idea The B–H curve
!fig bh | Read across from B, then down to H.
$\mu$ is not constant in real iron, so $H$ is read from a curve. Values used in the course: sheet steel at 1.4 T gives 1000 At/m, cast iron at 0.5 T gives about 1550, cast steel at 0.3 T gives 250, at 0.6 T gives 400, at 0.8 T gives 500. In the finals $\mu_r$ is given instead.
:::

::: ex One core, then with a gap {Lecture 1, examples 8 and 9}
Cast iron: flux 1 mWb, 20 cm², 0.25 m, 500 turns. (a) Current? (b) A 0.008 m gap is cut. New current for the same flux, no fringing?
---
1. (a) $B=\dfrac{10^{-3}}{20\times10^{-4}}=0.5$ T, the curve gives $H=1550$
2. $I=\dfrac{1550(0.25)}{500}=\mathbf{0.78}$ A
3. (b) $H_g=\dfrac{0.5}{4\pi\times10^{-7}}\approx0.4\times10^6$ At/m, $l_c\approx0.24$ m
4. $I=\dfrac{1550(0.24)+0.4\times10^6(0.008)}{500}=\mathbf{7.14}$ A

A tiny gap needs **9 times** the current. The gap always eats most of the mmf.
:::
::: ex Three materials in series {Lecture 1, example 10}
Cast iron C-shape, laminated sheet steel ($K_{st}=0.9$) and a 0.2 inch gap. Section 0.5 × 0.8 inch, $N=150$, flux 0.14 mWb, no fringing. Mean lengths: iron 6.8 inch, steel 2.5 inch.
---
| Part | $l$ (m) | $A$ (m²) | $B$ (T) | $H$ (At/m) | $Hl$ |
|---|---|---|---|---|---|
| cast iron | 0.17 | 2.58 × 10⁻⁴ | 0.54 | 1850 | 319 |
| sheet steel | 0.0635 | 2.32 × 10⁻⁴ | 0.60 | 125 | 8 |
| gap | 5.08 × 10⁻³ | 2.58 × 10⁻⁴ | 0.54 | 429.7 × 10³ | 2183 |

$IN=2510$, so $I=2510/150=\mathbf{16.7}$ A
:::
::: ex Find the turns, with fringing {Lecture 1, example 15}
Cast steel core with $\mu_r=1000$: height $a=6$, width $b=7$, top and bottom thickness $c=2$, side thickness $d=1$, gap 0.5, depth 3 (all cm). $I=9$ A, gap flux 0.72 mWb. $N$?
---
1. Top + bottom: $2(7-1)=12$ cm, $A=2(3)=6$ cm², $B=1.2$ T, $H=954.93$
2. Left: $6-2=4$ cm, $A=1(3)=3$ cm², $B=2.4$ T, $H=1909.86$. Right: $4-0.5=3.5$ cm, the same $H$
3. Gap: $A_g=3.3$ cm², $B_g=2.18$ T, $H_g=1.73\times10^6$
4. $IN=954.93(0.12)+1909.86(0.075)+1.73\times10^6(0.005)\approx8908$
5. $N=8908/9\approx\mathbf{990}$ turns
:::

## Two loops
!fig twoloop | Flux splits at the top joint. Write one Ampere equation per loop.
::: rule Write both loops
**Coil on the left arm.** Left loop: $IN=H_1l_1+H_2l_2$. Right loop: $0=H_3l_3-H_2l_2$ (no coil inside, and arm 2 is crossed the other way).
**Add them**: $IN=H_1l_1+H_3l_3$. So you may skip the centre arm if you know the outer ones.
A gap adds its own $H_gl_g$ in the arm where it is cut.
:::
**Coil on the centre arm** (example 14): left loop $IN=H_gl_g+H_1l_1+H_3l_3$ and right loop $IN=H_gl_g+H_2l_2+H_3l_3$, where 3 is the centre arm.

::: watch Combining two side branches
The slides (example 14) and the Fall 2023 midterm join the two side drops with the parallel-resistor rule, product over sum. In real physics two parallel branches have the **same** mmf drop, so $IN$ = centre drop + **one** side drop. If the numbers are symmetrical, use one side. If the exam gives two different gaps, follow the course method to match the model answer, and see [the midterm](#mids).
:::

::: mcq
Q: The same flux goes from a thick part of a core to a part with half the area. $B$...
- halves
* doubles
- stays the same
- becomes zero
> $B=\varphi/A$.
Q: Fringing makes...
- the gap flux larger
* the gap area larger and $B_g$ smaller
- the gap shorter
- $\mu_r$ of air larger
> $A_g=1.1A_c$, same flux.
Q: Convert 6 cm² to m².
- $6\times10^{-2}$
* $6\times10^{-4}$
- $6\times10^{-6}$
- $0.6$
> $(10^{-2})^2=10^{-4}$.
Q: Which part usually needs most of the mmf?
- the longest iron part
* the air gap
- the laminated part
- the coil
> $\mu_r=1$ in air, so $H$ is thousands of times larger.
Q: A laminated core, $K_{st}=0.8$, section 3 × 1.5 cm. Effective area?
- 4.5 cm²
* 3.6 cm²
- 5.6 cm²
- 4.95 cm²
> $0.8(4.5)$. The 1.1 is only for gaps.
:::

=== lec2 | lectures | Lecture 2 | Hysteresis, Faraday, and the ideal transformer | Lecture 2, 16 slides. Transformers are excluded from the final, hysteresis and Faraday are not
## Hysteresis loop (learn this drawing)
!fig hyst | The only theory question of the course. Fall 2025 final: 4 marks.
| Point | Name | Meaning |
|---|---|---|
| 1 | **Saturation** | more $H$ gives almost no more $B$ |
| 2 | **Remanence** | the $B$ that stays when $H$ goes back to zero |
| 3 | **Coercivity** | the reverse $H$ needed to bring $B$ back to zero |

Marks: 1 for the figure and 1 for each correct name in the correct place. Label the axes: $B$ up, $H$ right.

## Faraday's law
::: rule Induced voltage
$$e=-N\frac{\Delta\varphi}{\Delta t}\qquad\Delta\varphi=\varphi_{end}-\varphi_{initial}\qquad\lambda=N\varphi$$
The minus sign means the voltage opposes the change. $\lambda$ is the flux linkage in Wb·t.
:::
::: tip The sign trick
A **positive** voltage means the flux is **falling**: $\varphi_{end}<\varphi_{initial}$. A negative voltage means it is rising.
:::
::: ex Three directions of the same question {Lecture 2 and finals 2023 to 2025}
(a) 1200 turns, flux 500 → 525 mWb in 3 s: $e$? (b) 1300 turns, 200 mWb, $e=9.75$ V for 4 s: final flux? (c) 1500 turns, 200 mWb at $t=3$ s, falls to 120 mWb, $e=10$ V: at what time does it arrive? (d) 1500 turns, 8.75 V, 52 → 45 mWb: how long?
---
1. (a) $e=-1200\cdot\dfrac{25\times10^{-3}}{3}=\mathbf{-10}$ V
2. (b) $9.75=-1300\dfrac{\Delta\varphi}{4}$, $\Delta\varphi=-30$ mWb, $\varphi_{end}=\mathbf{170}$ mWb
3. (c) $10=-1500\dfrac{-80\times10^{-3}}{\Delta t}$, $\Delta t=12$ s, $t_{end}=12+3=\mathbf{15}$ s
4. (d) $8.75=-1500\dfrac{-7\times10^{-3}}{\Delta t}$, $\Delta t=\mathbf{1.2}$ s
:::
::: watch Question (c) has a trap
The flux had its first value **at 3 s**. The answer is the arrival time, 15 s, not the duration 12 s.
:::

## Ideal transformer (not in the final)
A static AC machine that joins two circuits by flux only.
::: rule Turns ratio
$$a=\frac{N_p}{N_s}=\frac{E_p}{E_s}=\frac{I_s}{I_p}\qquad Z_p=a^2Z_s\qquad S=E_pI_p=E_sI_s\qquad P_{load}=E_sI_s\cos\theta$$
$a<1$: step-up. $a>1$: step-down. Voltage follows the turns, current does the opposite.
:::
::: ex Reflect the load {Lecture 2, example 3}
120∠0° V, ratio 5:1, load 4∠30° Ω. Find $Z_p$, $I_g$, $I_L$, $V_L$.
---
1. $Z_p=25(4\angle30°)=100\angle30°$ Ω
2. $I_g=\dfrac{120}{100\angle30°}=1.2\angle{-30°}$ A
3. $I_L=5I_g=6\angle{-30°}$ A
4. $V_L=120/5=24\angle0°$ V
:::
::: ex Tapped transformer {Lecture 2, example 2}
3200 turns between taps 2 and 0, 400 between 1 and 2, 600 between 1 and 3. Secondary 150 turns, 2400 V. Output at tap 1 and at tap 3?
---
1. Tap 1: $N_p=3600$, $a=24$, $E_s=\mathbf{100}$ V
2. Tap 3 is 600 below tap 1: $N_p=3000$, $a=20$, $E_s=\mathbf{120}$ V
:::
**Rating**: "2400/120 V, 48 kVA" gives $I_p=48000/2400=20$ A and $I_s=48000/120=400$ A.

::: mcq
Q: The value of $B$ left when $H=0$ is...
- saturation
* remanence
- coercivity
- permeability
> It *remains*.
Q: The reverse field that brings $B$ back to zero is...
- remanence
- saturation
* coercivity
- reluctance
> It *forces* (coerces) the material to zero.
Q: $N=1000$, the flux rises by 20 mWb in 0.5 s. $e=$
- 40 V
* −40 V
- 10 V
- −10 V
> $-1000(0.02)/0.5$.
Q: The flux of a coil is constant at 500 mWb. The induced voltage is...
- 500 V
- depends on $N$
* zero
- negative
> No change, no voltage (Sheet 1, question 9).
:::

=== lec3 | lectures | Lecture 3 | Practical transformer (not in the final) | Lecture 3, 26 slides
::: watch Excluded from the final
Read this only if you have time. The two tests here are the twins of the induction machine tests in [Lecture 5](#lec5), and those **are** included.
:::
::: rule Induced voltages
$$E_p=4.44fN_p\varphi_{max}\qquad E_s=4.44fN_s\varphi_{max}\qquad\varphi_{max}=B_{max}A\qquad J=\frac IA$$
:::
!fig eqpt | Equivalent circuit referred to the primary. The core branch carries only about 5% of the current.
::: rule Moving values across
To the primary: impedance **× a²**, voltage **× a**, current **÷ a**. To the secondary: the opposite.
:::
::: rule Two tests
| Open circuit (gives core branch) | Short circuit (gives windings) |
|---|---|
| $\theta_{oc}=\cos^{-1}\dfrac{P_{oc}}{V_{oc}I_{oc}}$ | $R_{eq}=\dfrac{P_{sc}}{I_{sc}^2}$ |
| $I_c=I_{oc}\cos\theta,\ R_c=\dfrac{V_{oc}}{I_c}$ | $Z_{eq}=\dfrac{V_{sc}}{I_{sc}}$ |
| $I_m=I_{oc}\sin\theta,\ X_m=\dfrac{V_{oc}}{I_m}$ | $X_{eq}=\sqrt{Z_{eq}^2-R_{eq}^2}$ |
| $P_{oc}$ = core loss | $R_p=\dfrac{R_{eq}}2,\ X_p=\dfrac{X_{eq}}2$, $P_{sc}$ = copper loss |
:::
::: rule Efficiency
$$\eta=\frac{xS_r\cos\theta}{xS_r\cos\theta+P_{core}+x^2P_{cu}}\qquad x=\frac{S_{load}}{S_{rated}}$$
**Maximum** efficiency: $P_{core}=x^2P_{cu}$ and unity power factor: $\eta_{max}=\dfrac{xS_r}{xS_r+2P_{core}}$
:::
::: ex Both tests {Lecture 3, example 2}
20 kVA, 2400/240 V. OCT: 240 V, 1.07 A, 126.6 W. SCT: 57.5 V, 8.34 A, 284 W.
---
1. $\theta=60.46°$, $I_c=0.53$ A, $R_c=452.8$ Ω, $I_m=0.93$ A, $X_m=258$ Ω (low side). On the high side × 100.
2. $R_{eq}=4.08$ Ω, $Z_{eq}=6.89$ Ω, $X_{eq}=5.55$ Ω
3. $R_p=2.04,\ X_p=2.78$ Ω, $R_s=0.02,\ X_s=0.03$ Ω
:::
::: ex Efficiency {Lecture 3, examples 4 and 5}
(a) 100 kVA, core 1 kW, copper 5 kW: half load at 0.7, full load at unity. (b) 500 kVA, core 2.5 kW, maximum efficiency at 268 kW and 0.8: $\eta_{max}$, and full load at 0.71.
---
1. (a) Half: $\dfrac{35000}{35000+1000+1250}=\mathbf{93.96\%}$. Full: $\dfrac{100000}{106000}=\mathbf{94.34\%}$
2. (b) $S_l=268/0.8=335$ kVA, $x=0.67$, $\eta_{max}=\dfrac{335000}{340000}=\mathbf{98.53\%}$
3. $P_{cu}=\dfrac{2500}{0.67^2}=5569$ W, full load $\eta=\mathbf{97.78\%}$
:::
::: ex Loaded transformer {Lecture 3, example 3}
$E_g=1220$ V, primary $4+j4$, ratio 10:1, secondary $0.02+j0.02$, load $4+j4$ Ω.
---
1. Move all to the primary: $4+j4+2+j2+400+j400=406+j406=574.2\angle45°$ Ω
2. $I_g=2.12\angle{-45°}$ A, $I_L=21.2\angle{-45°}$ A, $V_L=120$ V
:::

=== lec4 | lectures | Lecture 4 | Induction machine | Lecture 4, 23 slides. In the final: 14 marks with Lecture 5
## What it is
- **Stator** (still) fed with three-phase AC. **Rotor** (turns) gets its current by **induction**, across a uniform air gap. Nothing is connected to it.
- Three-phase: pumps, compressors, mills. Single-phase: mixers, washing machines, fridges.
- Three currents 120° apart make a **rotating field**, and the rotor chases it.

| Wound rotor (WRIM, slip ring, SRIM) | Squirrel cage (SCIM) |
|---|---|
| real windings, ends brought out on 3 slip rings | aluminium or copper bars shorted by end rings |
| you can add resistance: **high starting torque** | simple, cheap, strong: **low starting torque** |

::: idea Why the rotor is always slower
If the rotor caught the field, nothing would cut its bars: no induced voltage, no current, no torque. It must slip behind.
:::
::: rule Speeds
$$n_s=\frac{120f_s}{p}\qquad s=\frac{n_s-n_r}{n_s}\qquad n_r=(1-s)n_s\qquad f_r=sf_s\qquad E_2=\frac sa E_1$$
Slip in rpm: $n_s-n_r$. $a$ = stator turns ÷ rotor turns.
:::
::: rule Who turns at what speed
| Thing | Speed |
|---|---|
| rotating field = stator field = rotor field | $n_s$ |
| rotor structure (the shaft) | $n_r$ |
| stator structure (the body) | 0 |

"Speed of X **relative to** Y" = speed of X − speed of Y.
:::
::: ex Speeds and rotor voltage {Lecture 4, example 1}
460 V, 100 hp, 60 Hz, 4-pole, slip 0.05, stator to rotor turns 1 : 0.5. Find speeds, rotor frequency, slip in rpm, the relative speeds of the rotor field and the rotor voltage.
---
1. $n_s=\dfrac{120(60)}4=\mathbf{1800}$ rpm, $n_r=0.95(1800)=\mathbf{1710}$ rpm
2. $f_r=0.05(60)=\mathbf{3}$ Hz, slip = **90** rpm
3. Rotor field to rotor structure: 90 rpm. To stator structure: 1800 rpm. To stator field: 0.
4. $a=\dfrac1{0.5}=2$, Y by default: $E_2=\dfrac{0.05}{2}\cdot\dfrac{460}{\sqrt3}=\mathbf{6.64}$ V
:::
::: ex Find the poles from the speed {Lecture 4, example 2}
60 Hz motor runs at 1746 rpm at full load. Poles, slip, rotor frequency?
---
1. $n_s$ must be a little above 1746: $\dfrac{7200}p>1746$ gives $p<4.12$, so $p=\mathbf4$ and $n_s=1800$
2. $s=\dfrac{54}{1800}=\mathbf{0.03}$, $f_r=\mathbf{1.8}$ Hz
:::
::: watch Read the turns ratio in the right order
"Stator to rotor 1 : 0.5" gives $a=2$. "**Rotor to stator** 1 : 0.25" gives $a=\dfrac{0.25}1=0.25$. Both came in exams.
:::

## Equivalent circuit (learn this drawing)
!fig eqim | Referred to the stator. The last resistor is the mechanical load.
$$R_{eq}=R_1+R_2'\qquad X_{eq}=X_1+X_2'\qquad R_m=\frac{R_2'}s(1-s)$$
If the exam asks for the **rotor side** as reference: write $R_1',X_1',R_c',X_m',V_1',I_1'$ with primes and $R_2,X_2,I_2$ without, and $\dfrac{R_2}s(1-s)$. (Fall 2023 final.)

## Power flow (learn this drawing)
!fig pfim | Five powers and four losses, in this order.
::: rule Powers
$$P_{in}=3V_1I_1\cos\theta\quad P_{cu_s}=3I_1^2R_1\quad P_{cor}=3I_c^2R_c\quad P_{cu_r}=3I_2'^2R_2'$$
$$P_g=P_d=\frac{P_{cu_r}}s=\frac{P_m}{1-s}\qquad P_m=(1-s)P_g=P_g-P_{cu_r}\qquad P_{out}=P_m-P_{rot}\qquad\eta=\frac{P_{out}}{P_{in}}$$
:::
::: tip One ratio to remember
$$P_g:P_{cu_r}:P_m=1:s:(1-s)$$
Give me any one and the slip, and I have all three.
:::
::: rule Torques
$$T_g=\frac{P_g}{\omega_s}\qquad T_m=\frac{P_m}{\omega_s}\ \text{(as in the slides)}\qquad T_{out}=\frac{P_{out}}{\omega_r}\qquad\omega=2\pi\frac nf\ \text{(course)}$$
:::
::: rule The full IM question, step by step
1. $n_s$, $n_r$.
2. $V$ per phase: Y ÷ √3, Δ as it is.
3. $I_2'=\dfrac{V}{(R_1+R_2')+j(X_1+X_2')+\frac{R_2'}s(1-s)}$
4. $P_{cu_r}=3I_2'^2R_2'$, then $P_g=P_{cu_r}/s$, $P_m=(1-s)P_g$.
5. $|I_m|=\dfrac V{X_m}$, $|I_c|=\dfrac V{R_c}$ (zero if not given), $|I_1|=|I_c|+|I_m|+|I_2'|$.
6. $P_{cu_s}=3I_1^2R_1$, $P_{cor}=3I_c^2R_c$.
7. $P_{out}=\text{hp}\times746$, $P_{in}=P_{out}+$ all losses, $\eta$.
:::
::: ex The full question {Lecture 4, example 3 and Sheet 7, question 2}
208 V, 20 hp, 60 Hz, 4-pole: $R_1=0.12,\ R_2'=0.1,\ X_1=X_2'=0.25,\ X_m=10$ Ω, rotational loss 400 W, $s=5\%$. Find speed, current, copper losses, gap power, torques, efficiency.
---
1. $n_s=1800$, $n_r=\mathbf{1710}$ rpm. $V=208/\sqrt3=120.09$ V
2. $I_2'=\dfrac{120.09}{0.22+j0.5+1.9}=\dfrac{120.09}{2.17\angle13.27°}=\mathbf{55.34\angle{-13.27°}}$ A
3. $P_{cu_r}=3(55.34)^2(0.1)=\mathbf{918.75}$ W, $P_g=\dfrac{918.75}{0.05}=\mathbf{18375}$ W
4. $I_m=\dfrac{120.09}{10}=12$ A, $I_c=0$, $I_1=12+55.34=67.34$ A, $P_{cu_s}=\mathbf{1632.5}$ W
5. $T_g=\dfrac{18375}{2\pi(1800/60)}=\mathbf{97.48}$ N·m, $P_m=17456$ W, $T_m=\mathbf{92.61}$ N·m
6. $P_{out}=14920$ W, $P_{in}=14920+1632.5+918.75+400=17871$ W, $\eta=\mathbf{83.49\%}$

The handwritten sheet adds the currents as phasors: $I_1=59$ A, $P_{cu_s}=1253$ W, $\eta=85.4\%$. That is more exact. The exams use the simple sum.
:::
::: mcq
Q: 50 Hz, 6 poles. $n_s=$
- 1500 rpm
* 1000 rpm
- 1200 rpm
- 3000 rpm
> $120(50)/6$.
Q: Speed of the rotor field relative to the stator field?
- $n_s$
- $n_s-n_r$
* zero
- $n_r$
> Both turn at $n_s$.
Q: $P_g=10$ kW, $s=0.04$. Rotor copper loss?
* 400 W
- 9600 W
- 250 W
- 40 W
> $sP_g$.
Q: At the moment of starting, the slip is...
- 0
* 1
- 0.05
- infinite
> $n_r=0$.
Q: Which rotor gives a high starting torque?
- squirrel cage
* wound rotor (slip ring)
- both the same
- salient pole
> You can add resistance through the slip rings.
:::

=== lec5 | lectures | Lecture 5 | Induction machine tests and DOL starting | Lecture 5, 16 slides, and the extra lecture
## Two tests, like the transformer
| | No-load test (NLT) | Blocked rotor test (BRT) |
|---|---|---|
| Twin of | open circuit test | short circuit test |
| How | rated voltage, nothing on the shaft | rotor held still, low voltage |
| Gives | $R_c,\ X_m$ (core branch) | $R_{eq},\ X_{eq}$ (windings) |
| Data | $V_0,I_0,P_0$ | $V_b,I_b,P_b$ |

IEEE suggests doing the BRT at 25% of the rated frequency.
::: rule Formulas (V is per phase: Y ÷ √3, Δ as it is)
| BRT first | then NLT |
|---|---|
| $R_{eq}=\dfrac{P_b}{3I_b^2}$ | $\theta_0=\cos^{-1}\dfrac{P_0}{3V_0I_0}$ |
| $Z_{eq}=\dfrac{V_b}{I_b}$ | $I_c=I_0\cos\theta_0,\quad R_c=\dfrac{V_0}{I_c}$ |
| $X_{eq}=\sqrt{Z_{eq}^2-R_{eq}^2}$ | $I_m=I_0\sin\theta_0,\quad X_m=\dfrac{V_0}{I_m}$ |
| $R_1=R_2'=\dfrac{R_{eq}}2,\ X_1=X_2'=\dfrac{X_{eq}}2$ | $P_{cor}=P_{rot}=\dfrac{P_0-3I_0^2R_1}2$ |
:::
::: rule DOL (direct on line) starting
The motor is connected straight to the supply. At that moment it stands still: $n_r=0$, so $\mathbf{s=1}$. Then $R_m=\frac{R_2'}1(1-1)=0$ and the current is several times the running current.
:::
::: ex The complete test question, star {Lecture 5, example 3}
400 V, 20 hp, 50 Hz, 4-pole, Y. NLT: 400 V, 9 A, 1300 W. BRT: 160 V, 50 A, 1900 W. Find the parameters, the losses, the current and efficiency at $s=0.05$, and the DOL values.
---
1. BRT: $R_{eq}=\dfrac{1900}{3(50)^2}=0.25$, $Z_{eq}=\dfrac{160/\sqrt3}{50}=1.85$, $X_{eq}=1.83$. So $R_1=R_2'=\mathbf{0.13}$, $X_1=X_2'=\mathbf{0.92}$ Ω
2. NLT: $\theta_0=\cos^{-1}\dfrac{1300}{3(230.94)(9)}=77.97°$, $I_c=1.88$, $R_c=\mathbf{122.84}$ Ω, $I_m=8.8$, $X_m=\mathbf{26.24}$ Ω
3. $P_{cor}=P_{rot}=\dfrac{1300-3(81)(0.13)}2=\mathbf{634.21}$ W
4. $s=0.05$: $I_2'=\dfrac{230.94}{0.25+j1.83+\frac{0.13}{0.05}(0.95)}=\dfrac{230.94}{3.28\angle33.93°}=\mathbf{70.41\angle{-33.93°}}$ A
5. $I_1=9+70.41=\mathbf{79.41}$ A, $P_{cu_r}=1933.5$ W, $P_{cu_s}=2459.3$ W
6. $P_{in}=14920+2(634.21)+1933.5+2459.3=20581$ W, $\eta=\mathbf{72.49\%}$
7. DOL: $I_2'=\dfrac{230.94}{0.25+j1.83}=\mathbf{124.83\angle{-82.22°}}$ A, $P_g=3I_2'^2R_2'=6077$ W
8. $T_g=\dfrac{6077}{2\pi(1500/50)}=\mathbf{32.24}$ N·m (true $\omega$: 38.7)
:::
::: ex Same data in delta {Extra lecture, example 6}
400 V Δ. NLT: 400 V, 9 A, 1300 W. BRT: 160 V, **20 A**, 1900 W. $s=0.05$, 20 hp, 50 Hz, 4-pole.
---
1. No √3 anywhere. $R_{eq}=1.58$, $Z_{eq}=\dfrac{160}{20}=8$, $X_{eq}=7.84$: $R_1=\mathbf{0.79}$, $X_1=\mathbf{3.92}$ Ω
2. $\theta_0=83.09°$, $R_c=\mathbf{370.37}$ Ω, $X_m=\mathbf{44.79}$ Ω, $P_{cor}=\mathbf{554.02}$ W
3. $I_2'=\dfrac{400}{16.59+j7.84}=\mathbf{21.8\angle{-25.29°}}$ A, $I_1=30.8$ A
4. $P_{in}=14920+2(554.02)+1126.3+2248.3=19403$ W, $\eta=\mathbf{76.9\%}$
5. DOL: $I_2'=\mathbf{50\angle{-78.61°}}$ A, $P_g=5925$ W, $T_g=\mathbf{31.43}$ N·m
:::
::: ex Only the no-load test, Y then Δ {Lecture 5, examples 1 and 2}
220 V, 6 A, 1 kW. Find $R_c$ and $X_m$ in Y and in Δ.
---
1. Y: $\theta=\cos^{-1}\dfrac{1000}{3(127.02)(6)}=64.06°$, $R_c=\mathbf{48.48}$ Ω, $X_m=\mathbf{23.52}$ Ω
2. Δ: $\theta=\cos^{-1}\dfrac{1000}{3(220)(6)}=75.37°$, $R_c=\mathbf{144.74}$ Ω, $X_m=\mathbf{37.87}$ Ω
:::
::: ex All losses equal {Extra lecture, example 5}
Output 30 hp, efficiency 86%, all four losses equal. Find the slip.
---
1. $P_{out}=22380$, $P_{in}=\dfrac{22380}{0.86}=26023.3$ W
2. Each loss $=\dfrac{26023.3-22380}4=\mathbf{910.8}$ W
3. $P_m=P_{out}+P_{rot}=23290.8$, $P_g=P_m+P_{cu_r}=24201.6$ W
4. $s=\dfrac{P_{cu_r}}{P_g}=\dfrac{910.8}{24201.6}=\mathbf{0.038}$

It came in the Fall 2025 final with other numbers.
:::
::: mcq
Q: DOL starting means the slip is...
- 0
- 0.05
* 1
- unknown
> The rotor is not moving yet.
Q: The no-load test gives...
* $R_c$ and $X_m$
- $R_1$ and $X_1$
- the turns ratio
- the slip
> It is the twin of the open circuit test.
Q: NLT 1350 W, 7 A, $R_1=0.75$ Ω. $P_{cor}=P_{rot}=$
- 675 W
* 619.9 W
- 1239.8 W
- 110.3 W
> $(1350-3(49)(0.75))/2$.
Q: BRT in star: 170 V, 20 A. $Z_{eq}=$
- 8.5 Ω
* 4.91 Ω
- 14.7 Ω
- 2.83 Ω
> $(170/\sqrt3)/20$.
:::

=== lec6 | lectures | Lecture 6 | Synchronous machine | Lecture 6. In the final: 8 marks
::: tip There is a deeper page for Lectures 6 and 7
The first revision site has a phasor lab, a power-angle toy and minigames for these two lectures. [Open the machines page](machines/index.html) or its [last-minute page](machines/last-minute.html).
:::
- Used mostly as a **generator** (alternator) in power stations, and as a motor when the speed must not change.
- **Doubly fed**: the stator has three-phase AC, the rotor has **DC**.
- Rotor and field turn together: $n_s=n_r=\dfrac{120f}p$. **No slip.**
- Rotor types: **cylindrical** (uniform gap, one distributed winding) and **salient** (poles stick out, gap not uniform, can have 50 poles).
- By changing the DC excitation you choose lagging or leading power factor. An induction motor is always lagging.

!fig m:ec_gen | Generator: the current leaves the machine.
::: rule Synchronous machine
$$E_f=V_t\pm jI_aX_s\quad(+\text{ generator},\ -\text{ motor})\qquad E_f=|E_f|\angle\delta$$
$$I_a=\frac{S_r}{\sqrt3V_t}\ (V_t\text{ line, as it is})\qquad P_e=3V_tI_a\cos\theta$$
$$P_d=\frac{3E_fV_t}{X_s}\sin\delta\qquad P_{max}=\frac{3E_fV_t}{X_s}\ (\delta=90°)\qquad T_d=\frac{P_d}{\omega_s}$$
$V_t$ in $E_f$, $P_e$ and $P_d$ is **per phase**: Y ÷ √3, Δ as it is.
:::
| | Generator | Motor |
|---|---|---|
| $E_f$ | $V_t+jI_aX_s$ | $V_t-jI_aX_s$ |
| $P_e$ is | the **output** | the **input** |
| $P_m$ | $P_d+P_{rot}$ | $P_d-P_{rot}$ |
| $E_f$ against $V_t$ | leads by $\delta$ | lags by $\delta$ |

::: rule Angle of the current
Unity: 0°. **Lagging: −cos⁻¹(pf). Leading: +cos⁻¹(pf).** Then $jI_aX_s=I_aX_s\angle(90°+\theta)$.
:::
::: rule Steps for the usual 8-mark question
1. $\theta$ from the power factor, with its sign.
2. $I_a=\dfrac{S_r}{\sqrt3V_t}\angle\theta$ (or the given size).
3. $V_t$ per phase.
4. $E_f=V_t\pm jI_aX_s$: rectangular, add, back to polar.
5. "Same excitation, new power angle": keep $|E_f|$, change δ, solve $I_a=\pm\dfrac{E_f-V_t}{jX_s}$.
6. Power factor $=\cos\theta$, lagging or leading.
7. $P_e$ or $P_d$, then $T=P/\omega_s$.
:::
::: ex Alternator at unity {Lecture 6, example 1}
1732 kVA, 10 kV, 60 Hz, $X_s=20$ Ω, unity. Excitation and power angle?
---
1. $I_a=\dfrac{1732000}{\sqrt3(10000)}=100\angle0°$ A
2. $V_t=\dfrac{10000}{\sqrt3}=5773.5$ V
3. $E_f=5773.5+100(20\angle90°)=5773.5+j2000=\mathbf{6110.1\angle19.11°}$ V. $\delta=19.11°$
:::
::: ex Now as a motor {Lecture 6, example 2}
440 V, 60 Hz, 2-pole, the same $|E_f|$, mechanical power 10 kW. Power angle, stator current and power factor, maximum power and torque?
---
1. No losses given, so $P_d=10000=\dfrac{3(6110.1)(254.03)}{20}\sin\delta$, $\delta=\mathbf{2.46°}$
2. Slide: $I_a=\dfrac{254.03-6110.1\angle2.46°}{20\angle90°}$ → **292.82∠−87.43° A, 0.04 lagging**
3. $P_{max}=\dfrac{3(6110.1)(254.03)}{20}=\mathbf{232.83}$ kW
4. $n_s=3600$ rpm, $T=\dfrac{232830}{2\pi(3600/60)}=\mathbf{617.6}$ N·m
:::
::: watch Lagging on the slide, leading in reality
In a motor $E_f$ **lags**, so its angle is $-2.46°$. Then $I_a=292.82\angle{+87.43°}$, power factor 0.045 **leading**. That is what an over-excited motor does. The size and the number are the same, only the word changes. The slides and the 2024 and 2025 finals follow the slide method. Ask which one he wants. If you cannot ask, write the slide method and mention the check $V_t-jI_aX_s=E_f$.
:::
::: mcq
Q: A synchronous generator with a lagging power factor of 0.8. The angle of $I_a$ is...
- +36.87°
* −36.87°
- 0°
- +53.13°
> Lagging is negative.
Q: The rotor of a synchronous machine is fed with...
- three-phase AC
- nothing, it is induced
* DC
- single-phase AC
> That is why it is called doubly excited.
Q: The developed power is maximum when δ is...
- 0°
- 45°
* 90°
- 180°
> $\sin90°=1$.
Q: For a motor, $P_e=3V_tI_a\cos\theta$ is the...
* input power
- output power
- copper loss
- developed power
> In a generator it is the output.
:::

=== lec7 | lectures | Lecture 7 | DC machine | Lecture 7. In the final: 8 marks
- **Generator**: a conductor moves in a field, a voltage is induced. **Motor**: a current in a field feels a force.
- Parts: poles and field winding on the **stator**, armature winding on the **rotor**, **commutator** and **brushes**. The voltage in the coil is AC, the commutator turns it into DC at the terminals.

::: rule Winding constant
$$K_e=\frac pa\cdot\frac Z{60}\qquad K_T=\frac pa\cdot\frac Z{2\pi}\qquad E_a=K_en\varphi=K_T\omega_r\varphi\qquad T_d=K_TI_a\varphi$$
$Z$ = number of conductors, $p$ = poles, $a$ = parallel paths. **Lap: a = p. Wave: a = 2.** Here $\omega_r=\dfrac{2\pi n}{60}$.
:::
::: tip L-P, W-2
**L**ap = **P**oles. **W**ave = **2** (a wave has two sides).
:::
::: rule DC machine
$$E_a=V_t\pm I_aR_a\quad(+\text{ generator},\ -\text{ motor})\qquad P_d=E_aI_a\qquad P_{cu_a}=I_a^2R_a$$
$$\text{motor: }P_d=P_{out}+P_{rot}\qquad P_{in}=V_tI_a=P_{out}+P_{cu_a}+P_{rot}\qquad T_{out}=\frac{P_{out}}{\omega_r}\qquad\eta=\frac{P_{out}}{P_{in}}$$
:::

## Three connections (learn these drawings)
| Separately excited | Series | Shunt |
|---|---|---|
| field has its own DC source | field in series with the armature | field in parallel with the armature |
| $I_t=I_a$ | $I_t=I_f=I_a$ | $V_t=I_fR_f$ |
| $E_a=V_t\pm I_aR_a$ | $E_a=V_t\pm I_a(R_a+R_{sr})$ | $E_a=V_t\pm I_aR_a$ |

!fig m:cn_sep_gen | Separately excited.
!fig m:cn_ser_gen | Series excited.
!fig m:cn_sh_gen | Shunt excited. This one came in Quiz 3 and the Fall 2025 final.
::: rule Names to write on the drawing
$I_t$ terminal (load) current · $V_t$ terminal (load) voltage · $I_a$ armature current · $E_a$ armature induced voltage · $I_{sh}=I_f$ shunt (field) current · $I_{sr}$ series field current. Drawing 0.5 or 1 mark, each name 0.5.
:::
::: watch Shunt current rule
The course writes $I_a=I_t+I_f$ for every shunt machine. That is right for a **generator**. In a real **motor** the supply feeds both, so $I_t=I_a+I_f$. The Fall 2025 final uses the generator form for a motor, so match it and note the difference.
:::
::: ex From the winding {Lecture 7, example 1}
Lap generator, 12 conductors, 2 poles, 30 mWb, 188.5 rad/s. $E_a$?
---
1. Lap: $a=p$, $K_T=\dfrac{12}{2\pi}=1.91$
2. $E_a=1.91(188.5)(0.03)=\mathbf{10.8}$ V
:::
::: ex Generator, then motor {Lecture 7, examples 2 to 4}
$E_a=125$ V, $R_a=1.22$ Ω, $I_a=10.6$ A. (a) $V_t$ as a generator. (b) $V_t$ as a motor. (c) The motor runs at 1800 rpm with 100 W rotational loss: $P_{in},P_{out},T_{out},T_d,\eta$.
---
1. (a) $V_t=125-12.93=\mathbf{112.07}$ V. (b) $V_t=125+12.93=\mathbf{137.93}$ V
2. (c) $P_{in}=137.93(10.6)=\mathbf{1462.06}$ W, $P_{cu}=137.08$ W, $P_{out}=1462.06-137.08-100=\mathbf{1224.98}$ W
3. $\omega_r=188.5$ rad/s: $T_{out}=\mathbf{6.5}$ N·m, $P_d=125(10.6)=1325$ W, $T_d=\mathbf{7.03}$ N·m
4. $\eta=\mathbf{83.78\%}$
:::
::: rule The shunt motor with unknown current (every year)
1. $V_t=I_fR_f$ if $V_t$ is not given.
2. $E_a=V_t-I_aR_a$ **(1)**
3. $P_d=P_{out}+P_{rot}=E_aI_a$ **(2)**
4. Put (1) in (2): $R_aI_a^2-V_tI_a+P_d=0$
5. Take the **smaller** root.
:::
::: ex Shunt motor {Lecture 7, example 5}
250 V, 12 kW, 1200 rpm, $R_a=0.1$, $R_f=125$ Ω, mechanical loss 500 W. $E_a$, line current, torque, efficiency?
---
1. $P_d=12500=(250-0.1I_a)I_a$, so $0.1I_a^2-250I_a+12500=0$ and $I_a=\mathbf{51.04}$ A (slide 51)
2. $E_a=250-5.1=\mathbf{244.9}$ V
3. $I_f=250/125=2$ A. Slide: $I_t=51-2=49$ A. For a motor it is really $51+2=\mathbf{53}$ A
4. $T_d=\dfrac{12500}{2\pi(1200/60)}=\mathbf{99.47}$ N·m
5. $\eta$ on the slide 94.04%. With the 500 W field loss it is 90.5%.
:::
::: mcq
Q: A 6-pole lap machine has how many parallel paths?
- 2
- 3
* 6
- 12
> Lap: $a=p$.
Q: DC motor: $V_t=200$ V, $I_a=10$ A, $R_a=2$ Ω. $E_a=$
* 180 V
- 220 V
- 200 V
- 20 V
> Motor: minus.
Q: The commutator...
- makes the flux
* turns the AC of the coil into DC at the terminals
- cools the machine
- holds the poles
> With the brushes.
Q: Shunt motor: $R_f=120$ Ω, $I_f=7$ A. $V_t=$
- 17 V
* 840 V
- 127 V
- 113 V
> The field is in parallel with the terminals.
Q: The quadratic gives $I_a=9.06$ A and 158.9 A. Which one?
* 9.06 A
- 158.9 A
- the average
- both
> The large root would burn almost all the power in $R_a$.
:::

=== sheet1 | sheets | Sheets 1 and 2 | Magnetism, solved | Sheet 1, Sheet 2 and their model answers
## Sheet 1
::: q 1 and 2. Current from mmf
(1) 700 At, 200 turns. (2) $H=3500$ At/m, 1000 turns, length (a) 0.6 m (b) 0.15 m.
---
(1) $I=700/200=\mathbf{3.5}$ A · (2) $IN=Hl$: (a) $\dfrac{3500(0.6)}{1000}=\mathbf{2.1}$ A (b) **0.525** A
:::
::: q 3. Cast iron at 0.5 T
Read $H$ from the curve.
---
About **1600** At/m (the lecture reads 1550).
:::
::: q 4 and 5. Ampere models
(4) One coil, iron, steel, two different gaps. (5) Two loops with the coil on the left arm.
---
(4) A battery $IN$ with four resistors: $IN=H_il_i+H_sl_s+H_{g1}l_{g1}+H_{g2}l_{g2}$
(5) Loop 1: $IN=H_1l_1+H_2l_2$. Loop 2: $0=H_2l_2-H_3l_3$ (the second choice in each).
:::
::: q 6. Effective length
Window 8 × 6 cm, thickness 1 cm.
---
Mean sides: $8+1=9$ and $6+1=7$ cm. $l=2(9)+2(7)=\mathbf{32}$ cm $=0.32$ m
:::
::: q 7. Flux and permeability
(a) 5 cm², 0.4 T. (b) 0.04 inch², 0.35 T. (c) $H$ and $\mu_r$ for both.
---
(a) $\varphi=0.4(5\times10^{-4})=\mathbf{0.2}$ mWb
(b) $0.35(0.04)(2.54\times10^{-2})^2=\mathbf{9}$ µWb
(c) Curve: $H_a=1000$, $\mu=4\times10^{-4}$, $\mu_r=\mathbf{318.3}$. $H_b=900$, $\mu=3.89\times10^{-4}$, $\mu_r=\mathbf{309.5}$
:::
::: q 8 to 11. Faraday
(8) 200 turns, 1 → 4 Wb in 1 s. (9) 1200 turns, constant 500 mWb: λ and $e$. (10) 500 → 525 mWb in 1 s. (11) 500 → 475 mWb in 100 ms.
---
(8) **−600** V · (9) $\lambda=1200(0.5)=\mathbf{600}$ Wb·t, $e=\mathbf0$ · (10) **−30** V · (11) $-1200\dfrac{-0.025}{0.1}=\mathbf{+300}$ V
:::
## Sheet 2
::: q 1. Plunger magnet: find N
Cast steel, flux 0.4 mWb, 2.5 A. Plunger 0.1 m, 2.5 × 2 cm. Yoke 0.2 m, 2.5 × 2.5 cm. Two gaps of 0.4 cm. No fringing.
---
| Part | $A$ | $B$ | $H$ | $l$ | $Hl$ |
|---|---|---|---|---|---|
| plunger | 5 cm² | 0.8 T | 500 | 0.1 | 50 |
| yoke | 6.25 cm² | 0.64 T | 400 | 0.2 | 80 |
| 2 gaps | 6.25 cm² | 0.64 T | 509.3 × 10³ | 0.008 | 4074 |

$IN=4204$ At, $N=4204/2.5\approx\mathbf{1682}$ turns
:::
::: q 2. Symmetrical core with a gap in the right arm (assignment)
Cast steel, $N=200$, gap flux 6 mWb, area 0.02 m² everywhere, gap 0.25 mm, outer paths 0.35 m each, centre path 0.2 m. No fringing. Find $I$.
---
1. Right arm: $B_3=\dfrac{6\times10^{-3}}{0.02}=0.3$ T, $H_3=250$, gap: $H_g=238.7\times10^3$
2. Right loop: $H_2l_2=H_3l_3+H_gl_g=250(0.35)+238.7\times10^3(0.25\times10^{-3})=87.5+59.7=147.2$ At
3. $H_2=147.2/0.2=736$ At/m, the cast steel curve gives $B_2\approx0.97$ T, $\varphi_2=19.4$ mWb
4. $\varphi_1=\varphi_2+\varphi_3=25.4$ mWb, $B_1=1.27$ T, the curve gives $H_1\approx2100$
5. Left loop: $IN=2100(0.35)+147.2=882$ At, $I\approx\mathbf{4.4}$ A

(No model answer on Moodle. The curve readings are approximate.)
:::
::: q 3. Coil on the centre arm with a gap
Cast steel, $\varphi_2=30$ µWb in each side, core 1 × 1 cm, $l_{ab}=l_{bc}=l_{cd}=4$ cm, gap 0.5 cm, $l_{ek}=3$ cm, $N=400$. No fringing.
---
1. Sides: $B=\dfrac{30\times10^{-6}}{10^{-4}}=0.3$ T, $H=250$, path $3(4)=12$ cm
2. Centre: $\varphi_g=60$ µWb, $B_g=0.6$ T, $H_g=477.5\times10^3$
3. $400I=477.5\times10^3(0.005)+250(0.12+0.03)=2387.5+37.5$
4. $I=\mathbf{6.06}$ A

(The 3 cm of centre iron is at 0.6 T, so its $H$ is nearer 400. That changes $I$ by only 0.01 A.)
:::

=== sheet3 | sheets | Sheets 3, 4 and 5 | Transformers, solved (not in the final) | Sheets 3 to 5 and their model answers
::: watch Excluded from the final
Kept so that nothing from Moodle is missing. Study it last.
:::
## Sheet 3: ideal
::: q 1. Reflected impedance
(a) Ratio 10:4, load 3 − j4. (b) 300:1200, $Z_p=400$. (c) $Z_p=60$, $Z_s=20$.
---
(a) $6.25(5\angle{-53.13°})=\mathbf{31.25\angle{-53.13°}}$ Ω · (b) $R=400/(1/4)^2=\mathbf{6400}$ Ω · (c) $a=\sqrt3=\mathbf{1.73}$
:::
::: q 2 and 3. Same circuit, load 1∠60° Ω
(2) $a=5$, $I_p=5\angle{-60°}$ A: $E_g$? (3) $I_p=30\angle{-40°}$ mA, $E=240\angle20°$ V: $a$?
---
(2) $E_g=5\angle{-60°}\times25\angle60°=\mathbf{125\angle0°}$ V · (3) $Z_p=8000\angle60°$, $a=\sqrt{8000}=\mathbf{89.44}$
:::
::: q 4. Taps
2000 turns between 2 and 0, 200 between 1 and 2, 300 between 1 and 3, $N_2=100$, 2400 V.
---
Tap 1: 2200 turns, **109.1** V · tap 2: 2000, **120** V · tap 3: 1900, **126.3** V
:::
::: q 5 and 6. Rating and speakers
(5) 24 kVA, 7200/120 V: current and power at unity and at 0.75. (6) 18 V, 100 Ω source, $a=5$, speaker 4 Ω or 8 Ω.
---
(5) $I_s=\mathbf{200}$ A, $P=\mathbf{24}$ kW and **18** kW
(6) 4 Ω: reflects 100 Ω, $I=0.09$ A, $P=\mathbf{0.81}$ W. 8 Ω: 200 Ω, 0.06 A, **0.72** W. The 4 Ω wins because it matches the 100 Ω source.
:::
## Sheet 4: practical
::: q 1 to 4. Turns and flux
(1) 3000/200 V, 50 Hz, 150 cm², 80 turns low side: $B_{max}$, $N_p$. (2) 40 kVA, 3300/240, 660 turns: $N_s$, flux, currents. (3) 1900 → 240 V, 1.5 V/turn, 1.2 T: turns, area, $I_s$ at 10 kVA. (4) 200 kVA, 2000/250, 25 turns low side.
---
(1) $\varphi=11.3$ mWb, $B=\mathbf{0.75}$ T, $N_p=\mathbf{1200}$
(2) $N_s=\mathbf{48}$, $\varphi=\mathbf{22.5}$ mWb, $I_p=\mathbf{12.12}$, $I_s=\mathbf{166.67}$ A
(3) $N_p=\mathbf{1267}$, $N_s=\mathbf{160}$, $\varphi=6.76$ mWb, $A=\mathbf{56.3}$ **cm²** (the model answer writes mm²), $I_s=\mathbf{41.67}$ A
(4) $\varphi=\mathbf{45}$ mWb, $I_s=\mathbf{800}$ A, $N_p=\mathbf{200}$
:::
::: q 5 to 8
(5) 10 kVA, ratio 300/23, 1500 V, 60 Hz. (6) 6000/250 V, 0.06 Wb, 50 Hz. (7) 50 kVA, 500/100 V, 130 cm², 1.1 T, 200 A/cm². (8) 7.2 kV, $a=0.2$, $I_s=3$ A.
---
(5) $E_s=\mathbf{115}$ V, $I_p=\mathbf{6.67}$, $I_s=\mathbf{86.96}$ A. With 300 primary turns $\varphi=1500/(4.44\cdot60\cdot300)=\mathbf{18.8}$ mWb
(6) $N_p\approx\mathbf{450}$, $N_s\approx\mathbf{19}$
(7) $\varphi=14.3$ mWb, $N_p=\mathbf{158}$, $N_s=\mathbf{32}$, $I_p=100$ A → **0.5** cm², $I_s=500$ A → **2.5** cm²
(8) $I_p=3/0.2=15$ A, $S=7200(15)=\mathbf{108}$ kVA
:::
::: q 9 to 13
(9) 4.8 kVA, SCT 172 W, core 106 W, unity. (10) 48 kVA, 1200/120: max VA at 0.8, max power at 0.75, is 45 kW at 0.6 too much? (11) $V_p=120\angle40°$: (a) 4 + j6, 3:1, 2 Ω. (b) 2 + j3, 4:1 then 1:2, 6 Ω. (12) 1220 V. (13) 48 kW, core 280, copper 450 W.
---
(9) $\dfrac{4800}{4800+106+172}=\mathbf{94.5\%}$
(10) **48 kVA** at any power factor · $48(0.75)=\mathbf{36}$ kW · $45/0.6=75$ kVA > 48: **overloaded**
(11a) $Z_T=22+j6=\mathbf{22.8\angle15.26°}$, $I_p=\mathbf{5.26\angle24.74°}$, $I_s=\mathbf{15.79\angle24.74°}$ A, $V_s=\mathbf{31.6\angle24.74°}$ V (the handwritten answer adds the angles: the correct sign is 40 − 15)
(11b) 6 Ω → 1.5 Ω → 24 Ω: $Z_T=26+j3=\mathbf{26.17\angle6.58°}$, $I_p=\mathbf{4.58\angle33.42°}$, load current **9.17∠33.42°** A, $V=\mathbf{55\angle33.42°}$ V
(12) $I_g=\mathbf{2.12\angle{-45°}}$, $I_L=\mathbf{21.2\angle{-45°}}$ A, $V_L=\mathbf{120}$ V
(13) $\eta=\dfrac{48000}{48730}=\mathbf{98.5\%}$. Maximum when copper = core = 280 W, at **unity** power factor.
:::
## Sheet 5: efficiency
::: q 1 to 5
(1) 100 kVA, core 1.5, copper 1 kW: full unity, half at 0.8. (2) 440/110 V, 0.5 Ω and 0.04 Ω, 200 W on short circuit: current for maximum η, η. (3) 200 kVA, 98% at full load and 0.8, maximum at ¾ load. (4) 100 kVA, both 2.5 kW: 65 kVA at 0.8. (5) 100 kVA, 600 W, 1.5 kW: full at 0.8, half at unity.
---
(1) **97.56%**, and half load $\dfrac{40000}{40000+1500+250}=\mathbf{95.81\%}$ (the model answer writes 93.81%, a slip)
(2) $R_{eq,s}=0.04+\dfrac{0.5}{16}=0.071$ Ω. Taking 200 W as the loss to match: $I_s=\sqrt{200/0.071}=\mathbf{53}$ A, $\eta=\dfrac{110(53)}{110(53)+400}=\mathbf{93.6\%}$
(3) Losses at full load 3265 W, $P_{cor}=0.5625P_{cu}$: $P_{cu}=\mathbf{2090}$ W, $P_{cor}=\mathbf{1176}$ W, half load **97.92%**
(4) **93.6%** · (5) **97.44%**, **98.09%**
:::
::: q 6 to 10
(6) 150 kVA, 1.5 and 2 kW: full at 0.8, half at unity. (7) the lecture example. (8) 500/250 V, output 8 kW, constant loss 150 W, takes 21 A at 0.8 from 500 V: variable loss (assignment). (9) 500 kVA, 4000/500 V, 0.2 and 0.002 Ω, 2500 W, 0.8. (10) 100 kVA, 1.2 and 2 kW at 0.8.
---
(6) **97.17%**, **97.4%** · (7) **98.53%**, **97.78%**
(8) $P_{in}=500(21)(0.8)=8400$ W, losses 400 W, variable **250** W
(9) $I_p=125$ A, $R_{eq}=0.2+0.002(64)=0.328$ Ω, $P_{cu}=\mathbf{5125}$ W, $\eta=\mathbf{98.13\%}$
(10) half **95.92%**, full **96.15%**
:::

=== sheet6 | sheets | Sheets 6, 7 and 8 | Induction machine, solved | Sheets 6 to 8. Sheet 8 has no model answer on Moodle
## Sheet 6: speeds
::: q 1. 60 Hz, 4-pole, 1710 rpm
(a) fields to stator structure (b) rotor frequency (c) stator mmf to rotor structure (d) stator mmf to stator structure (e) stator mmf to stator field
---
$n_s=1800$, $s=0.05$. (a) **1800** rpm (b) **3** Hz (c) **90** rpm (d) **1800** rpm (e) **0**
:::
::: q 2. WRIM against SCIM
---
Wound rotor: windings like the stator, brought out to three slip rings, external resistance possible, high starting torque, more expensive. Squirrel cage: bars shorted by end rings, no access, low starting torque, simple and cheap.
:::
::: q 3 to 6
(3) 5 hp, 208 V, 60 Hz, 1746 rpm. (4) 460 V, 100 hp, 60 Hz, 6-pole, $s=0.03$, $a=2$. (5) the same with $s=0.06$. (6) 6-pole, 50 Hz, 952 rpm.
---
(3) **4** poles, $s=\mathbf{0.03}$, $f_r=\mathbf{1.8}$ Hz, rotor field to stator field **0**, to stator structure **1800** rpm
(4) $n_s=\mathbf{1200}$, $n_r=\mathbf{1164}$, $f_r=\mathbf{1.8}$ Hz, slip **36** rpm, $E_2=\dfrac{0.03}2\cdot\dfrac{460}{\sqrt3}=\mathbf{3.98}$ V, relative speeds 0, 1200, 36
(5) 1200, **1128**, **3.6** Hz, **72** rpm, **7.97** V, relative speeds 0, 1200, 72
(6) $n_s=\mathbf{1000}$ rpm, slip **48** rpm
:::
## Sheet 7: power
::: q 1 and 2
Draw the approximate circuit. Then the 208 V, 20 hp motor.
---
The drawing and the full solution are in [Lecture 4](#lec4).
:::
::: q 3. Input to the rotor circuit is 3000 W, 4-pole, 60 Hz, 1000 rpm
Rotor copper loss?
---
$s=\dfrac{800}{1800}=0.444$, and the rotor input is $P_g$: $P_{cu_r}=0.444(3000)=\mathbf{1333}$ W (the model answer rounds $s$ to 0.44: 1320 W)
:::
::: q 4. 440 V, Y, 60 A at 0.866, slip 6%
Stator copper loss 2700 W, core + rotational 3600 W. Efficiency?
---
1. $P_{in}=3\cdot\dfrac{440}{\sqrt3}(60)(0.866)=\mathbf{39599}$ W
2. Model answer: $P_{out}=39599-2700-3600=33299$ W, $\eta=\mathbf{84\%}$
3. But the rotor copper loss is missing, and the slip was given for it: $P_g\approx39599-2700-3600=33299$, $P_{cu_r}=0.06(33299)=1998$ W, $P_{out}=31301$ W, $\eta\approx\mathbf{79\%}$. This is the complete answer.
:::
::: q 5. 40 hp at 82%, all losses equal
Slip?
---
$P_{in}=36390$, each loss 1637.6, $P_m=31477.6$, $P_g=33115$ W, $s=\mathbf{0.049}$
:::
::: q 6. 4-pole, 60 Hz, mechanical loss 500 W, $s=5\%$, 30 hp
Rotor input, output and developed torque?
---
$P_m=22380+500=22880$, $P_g=\dfrac{22880}{0.95}=\mathbf{24084}$ W, $T_{out}=\dfrac{22380}{2\pi(1710/60)}=\mathbf{124.98}$, $T_g=\dfrac{24084}{2\pi(30)}=\mathbf{127.8}$ N·m
:::
## Sheet 8: tests
::: q 1. 20 hp, 400 V, 50 Hz, Y (4-pole assumed for the torque)
NLT: 400 V, 9 A, 720 W. BRT: 220 V, 50 A, 900 W. Parameters, losses, $s=0.05$, DOL.
---
1. $R_{eq}=0.12$, $Z_{eq}=2.54$, $X_{eq}=2.54$: $R_1=R_2'=\mathbf{0.06}$, $X_1=X_2'=\mathbf{1.27}$ Ω
2. $\theta_0=83.37°$, $I_c=1.04$, $R_c=\mathbf{222.2}$ Ω, $I_m=8.94$, $X_m=\mathbf{25.8}$ Ω
3. $P_{cor}=P_{rot}=\dfrac{720-14.6}2=\mathbf{352.7}$ W
4. $I_2'=\dfrac{230.94}{0.12+1.14+j2.54}=\mathbf{81.5\angle{-63.6°}}$ A, $I_1=90.5$ A
5. $P_{cu_r}=1196$, $P_{cu_s}=1475$, $P_{in}=18296$ W, $\eta=\mathbf{81.55\%}$
6. DOL: $I_2'=\mathbf{90.9\angle{-87.3°}}$ A, $P_g=1488$ W, $T=\mathbf{7.89}$ N·m (true $\omega$: 9.47)
:::
::: q 2 and 3. No-load only: 6.8 A, 390 W, 220 V, $R_1=0.1$ Ω, friction 120 W (assignment)
$X_m$ and $R_c$ in Y, then in Δ.
---
Course method: Y: $\theta_0=81.34°$, $R_c=\mathbf{124.1}$ Ω, $X_m=\mathbf{18.89}$ Ω. Δ: $\theta_0=85.01°$, $R_c=\mathbf{372.3}$ Ω, $X_m=\mathbf{32.48}$ Ω
More exact: the core loss alone is $390-120-3(6.8)^2(0.1)=256.1$ W. Then $R_c=\dfrac{3V^2}{256.1}=189$ Ω in Y and 567 Ω in Δ. The question gives friction and $R_1$, so mention it.
:::
::: q 4. Blocked rotor of the same motor: 30 A, 480 W, 36 V
Full circuit?
---
$R_{eq}=0.178$, $Z_{eq}=0.693$, $X_{eq}=0.67$: $R_1=R_2'=\mathbf{0.089}$, $X_1=X_2'=\mathbf{0.335}$ Ω, with $R_c=124.1$ and $X_m=18.89$ Ω from question 2.
(With the given $R_1=0.1$: $R_2'=0.078$ Ω.)
:::
::: q 5. 440 V, 60 Hz. NLT 440 V, 10 A, 7600 W. BRT 180 V, 40 A, 6240 W
Parameters, losses, $s=0.04$, DOL (Y and 4-pole assumed).
---
1. $R_{eq}=1.3$, $Z_{eq}=2.6$, $X_{eq}=2.25$: $R_1=\mathbf{0.65}$, $X_1=\mathbf{1.12}$ Ω
2. $\theta_0=4.26°$, $R_c=\mathbf{25.5}$ Ω, $X_m=\mathbf{342}$ Ω, $P_{cor}=P_{rot}=\mathbf{3702.5}$ W
3. $I_2'=\mathbf{14.9\angle{-7.58°}}$ A, $I_1=24.9$ A, $P_{cu_r}=433$, $P_g=10823$, $P_m=10390$ W
4. No hp is given: $P_{out}=P_m-P_{rot}=6688$ W, $P_{in}=P_g+P_{cor}+P_{cu_s}=15735$ W, $\eta=\mathbf{42.5\%}$
5. DOL: $I_2'=\mathbf{97.8\angle{-60°}}$ A, $P_g=18643$ W, $T=\mathbf{98.9}$ N·m
:::

=== sheet9 | sheets | Sheet 9 | Synchronous machine, solved | Sheet 9 and its model answer
::: q 1. Alternator, 0.8 leading
440 V, 10 kVA, 60 Hz, 1200 rpm, $X_s=50.8$ Ω. $E_f$ and δ at rated output?
---
1. $I_a=\dfrac{10000}{\sqrt3(440)}=13.12\angle{+36.87°}$ A
2. $V_t=254.03$ V, $jI_aX_s=666.6\angle126.87°=-399.9+j533.3$
3. $E_f=-145.9+j533.3=\mathbf{552.9\angle105.3°}$ V

Quadrant: $\tan^{-1}$ shows −74.7°. Real part negative, imaginary positive: add 180°.
:::
::: q 2. The same machine as a motor, 440 V, same excitation
(a) 5 kW mechanical: δ? (b) $I_a$ and power factor? (c) maximum torque and power? (d) current and power factor then?
---
1. (a) $\dfrac{3(552.9)(254.03)}{50.8}=8294$ W, $\sin\delta=\dfrac{5000}{8294}$, $\delta=\mathbf{37.07°}$
2. (b) Motor: $E_f=552.9\angle{-37.07°}$, $I_a=\dfrac{254.03-E_f}{50.8\angle90°}=\mathbf{7.52\angle29.3°}$ A, **0.872 leading**
3. (c) $P_{max}=\mathbf{8294}$ W, $T=\dfrac{8294}{2\pi(20)}=\mathbf{66}$ N·m
4. (d) $\delta=90°$: $I_a=\dfrac{254.03+j552.9}{50.8\angle90°}=\mathbf{11.98\angle{-24.7°}}$ A, **0.909 lagging**
:::
::: q 3. Minimum excitation
60 MVA, 13.2 kV, $X_s=6$ Ω, shaft input 50 MW, rotational loss 2 MW.
---
1. Generator: $P_d=50-2=48$ MW
2. Minimum $E_f$ means $\sin\delta=1$: $E_f=\dfrac{48\times10^6(6)}{3(7621)}=\mathbf{12597}$ V per phase
:::

=== final25 | exam | Final Fall 2025, solved | 40 marks, 3 hours | ESE551 Final Fall 2025, recalculated
## Question 1 (15)
::: q 1A. Square core with a gap (3.5)
Outer side 8 cm, thickness 2 cm, depth 1.5 cm, gap 0.5 cm, 500 turns, $\mu_r=5000$, flux 6 mWb. (i) Gap area. (ii) Effective core length. (iii) $H$ of the steel.
---
1. (i) $A_g=1.1(2)(1.5)=\mathbf{3.3}$ cm²
2. (ii) $l=4(8)-4\left(\dfrac{2+2}{2}\right)\!-0.5$: each side is $8-2=6$ cm, so $4(6)-0.5=\mathbf{23.5}$ cm
3. (iii) $B=\dfrac{6\times10^{-3}}{3\times10^{-4}}=20$ T, $H=\dfrac{20}{4\pi\times10^{-7}(5000)}=\mathbf{3183.1}$ At/m
:::
::: q 1B. Faraday (2.5)
1500 turns, 200 mWb at 3 s, falls to 120 mWb, 10 V. Arrival time?
---
$\Delta t=\dfrac{1500(0.08)}{10}=12$ s, so $t=12+3=\mathbf{15}$ s
:::
::: q 1C. Synchronous alternator (9)
286 kVA, 1.1 kV, 50 Hz, 4-pole, $X_s=5$ Ω, unity. (i) $E_f$. (ii) As a motor with the same excitation and a power angle of 3°: $I_a$. (iii) Its power factor. (iv) Output torque as an alternator with a leading angle of 78°.
---
1. (i) $I_a=\dfrac{286000}{\sqrt3(1100)}=150.11\angle0°$ A, $V_t=635.09$ V
2. $E_f=635.09+j750.55=\mathbf{983.19\angle49.76°}$ V
3. (ii) $I_a=\dfrac{635.09-983.19\angle3°}{5\angle90°}=\dfrac{-346.75-j51.46}{5\angle90°}$ → model answer **70.11∠−81.56° A**
4. (iii) $\cos81.56°=\mathbf{0.15}$, model answer **lagging**
5. (iv) $P_e=3(635.09)(150.11)\cos78°=59462.8$ W, $n_s=1500$ rpm, $T=\dfrac{59462.8}{2\pi(1500/50)}=\mathbf{315.46}$ N·m
:::
::: watch Check of parts (ii) to (iv)
$-346.75-j51.46$ lies in the third quadrant, so its angle is not 8.44°. With the motor angle taken as $-3°$ the current is $70.11\angle{+81.56°}$, 0.15 **leading**, as expected when $|E_f|>|V_t|$. In (iv) the true $\omega$ is $2\pi(1500)/60$, which gives 378.55 N·m. The marks follow the numbers in the solution above.
:::
## Question 2 (15)
::: q 2A. Induction machine (6)
85 V, 20 hp, 60 Hz, 3-pole, **Δ**. $R_1=0.23$, $R_2'=0.3$, $X_1=X_2'=0.4$, $R_c=10$ Ω, rotational loss 300 W, $s=5\%$. Speed, both copper losses, efficiency.
---
1. $n_s=\dfrac{7200}3=2400$, $n_r=\mathbf{2280}$ rpm
2. $I_2'=\dfrac{85}{0.53+j0.8+5.7}=\dfrac{85}{6.28\angle7.32°}=13.54\angle{-7.32°}$ A, $P_{cu_r}=\mathbf{165}$ W
3. $I_m=0$ (no $X_m$ given), $I_c=8.5$ A, $I_1=22.04$ A, $P_{cu_s}=\mathbf{335.18}$ W
4. $P_{out}=14920$, $P_{cor}=3(8.5)^2(10)=2167.5$, $P_{in}=17887.7$ W, $\eta=\mathbf{83.41\%}$
:::
::: q 2B. DC shunt motor (9)
7 kW, $R_a=5$, $R_f=120$ Ω, $I_f=7$ A, mechanical loss 200 W. (i) Draw the circuit with names. (ii) $V_L$. (iii) $I_a$. (iv) Load current. (v) Load resistance.
---
!fig m:cn_sh_gen | (i) Drawing 1 mark, each of the five names 0.5.
1. (ii) $V_L=I_fR_f=7(120)=\mathbf{840}$ V
2. (iii) $P_d=7200=(840-5I_a)I_a$, $I_a^2-168I_a+1440=0$, $I_a=\mathbf{9.06}$ A
3. (iv) $I_t=I_a-I_f=9.06-7=\mathbf{2.06}$ A (course form. A real motor draws $9.06+7=16.06$ A)
4. (v) $R_L=\dfrac{840}{2.06}=\mathbf{407.77}$ Ω
:::
## Question 3 (10)
::: q 3A. Sketch the hysteresis loop and name the three states (4)
---
!fig hyst | (1) Saturation, (2) remanence, (3) coercivity.
:::
::: q 3B. Induction motor, 10 hp, 70%, all losses equal (6)
(i) Draw the power flow with symbols. (ii) Mechanical power. (iii) Slip.
---
!fig pfim | (i)
1. $P_{in}=\dfrac{7460}{0.7}=10657.14$ W, each loss $=\mathbf{799.29}$ W
2. (ii) $P_m=7460+799.29=\mathbf{8259.29}$ W
3. (iii) $P_g=8259.29+799.29=9058.58$ W, $s=\dfrac{799.29}{9058.58}=\mathbf{0.09}$
:::

=== final24 | exam | Final Fall 2024, solved | 40 marks | ESE551 Final Fall 2024, recalculated
## Question 1 (10)
::: q 1A. T-shaped core (3)
Section 1: laminated steel ($K_{st}=0.8$, $\mu_r=3000$). Section 2 (the leg): iron, 3 × 2 cm, $\mu_r=5000$. $\varphi_1=6$ mWb and $\varphi_2$ is three times $\varphi_3$. $H$ in section 2?
---
1. $\varphi_1=\varphi_2+\varphi_3=4\varphi_3$, $\varphi_3=1.5$, $\varphi_2=\mathbf{4.5}$ mWb
2. $B=\dfrac{4.5\times10^{-3}}{6\times10^{-4}}=7.5$ T, $H=\dfrac{7.5}{4\pi\times10^{-7}(5000)}=\mathbf{1193.66}$ At/m

The stacking factor and 3000 belong to the other section: extra data.
:::
::: q 1B. Faraday (2)
1300 turns, 200 mWb, 4 s, 9.75 V. Final flux?
---
$\Delta\varphi=-\dfrac{9.75(4)}{1300}=-30$ mWb, $\varphi_{end}=\mathbf{170}$ mWb
:::
::: q 1C. Three transformers in a chain (5, topic now excluded)
150∠28° V, $R=2$, $X=6$ Ω, ratios 3:8 then 5:2, load 8 + j10 Ω.
---
1. $(5/2)^2(8+j10)=50+j62.5$, $(3/8)^2(50+j62.5)=7.03+j8.79$
2. $Z_T=9.03+j14.79=\mathbf{17.33\angle58.59°}$ Ω, $I_g=\mathbf{8.66\angle{-30.59°}}$ A
3. $I_L=\frac38\cdot\frac52\,I_g=\mathbf{8.11\angle{-30.59°}}$ A, $V_L=\mathbf{103.89\angle20.75°}$ V
:::
## Question 2 (13)
::: q 2A. Slip and powers (3)
930 rpm, 15 hp, 460 V, 4-pole, 50 Hz, mechanical loss 750 W.
---
$n_s=1500$, $s=\mathbf{0.38}$ · $P_m=11190+750=\mathbf{11940}$ W · $P_g=\dfrac{11940}{0.62}=\mathbf{19258}$ W
:::
::: q 2B. Induction machine, star (6)
85 V, 35 hp, 50 Hz, 3-pole. $R_1=0.13$, $R_2'=0.1$, $X_1=X_2'=0.25$, $R_c=15$, $X_m=10$ Ω, rotational 300 W, $s=7\%$.
---
1. $n_s=2000$, $n_r=\mathbf{1860}$ rpm, $V=49.07$ V
2. $I_2'=\dfrac{49.07}{1.56+j0.5}=\mathbf{29.92\angle{-17.77°}}$ A, $P_{cu_r}=\mathbf{268.56}$ W
3. $I_m=4.91$, $I_c=3.27$, $I_1=38.1$ A, $P_{cu_s}=\mathbf{566.13}$ W
4. $P_{cor}=481.18$, $P_{in}=26110+566.13+481.18+268.56+300=27725.9$ W, $\eta=\mathbf{94.17\%}$
:::
::: q 2C. Lap DC motor (4)
2-pole, 30 conductors, 25 A, 377 rad/s, 15 mWb. $E_a$ and $T_d$?
---
$K_T=\dfrac22\cdot\dfrac{30}{2\pi}=4.77$, $E_a=4.77(377)(0.015)=\mathbf{26.97}$ V, $T_d=4.77(25)(0.015)=\mathbf{1.79}$ N·m
:::
## Question 3 (17)
::: q 3A. DC series lap generator (8)
$E_a=700$ V, $I_a=6$ A, $R_a=25$, $R_{sr}=7$ Ω, mechanical loss 150 W. (i) Draw. (ii) Load voltage. (iii) Input and output power.
---
!fig m:cn_ser_gen | (i) Drawing 1, symbols 2.
1. (ii) $V_t=700-6(25+7)=\mathbf{508}$ V
2. (iii) Model answer: $P_{in}=V_tI_a=\mathbf{3048}$ W, $P_{cu}=900$ W, $P_{out}=3048-900-150=\mathbf{1998}$ W
:::
::: watch The power part uses the motor formula
For a real generator the terminals are the **output**: $P_{out}=V_tI_a=3048$ W and $P_{in}=E_aI_a+P_{rot}=4350$ W. The model answer uses the formula from the slides ($P_{in}=V_tI_a$) for both. Follow the slides to match the marking.
:::
::: q 3B. Synchronous motor, Δ (9)
260 kVA, 1 kV, 50 Hz, 4-pole, $X_s=15$ Ω, 0.68 lagging. (i) $E_f$. (ii) As an alternator with the same $|E_f|$ and δ = 20°: $I_a$. (iii) Power factor. (iv) Output power in hp.
---
1. (i) $\theta=-47.16°$, $I_a=\dfrac{260000}{\sqrt3(1000)}=150.11\angle{-47.16°}$ A. Δ: $V_t=1000$ V
2. $E_f=1000-2251.65\angle42.84°=-651.03-j1531.02$ → model answer $\mathbf{1663.67\angle66.96°}$ V
3. (ii) $I_a=\dfrac{1663.67\angle20°-1000}{15\angle90°}=\dfrac{800.7\angle45.29°}{15\angle90°}=\mathbf{53.38\angle{-44.71°}}$ A
4. (iii) $\cos44.71°=\mathbf{0.71}$ lagging
5. (iv) $P_e=3(1000)(53.38)(0.71)=113.7$ kW $=\mathbf{152.41}$ hp
:::
::: watch The angle in (i)
Both parts of $E_f$ are negative: third quadrant. The true angle is $66.96°-180°=\mathbf{-113.04°}$, negative as it should be for a motor. The rest only uses the size, so nothing else changes.
:::

=== final23 | exam | Final Fall 2023, solved | 40 marks | ESE551 Final Fall 2023, recalculated
## Question 1 (10)
::: q 1A. Three arms, coil in the centre (3)
$\varphi_1=3\varphi_3$, $\varphi_2=6$ mWb. Areas 10, 15 and 20 cm². $B_1$ and $B_3$?
---
$\varphi_2=\varphi_1+\varphi_3=4\varphi_3$: $\varphi_3=1.5$, $\varphi_1=4.5$ mWb. $B_1=\dfrac{4.5\times10^{-3}}{10\times10^{-4}}=\mathbf{4.5}$ T, $B_3=\dfrac{1.5\times10^{-3}}{20\times10^{-4}}=\mathbf{0.75}$ T
:::
::: q 1B. Draw the IM circuit with the rotor as reference, and the power flow with names (5)
---
!fig eqimr | Referred to the rotor: stator values get the prime.
!fig pfim | Input, stator copper, core, gap or developed, rotor copper, mechanical, rotational, output.
:::
::: q 1C. Faraday (2)
1500 turns, 8.75 V, 52 → 45 mWb. Time?
---
$\Delta t=\dfrac{1500(0.007)}{8.75}=\mathbf{1.2}$ s
:::
## Question 2 (15)
::: q 2A. Transformer efficiency (3, topic now excluded)
230 kVA, 2.5 kW iron, 7.5 kW copper. Full load at 62°, and the maximum.
---
$\cos62°=0.47$: $\eta=\mathbf{91.53\%}$. $x=\sqrt{2.5/7.5}=0.58$: $\eta_{max}=\mathbf{96.39\%}$
:::
::: q 2B. Induction machine (6)
172 V, 15 hp, 50 Hz, 3-pole, the same circuit as 2024, $s=7\%$.
---
1. $n_r=\mathbf{1860}$ rpm, $V=99.3$ V, $I_2'=\dfrac{99.3}{1.64\angle17.77°}=\mathbf{60.55\angle{-17.77°}}$ A
2. $P_{cu_r}=\mathbf{1100}$ W, $I_m=9.93$, $I_c=6.62$, $I_1=77.1$ A, $P_{cu_s}=\mathbf{2318.3}$ W
3. $P_{cor}=1972.1$, $P_{in}=11190+2318.3+1972.1+1100+300=16880.4$ W, $\eta=\mathbf{66.29\%}$
:::
::: q 2C. DC shunt motor (6)
4 kW, $R_a=5$, $R_f=130$ Ω, $I_f=5$ A, mechanical 600 W. $V_t$, $I_a$, efficiency.
---
$V_t=5(130)=\mathbf{650}$ V · $4600=(650-5I_a)I_a$, $I_a^2-130I_a+920=0$, $I_a=\mathbf{7.51}$ A · $P_{in}=V_tI_a=4881.5$ W, $\eta=\mathbf{81.94\%}$ (course definition: the field power $650\times5=3250$ W is not counted)
:::
## Question 3 (15)
::: q 3A. Separately excited motor (5)
$R_a=2$, $R_f=100$ Ω, $I_f=0.8$ A, $E_a=130$ V, $R_L=10$ Ω. Draw, then $I_a$.
---
!fig m:cn_sep_gen | Drawing 1, symbols 1.
$E_a=V_t-I_aR_a=I_aR_L-I_aR_a$, so $130=I_a(10-2)$ and $I_a=\mathbf{16.25}$ A
:::
::: q 3B. Speeds (3.5)
520 V, 2400 rpm, 50 Hz, 2-pole. Slip in rpm, rotor frequency, stator field to rotor structure, rotor field to rotor structure.
---
$n_s=3000$: **600** rpm · $s=0.2$, $f_r=\mathbf{10}$ Hz · **600** rpm · **600** rpm
:::
::: q 3C. Synchronous generator (6.5)
630 V, 50 Hz, 2-pole, 20 A, $X_s=15$ Ω, 0.35 lagging. $E_f$, maximum developed power in hp, rating.
---
1. $I_a=20\angle{-69.51°}$, $V_t=363.73$ V
2. $E_f=363.73+300\angle20.49°=644.74+j105.01=\mathbf{653.24\angle9.25°}$ V
3. $P_{max}=\dfrac{3(653.24)(363.73)}{15}=47520.6$ W $=\mathbf{63.7}$ hp
4. $S_r=\sqrt3(630)(20)=\mathbf{21.82}$ kVA
:::

=== mids | exam | Midterms, solved | Fall 2026, 2025, 2024 and 2023: the magnetism and IM parts | Midterm model answers, recalculated
Transformer parts are short here because they are excluded from the final.
## Fall 2026
::: q 1A. Effective length (2)
C-shape over a bar with two gaps: $l_1=30$, $l_2=46$, $l_g=0.5$ cm, top thickness $a=1$, bar $b=2$, sides $c=3$ cm. Total length of the core material?
---
$l=2(l_1-c)+2\left(l_2-l_g-\dfrac a2-\dfrac b2\right)=2(27)+2(44)=\mathbf{142}$ cm
:::
::: q 1B. Induction machine (4)
260 V, 50 Hz, 3-pole, slip 80 rpm. Speed, rotor frequency, rotor voltage with **rotor to stator** ratio 1 : 0.25.
---
$n_s=2000$, $n_r=\mathbf{1920}$ rpm · $s=0.04$, $f_r=\mathbf2$ Hz · $E_2=\dfrac{0.04}{0.25}\cdot\dfrac{260}{\sqrt3}=\mathbf{24.02}$ V
:::
::: q 1C and 2A. Transformer (7, excluded from the final)
OCT 400 V, 9.65 A, 660 W. SCT 120 V, 15 A, 800 W. Then 500 kVA, copper 4.5 kW, maximum at 372 kW and 0.8.
---
$R_c=242.4$, $X_m=42.06$, $R_{eq}=3.56$ (written 3.5), $Z=8$, $X_{eq}=7.17$, $R_p\approx1.78$, $X_p\approx3.6$ Ω. Then $x=0.93$, $P_{cor}=3892$ W, $\eta_{max}=98.35\%$, ¾ load at 0.65: 97.43%.
:::
::: q 2B. Laminated C-core with a steel bar (7)
$K_{st}=0.8$, two gaps of 1 cm, $a=25$, $b=4$, $c=3$, $d=40$, $f=2$, depth $e=1.5$ cm, 6 mWb, $\mu_r=7000$ (iron) and 9000 (steel). Ampere's law and total mmf.
---
$IN=H_{tb}l_{tb}+H_{left}l_{left}+H_{st}l_{st}+2H_gl_g$

| Part | $l$ (cm) | $A$ (cm²) | $B$ (T) | $H$ (At/m) | $Hl$ |
|---|---|---|---|---|---|
| left (laminated) | $40-4=36$ | $0.8(3)(1.5)=3.6$ | 16.67 | 1895 | 682 |
| top + bottom | $2(25-1.5)=47$ | $0.8(4)(1.5)=4.8$ | 12.5 | 1421 | 668 |
| steel bar | $36+2=38$ | $2(1.5)=3$ | 20 | 1768 | 672 |
| two gaps | $2(1)$ | $1.1(4.8)=5.28$ | 11.36 | 9.04 × 10⁶ | 180800 |

$mmf=\mathbf{182.82}$ kAt
:::
## Fall 2025
::: q 1A and 1B (6)
300 V, 50 Hz, 4-pole, slip 8%, ratio 6 : 10. Then 1300 turns, 200 mWb, 4 s, 9.75 V.
---
$n_s=1500$, $n_r=\mathbf{1380}$ rpm · $E_2=\dfrac{0.08}{0.6}\cdot\dfrac{300}{\sqrt3}=\mathbf{23.09}$ V · rotor field to rotor structure **120** rpm · final flux **170** mWb
:::
::: q 2B. Two loops with a gap in the centre arm (7)
$\mu_r=1000$, $a=2$, $b=3$, $l_1=12$, $l_2=20$, $l_3=35$, depth 1.5 cm, gap 1 mm, coil flux 6 mWb, right flux = 2 × centre flux, 2000 turns. Current?
---
1. Left loop: $IN=Hl_{left}+Hl_{centre}+Hl_{gap}$. Right loop: $0=Hl_{right}-Hl_{centre}-Hl_{gap}$
2. Add: $IN=Hl_{left}+Hl_{right}$. The gap drops out.
3. $\varphi_1=3\varphi_3$: $\varphi_3=2$, $\varphi_2=4$ mWb
4. Left: $l=(35-3)+2(12-1.5)=53$ cm, $A=4.5$ cm², $B=13.33$, $H=10607.7$, $Hl=5622$
5. Right: $l=2(20-1.5)+32=69$ cm, $B=8.89$, $H=7074.4$, $Hl=4881$
6. $IN=10503$, $I=\mathbf{5.25}$ A

The same core came in **Quiz 1** (models A, B and C) with other numbers.
:::
## Fall 2024
::: q 1A and 1B (5)
500 V, 50 Hz, 6-pole, 8%. Then a core with 3 Wb everywhere: $B_2=2.5$ T, $B_2=3B_3$, $A_1=A_2+A_3$. $B_1$?
---
$n_r=\mathbf{920}$ rpm, stator field to stator structure **1000** rpm
$A_2=1.2$, $B_3=0.83$, $A_3=3.6$, $A_1=4.8$ m², $B_1=\mathbf{0.62}$ T
:::
::: q 2B. Iron C-core with a laminated steel bar (7)
Depth 0.5 m, 0.3 Wb, two gaps of 1 cm, $K_{st}=0.75$, $\mu_r=70$ (iron) and 90 (steel), 9000 turns. Width 10 m, height 35 m, left 4 m, top and bottom 2 m, bar 1.2 m.
---
| Part | $l$ (m) | $A$ (m²) | $B$ (T) | $H$ | $Hl$ |
|---|---|---|---|---|---|
| left | 33 | 2 | 0.15 | 1705 | 56273 |
| top + bottom | 16 | 1 | 0.3 | 3410 | 54567 |
| steel | 34.2 | $0.75(1.2)(0.5)=0.45$ | 0.67 | 5924 | 202604 |
| gaps | 0.02 | 1.1 | 0.27 | 214860 | 4297 |

$IN=317741$, $I=\mathbf{35.3}$ A
:::
## Fall 2023
::: q 1A and 1C (5)
Window 8.5 × 5 cm, sides 1 cm, top and bottom 2 cm, $H=3500$, 100 turns: current? Then 500 V, 60 Hz, 4-pole, slip 630 rpm.
---
$l=2(9.5)+2(7)=33$ cm, $I=\dfrac{3500(0.33)}{100}=\mathbf{11.55}$ A
$n_s=1800$, $n_r=\mathbf{1170}$ rpm, $s=0.35$, $f_r=\mathbf{21}$ Hz, rotor field to rotor structure **630** rpm
:::
::: q 2B. Coil in the centre, two different gaps (9)
40 × 25 cm, centre width 2, others 4, depth 5 cm, $\mu_r=2000$, centre flux 5 mWb, gaps 1 cm (left) and 0.5 cm (right). Loops and total mmf.
---
1. Left: $IN=Hl_{centre}+Hl_{left}+Hl_{gap2}$. Right: $IN=Hl_{centre}+Hl_{right}+Hl_{gap1}$
2. Centre: $l=21$ cm, $A=10$ cm², $B=5$ T, $H=1989.4$, drop **417.8**
3. Sides: 2.5 mWb, $A=20$ cm², $B=1.25$, $H=497.4$. Gaps: $A_g=22$ cm², $B=1.14$, $H=907\times10^3$
4. Left + gap: $497.4(0.56)+9071.8\approx9450$. Right + gap: $497.4(0.565)+4535.9\approx4817$
5. Model answer: $\dfrac{9450(4817)}{9450+4817}=3190.6$, $mmf=417.8+3190.6=\mathbf{3.61}$ kAt
:::
::: watch Why step 5 is only the course method
Two parallel branches must have the **same** mmf drop. With different gaps the flux would not split equally, so 2.5 mWb each is not consistent. With the correct split the side drop is 6.34 kAt and the total is 6.76 kAt. The model answer uses the parallel-resistor rule, so use it if this exact type appears.
:::

=== quizzes | exam | Quizzes, solved | Quiz 1, 2 and 3, models A, B and C | Fall 2026 quizzes, recalculated
## Quiz 1: the two-loop core
The core and the method are in [Midterm Fall 2025, question 2B](#mids).
| | Model A | Model B | Model C |
|---|---|---|---|
| $\mu_r$, $a$, $b$ (cm) | 1000, 2, 3 | 2000, 2, 4 | 1000, 1, 5 |
| $l_1,l_2,l_3$ (cm) | 12, 20, 35 | 12, 20, 45 | 10, 20, 30 |
| flux (mWb): total, right, centre | 6, 4, 2 | 6, 4, 2 | 9, 6, 3 |
| left: $l$, $B$, $H$ | 53, 13.33, 10607.7 | 61, 10, 3978.9 | 40, 12, 9549.3 |
| right: $l$, $B$, $H$ | 69, 8.89, 7074.4 | 77, 6.67, 2653.9 | 60, 8, 6366.2 |
| **mmf** | **10.5 kAt** | **4.47 kAt** | **7.64 kAt** |

The other two questions of Quiz 1 were transformers: 3:6 is a step-up, $Z_p=\frac14(32\angle40°)=8\angle40°$, $E_g=40\angle{-20°}$ V. And 300 kVA, core 3.5 kW, 200 kW at 32°: $\eta_{max}=97.1\%$, $P_{cu}=5753$ W.

## Quiz 2: induction machine
::: q Question 1: parameters given, slip 4%
| | A | B | C |
|---|---|---|---|
| V, connection | 600, Δ | 600, Y | 500, Δ |
| f, poles | 50, 6 | 60, 6 | 60, 6 |
| $R_1,R_2',X_1=X_2'$ | 0.1, 0.3, 0.8 | 0.1, 0.3, 0.8 | 0.1, 0.3, 0.8 |

Find speed, current, developed power in hp, shaft torque.
---
| | A | B | C |
|---|---|---|---|
| $n_r$ (rpm) | **960** | **1152** | **1152** |
| $V$ per phase | 600 | 346.41 | 500 |
| $I_2'$ (A) | **77.22∠−11.89°** | **44.58∠−11.89°** | **64.35∠−11.89°** |
| $P_{cu_r}$ (W) | 5367 | 1789 | 3727 |
| $P_g$ | 134166 W = **179.85 hp** | 44716 W = **59.94 hp** | 93171 W = **124.89 hp** |
| $P_m$ (W) | 128799 | 42927 | 89444 |
| $T_m=P_m/\omega_s$ | **1024.95** N·m | **341.61** N·m | **711.77** N·m |

$Z=7.6+j1.6=7.77\angle11.89°$ in all three.
:::
::: q Question 2: from the tests, $s=0.07$
| | A | B | C |
|---|---|---|---|
| V, hp, connection | 500, 100, Y | 700, 50, Δ | 700, 25, Y |
| NLT | 500 V, 7 A, 1350 W | 700 V, 9 A, 1350 W | 700 V, 9 A, 1350 W |
| BRT | 170 V, 20 A, 1800 W | 170 V, 20 A, 6000 W | 170 V, 20 A, 5000 W |
---
| | A | B | C |
|---|---|---|---|
| $R_{eq},Z_{eq},X_{eq}$ | 1.5, 4.91, 4.67 | 5, 8.5, 6.87 | 4.17, 4.91, 2.59 |
| $R_1=R_2'$, $X_1=X_2'$ | **0.75, 2.34** | **2.5, 3.44** | **2.09, 1.3** |
| $\theta_0$, $R_c$, $X_m$ | 77.13°, **185, 42.3** | 85.9°, **1094, 78** | 82.89°, **364, 45.3** |
| $P_{cor}=P_{rot}$ | **619.9** W | **371.25** W | **421.1** W |
| $I_2'$ at 0.07 | **23.3∠−22.2°** | **18.03∠−10.2°** | **12.6∠−4.6°** |
| $I_2'$ DOL | **58.8∠−72.2°** | **82.35∠−54°** | **82.3∠−31.8°** |
| $I_1$ | 30.3 A | 27 A | 21.6 A |
| $\eta$ | **94.3%** | **81.2%** | **79.6%** |

(The model sheet prints 5.13 and 5.31 for $X_{eq}$ in model A, but its result uses 4.66.)
:::
## Quiz 3: synchronous and DC
::: q Question 1: synchronous generator, lagging
| | A | B | C |
|---|---|---|---|
| V, f, poles | 630, 50, 2 | 520, 60, 3 | 400, 50, 6 |
| $I_a$, $X_s$, pf | 20, 15, 0.35 | 15, 25, 0.35 | 12, 25, 0.42 |

$E_f$, developed power and torque?
---
| | A | B | C |
|---|---|---|---|
| θ | −69.51° | −69.51° | −65.17° |
| $V_t$ (V) | 363.73 | 300.22 | 230.94 |
| $jI_aX_s$ | 300∠20.49° | 375∠20.49° | 300∠24.83° |
| $E_f$ (V) | **653.24∠9.25°** | **664.58∠11.39°** | **518.74∠14.06°** |
| $P_d$ (W) | **7638.6** | **4728.3** | **3492.4** |
| $n_s$ (rpm) | 3000 | 2400 | 1000 |
| $T_d$ course ($n/f$) | **20.26** | **18.81** | **27.79** N·m |
| $T_d$ true ($n/60$) | 24.31 | 18.81 | 33.35 N·m |
:::
::: q Question 2: DC shunt motor. Draw it with names, then $E_a$
| | A | B | C |
|---|---|---|---|
| $V_t$, output, loss | 400 V, 5 kW, 600 W | 400 V, 4 kW, 200 W | 500 V, 6 kW, 300 W |
| $R_a$ | 5 Ω | 5 Ω | 5 Ω |
---
| | A | B | C |
|---|---|---|---|
| $P_d$ | 5600 | 4200 | 6300 W |
| equation | $I_a^2-80I_a+1120=0$ | $I_a^2-80I_a+840=0$ | $I_a^2-100I_a+1260=0$ |
| $I_a$ | **18.09** A | **12.43** A | **14.79** A |
| $E_a$ | **309.6** V | **337.9** V | **426** V |

$R_f$ is not needed for these parts.
:::

=== ideas | exam | Question ideas: keywords and steps | See the word, know the method | Lectures, sheets, quizzes and seven exams
| The question says | It is | Steps |
|---|---|---|
| effective length, dimensions in cm | mean path | [Lecture 1](#lec1) |
| gap, "neglect fringing" or not | gap area 1.1 or 1 | [Lecture 1](#lec1) |
| stacking factor, laminated | $A\times K_{st}$ | [Lecture 1](#lec1) |
| flux is double, triple, half of another | $\varphi_1=\varphi_2+\varphi_3$, solve | [Final 2024, 1A](#final24) |
| overall mmf, current, turns | table: $l,A,B,H,Hl$ | [Midterms](#mids) |
| flux changes steadily, induced voltage | Faraday | [Lecture 2](#lec2) |
| sketch, three states | hysteresis | [Lecture 2](#lec2) |
| slip, poles, relative to | speeds | [Lecture 4](#lec4) |
| turns ratio, rotor voltage | $E_2=\frac saE_1$ | [Lecture 4](#lec4) |
| equivalent circuit parameters given | the full IM question | [Lecture 4](#lec4) |
| NLT, BRT | tests | [Lecture 5](#lec5) |
| DOL, starting | $s=1$ | [Lecture 5](#lec5) |
| all losses are equal | $\dfrac{P_{in}-P_{out}}4$ | [Lecture 5](#lec5) |
| alternator, excitation voltage | $E_f=V_t+jI_aX_s$ | [Lecture 6](#lec6) |
| used now as a motor, same excitation | keep $\lvert E_f\rvert$ | [Lecture 6](#lec6) |
| maximum developed power | $\delta=90°$ | [Lecture 6](#lec6) |
| lap, wave, conductors | $K_T$ | [Lecture 7](#lec7) |
| shunt motor, rated output | quadratic in $I_a$ | [Lecture 7](#lec7) |
| draw the equivalent circuit | names on every current and voltage | [Lecture 7](#lec7) |

::: rule Before you calculate, write one line
**Machine? Generator or motor? Y or Δ? Which side is the reference? What is asked, in which unit?** Half of the wrong answers come from this line.
:::
::: tip Calculator
Use the complex mode in degrees. Keep the numbers inside brackets: `(600)/(0.4+1.6i+0.3/0.04×0.96)`, then convert to polar (r∠θ).
:::

=== suggest | exam | Suggested questions for the final | One full practice final in the published marks plan, with answers | Not from the lecturer
**Practice questions I wrote** to fit the published plan. Nobody can know the real exam. Time yourself: 3 hours.

::: q Q1A. Magnetism (3)
A core splits into two arms. $\varphi_1=8$ mWb and $\varphi_2=4\varphi_3$. Arm 2 is laminated ($K_{st}=0.9$), 4 × 2 cm, $\mu_r=4000$. $H$ in arm 2?
---
$\varphi_3=1.6$, $\varphi_2=6.4$ mWb, $A=0.9(8)=7.2$ cm², $B=8.89$ T, $H=\dfrac{8.89}{4\pi\times10^{-7}(4000)}=\mathbf{1768.4}$ At/m
:::
::: q Q1B. Induction machine (7)
415 V, 25 hp, 50 Hz, 4-pole, Y. $R_1=0.2$, $R_2'=0.15$, $X_1=X_2'=0.5$, $X_m=20$ Ω, rotational 350 W, $s=4\%$. Speed, $I_2'$, both copper losses, $P_g$, efficiency.
---
1. $n_r=\mathbf{1440}$ rpm, $V=239.6$ V
2. $Z=0.35+3.6+j1=4.07\angle14.21°$, $I_2'=\mathbf{58.8\angle{-14.21°}}$ A
3. $P_{cu_r}=\mathbf{1556}$ W, $P_g=\mathbf{38.9}$ kW
4. $I_m=11.98$, $I_1=70.78$ A, $P_{cu_s}=\mathbf{3006}$ W
5. $P_{in}=18650+3006+1556+350=23562$ W, $\eta=\mathbf{79.15\%}$
:::
::: q Q2A and Q2B. Magnetism (7)
(A) Rectangular core 12 × 10 cm outside, thickness 2 cm all around, depth 2 cm, one gap 2 mm, $\mu_r=3000$, flux 0.4 mWb, 400 turns. Current with fringing? (B) A 900-turn coil has 60 mWb at $t=2$ s and 4.5 V is induced until the flux is 40 mWb. When?
---
1. (A) $l=2(10)+2(8)-0.2=35.8$ cm, $A=4$ cm², $B=1$ T, $H=265.3$, drop 95
2. Gap: $A_g=4.4$ cm², $B_g=0.909$ T, $H_g=723.4\times10^3$, drop 1446.9
3. $I=\dfrac{1541.8}{400}=\mathbf{3.85}$ A
4. (B) $\Delta t=\dfrac{900(0.02)}{4.5}=4$ s, $t=\mathbf6$ s
:::
::: q Q2C. Synchronous machine (8)
200 kVA, 660 V, 60 Hz, 4-pole, Y, $X_s=1.2$ Ω, 0.8 lagging alternator. (i) $E_f$. (ii) Developed power and torque. (iii) The same excitation with δ = 10° as an alternator: $I_a$ and power factor.
---
1. (i) $I_a=174.95\angle{-36.87°}$ A, $V_t=381.05$ V, $jI_aX_s=209.95\angle53.13°=125.97+j167.96$
2. $E_f=507.02+j167.96=\mathbf{534.1\angle18.33°}$ V
3. (ii) $P_d=\dfrac{3(534.1)(381.05)}{1.2}\sin18.33°=\mathbf{160}$ kW, $n_s=1800$, $T=\mathbf{848.8}$ N·m
4. (iii) $I_a=\dfrac{534.1\angle10°-381.05}{1.2\angle90°}=\dfrac{144.93+j92.75}{1.2\angle90°}=\mathbf{143.4\angle{-57.4°}}$ A, **0.54 lagging**
:::
::: q Q3A. Induction machine, tests (7)
380 V, 15 hp, 60 Hz, 4-pole, Δ. NLT: 380 V, 5 A, 900 W. BRT: 100 V, 20 A, 2400 W. Parameters, losses, DOL current and torque.
---
1. $R_{eq}=2$, $Z_{eq}=5$, $X_{eq}=4.58$: $R_1=R_2'=\mathbf1$, $X_1=X_2'=\mathbf{2.29}$ Ω
2. $\theta_0=\cos^{-1}\dfrac{900}{3(380)(5)}=80.92°$, $R_c=\mathbf{481.3}$ Ω, $X_m=\mathbf{77}$ Ω
3. $P_{cor}=P_{rot}=\dfrac{900-75}2=\mathbf{412.5}$ W
4. DOL: $I_2'=\dfrac{380}{5\angle66.42°}=\mathbf{76\angle{-66.42°}}$ A, $P_g=17328$ W, $T=\mathbf{91.9}$ N·m
:::
::: q Q3B. DC machine (8)
A 5 kW shunt motor: $R_a=2$, $R_f=100$ Ω, $I_f=4$ A, mechanical loss 300 W, 1500 rpm. (i) Draw it with names. (ii) $V_t$. (iii) $I_a$ and $E_a$. (iv) Output torque. (v) Efficiency with $P_{in}=V_tI_a$.
---
1. (ii) $V_t=\mathbf{400}$ V
2. (iii) $5300=(400-2I_a)I_a$, $I_a^2-200I_a+2650=0$, $I_a=\mathbf{14.27}$ A, $E_a=\mathbf{371.5}$ V
3. (iv) $\omega=157.08$, $T_{out}=\mathbf{31.83}$ N·m
4. (v) $P_{in}=5708$ W, $\eta=\mathbf{87.6\%}$
:::

=== rules | rules | Revision sheet | Rules, steps, drawings and traps | All lectures except transformers
## Rules
::: rule Magnetism
$$B=\frac\varphi A\quad H=\frac B{\mu_0\mu_r}\quad F=IN=\varphi\Re\quad\Re=\frac l{\mu A}\quad\sum IN=\sum Hl\quad\varphi_1=\varphi_2+\varphi_3$$
$$A_g=1.1A_c\qquad A_{eff}=K_{st}A\qquad e=-N\frac{\Delta\varphi}{\Delta t}\qquad\lambda=N\varphi$$
Hysteresis: saturation, remanence, coercivity.
:::
::: rule Induction machine
$$n_s=\frac{120f}p\quad s=\frac{n_s-n_r}{n_s}\quad f_r=sf_s\quad E_2=\frac saE_1\quad I_2'=\frac V{R_{eq}+jX_{eq}+\frac{R_2'}s(1-s)}$$
$$P_{cu_r}=3I_2'^2R_2'=sP_g\quad P_m=(1-s)P_g\quad P_{out}=P_m-P_{rot}\quad P_{cu_s}=3I_1^2R_1\quad P_{cor}=3I_c^2R_c$$
$$P_{in}=P_{out}+P_{cu_s}+P_{cor}+P_{cu_r}+P_{rot}\qquad T=\frac P\omega\qquad\omega=2\pi\frac nf\ \text{(course)}$$
:::
::: rule IM tests
$$R_{eq}=\frac{P_b}{3I_b^2}\quad Z_{eq}=\frac{V_b}{I_b}\quad X_{eq}=\sqrt{Z^2-R^2}\quad\theta_0=\cos^{-1}\frac{P_0}{3V_0I_0}$$
$$R_c=\frac{V_0}{I_0\cos\theta_0}\quad X_m=\frac{V_0}{I_0\sin\theta_0}\quad P_{cor}=P_{rot}=\frac{P_0-3I_0^2R_1}2\quad\text{DOL: }s=1$$
:::
::: rule Synchronous machine
$$I_a=\frac{S_r}{\sqrt3V_{t}}\quad E_f=V_t\pm jI_aX_s\quad P_e=3V_tI_a\cos\theta\quad P_d=\frac{3E_fV_t}{X_s}\sin\delta\quad T_d=\frac{P_d}{\omega_s}$$
Plus for a generator, minus for a motor. Lagging −θ, leading +θ.
:::
::: rule DC machine
$$E_a=V_t\pm I_aR_a\quad E_a=K_T\omega\varphi=K_en\varphi\quad T_d=K_TI_a\varphi\quad K_T=\frac pa\frac Z{2\pi}\quad K_e=\frac pa\frac Z{60}$$
$$P_d=E_aI_a=P_{out}+P_{rot}\ \text{(motor)}\quad P_{in}=V_tI_a\quad V_t=I_fR_f\ \text{(shunt)}\quad E_a=V_t\pm I_a(R_a+R_{sr})\ \text{(series)}$$
Lap $a=p$, wave $a=2$.
:::
::: rule Constants
$\mu_0=4\pi\times10^{-7}$ H/m · 1 hp = 746 W · 1 inch = 2.54 cm · 1 cm² = 10⁻⁴ m² · Y: ÷ √3 · Δ: as it is
:::

## Steps for each question
::: idea Magnetic core: 10 marks with the theory
Draw the mean path → lengths in **m** → areas (gap × 1.1, stacked iron × $K_{st}$) → $B=\varphi/A$ in each part → $H$ from the curve or $\frac B{\mu_0\mu_r}$ → table $l,A,B,H,Hl$ → $IN=\sum Hl$.
Two loops: $\varphi_1=\varphi_2+\varphi_3$ and one Ampere equation for each loop.
:::
::: idea Induction machine: 14 marks with the drawings
$n_s$, $s$ → $V$ **per phase** → $I_2'$ → $I_c$, $I_m$ → $I_1$ → $P_{cu_r}$, $P_{cu_s}$, $P_{cor}$ → $P_g=\frac{P_{cu_r}}s$ → $P_m=(1-s)P_g$ → $P_{out}=P_m-P_{rot}$ → $P_{in}$ → η → $T=P/\omega$.
:::
::: idea The two tests
**BRT first**: $R_{eq},Z_{eq},X_{eq}$, halves for $R_1,R_2',X_1,X_2'$ → **NLT**: $\theta_0$, $I_c,I_m$, $R_c,X_m$ → $P_{cor}=P_{rot}$. DOL: $s=1$.
:::
::: idea All losses equal
$P_{in}=\frac{P_{out}}\eta$ → each loss $=\frac{P_{in}-P_{out}}4$ → $P_g=P_{out}+P_{rot}+P_{cu_r}$ → $s=\frac{P_{cu_r}}{P_g}$.
:::
::: idea Synchronous machine: 8 marks
θ with its sign (**lagging −, leading +**) → $I_a=\frac{S_r}{\sqrt3V_t}\angle\theta$ → $V_t$ per phase → $E_f=V_t\pm jI_aX_s$ → δ → "same excitation": keep $|E_f|$, new δ → $I_a$ → power factor → $P_d$, $T$.
:::
::: idea Shunt motor: 8 marks with the drawing
$P_d=P_{out}+P_{rot}$ → $E_a=V_t-I_aR_a$ → $R_aI_a^2-V_tI_a+P_d=0$ → **smaller** root → $E_a$ → $I_f=V_t/R_f$ → $T_d=P_d/\omega$ → η.
:::
## Draw from memory
!fig hyst | (1) Saturation, (2) remanence, (3) coercivity.
!fig eqim | Induction machine, referred to the stator.
!fig pfim | Power flow: five powers and four losses.
!fig m:ec_gen | Synchronous generator.
!fig m:cn_sh_gen | DC shunt.
!fig m:cn_ser_gen | DC series.
## Marks people lose
::: watch Check before you hand it in
Y without ÷ √3 · cm not changed to m · fringing used when the question says neglect · lagging written with + · the larger root in the shunt motor · a drawing without names (each name is 0.5) · hp not × 746 · an answer without its unit
:::
