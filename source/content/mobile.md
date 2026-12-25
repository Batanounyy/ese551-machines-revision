=== lec1 | lectures | Chapter 1a | Wireless basics, cells and clusters | Chapter 1, slides 1 to 66, and the introduction
## The system in one line
**Transmitter → channel → receiver.** The transmitter formats, source encodes, encrypts, channel encodes, multiplexes, modulates and amplifies. The receiver does the opposite in reverse order.

| Term | Meaning |
|---|---|
| source coding | removes redundancy: **fewer bits** |
| channel coding | adds controlled redundancy: **corrects errors** |
| modulation | puts the message on a high-frequency carrier |
| transducer | changes one form of energy to another (microphone) |
| modem | modulator + demodulator, the "brain" |
| attenuation | the signal gets weaker with distance |

**Wired**: secure, fast, little noise, but no mobility. **Wireless**: mobility and flexibility, but more noise, interference and security risk.

### Digital modulation
| Type | What changes | Bits per symbol |
|---|---|---|
| ASK | amplitude | 1 |
| FSK | frequency | 1 |
| BPSK | phase (0°, 180°) | 1 |
| QPSK | phase (4 values) | 2 |
| 8-PSK | phase (8 values) | 3 |
| 16-QAM, 64-QAM | amplitude and phase | 4, 6 |

### Transmission modes
| Mode | Direction | Example |
|---|---|---|
| Simplex | one way only | FM radio, TV, pager |
| Half duplex | two ways, **not at the same time** (switch, TDD) | walkie-talkie |
| Full duplex | two ways at the same time (duplexer, FDD) | mobile phone. Takes twice the bandwidth |

### Power units
::: rule dB family
$$\text{dB}=10\log\frac{P_{out}}{P_{in}}\qquad P_{dBm}=10\log\frac{P}{1\text{ mW}}\qquad P_{dBW}=10\log\frac{P}{1\text{ W}}\qquad P_{dBm}=P_{dBW}+30$$
dBi is gain against an isotropic antenna, dBd against a dipole: $0\text{ dBd}=2.14\text{ dBi}$. dBc is relative to the carrier.
:::

## Cells
One powerful transmitter serves few users. Many low-power transmitters, each covering a **cell**, let the same frequencies be used again and again.

| Cell | Diameter | Where |
|---|---|---|
| Macro | up to 20 km | remote areas |
| Micro | 400 m to 2 km | shopping centres, airports |
| Pico | 4 to 200 m | inside buildings |
| Femto | up to 40 m | inside rooms |

::: rule Smaller cells give
**More** capacity, handoffs, complexity and interference. **Less** transmit power in the mobile and the base station.
:::
**Why a hexagon?** Circles leave gaps or overlap. Triangles and squares do not have equal distance to all neighbours. The hexagon covers the area with no gaps, no overlap and the fewest cells.

- **Center-excited**: base station in the middle, omnidirectional antenna. **Edge-excited**: on three of the six corners, sectored antennas.
- **Four channels** of the air interface: FVC and RVC (forward and reverse voice), FCC and RCC (forward and reverse control). Forward = downlink.

## Clusters and frequency reuse
!fig cluster | A cluster of N = 7 repeated. Cells with the same letter use the same channels.
::: rule Geometry (know all of these)
$$A_{cell}=\frac{3\sqrt3}2R^2=2.6R^2\qquad d=\sqrt3R\qquad N=i^2+ij+j^2$$
$$D=\sqrt{3N}\,R\qquad Q=\frac DR=\sqrt{3N}\qquad\text{reuse factor}=\frac1N$$
Valid N: **1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28**
:::
**To find a co-channel cell**: move $i$ cells along a chain of hexagons, turn 60° counter-clockwise, move $j$ cells.
::: rule Capacity
$$K=\frac SN\text{ channels per cell}\qquad M=\frac{A_{total}}{N A_{cell}}\text{ clusters}\qquad C=MS=MKN$$
All the channels $S$ are used once in **every cluster**.
:::
| Small N | Large N |
|---|---|
| more clusters, **more capacity** | fewer clusters, less capacity |
| small Q, **more interference** | large Q, **better quality** |

::: ex Which cluster sizes are possible? {Chapter 1, example 1}
3, 8, 15, 21, 23, 30, 47
---
Only **3** ($i=1,j=1$) and **21** ($i=4,j=1$) can be written as $i^2+ij+j^2$.
:::
::: ex Number of cells, reuse distance {Chapter 1, examples 2 and 3}
(a) 1000 km², R = 2 km: how many cells? (b) N = 19, R = 2 km: D, and is there another shape?
---
(a) $A_{cell}=2.6(4)=10.4$ km², $1000/10.4=\mathbf{96}$ cells
(b) $D=2\sqrt{57}=\mathbf{15}$ km. Yes: $i=2,j=3$ instead of $i=3,j=2$, or turn clockwise.
:::
::: ex System capacity {Chapter 1, example 4}
1001 channels, N = 7, area 2100 km², cell 6 km².
---
$K=1001/7=\mathbf{143}$ · $M=2100/42=\mathbf{50}$ · $C=50(1001)=\mathbf{50050}$ channels
:::
::: ex With control channels and time slots {Chapter 1, examples 5 and 6}
(a) 30 MHz, N = 12, simplex channel 25 kHz, 10 control channels per cell, R = 5 km, 8 users per channel. (b) 12.5 MHz, duplex 30 kHz, 20 control channels in the system, N = 9, cell 8 km², area 3600 km².
---
(a) $D=5\sqrt{36}=\mathbf{30}$ km. Duplex = 50 kHz: 600 channels, 50 per cell, **40** for traffic, $40(8)=\mathbf{320}$ calls
(b) 416 − 20 = 396, $396/9=\mathbf{44}$ per cell · $R=\sqrt{8/2.6}=1.75$ km, $D=\mathbf{9}$ km · $3600/8=\mathbf{450}$ cells · $44(8)=\mathbf{352}$ calls
:::
::: watch Simplex or duplex?
"Simplex channel 25 kHz" for a two-way call needs **2 × 25 kHz**. If the band is given for the uplink only, use one direction.
:::

## Channel assignment
| Strategy | How | Good | Bad |
|---|---|---|---|
| **Fixed (FCA)** | each cell owns its channels. May **borrow** from a neighbour under MSC control | simple, little processing | call blocked when all are busy |
| **Dynamic (DCA)** | the MSC gives a channel for each call using real-time data (occupancy, traffic, RSSI) | better use, less blocking | heavy load on the MSC |
| **Hybrid (HCA)** | fixed set first, then the dynamic set | works well in heavy traffic | more complex |
::: mcq
Q: N = 4, R = 3 km. D is...
- 6 km
* 10.4 km
- 12 km
- 36 km
> $3\sqrt{12}=10.39$.
Q: Which value can be a cluster size?
- 5
- 8
- 14
* 12
> $i=j=2$ gives 12.
Q: Reducing N with the same cell size gives...
* more capacity and more interference
- more capacity and less interference
- less capacity and less interference
- no change
> More clusters, but the co-channel cells are nearer.
Q: 20 W in dBm is...
- 13
- 23
* 43
- 20
> $10\log20000$.
Q: A walkie-talkie is...
- simplex
* half duplex
- full duplex
- FDD
> Two ways but one at a time.
:::

=== lec1b | lectures | Chapter 1b | Interference, handoff, capacity and trunking | Chapter 1, slides 67 to 117
## Three kinds of interference
| Kind | Cause | Cure |
|---|---|---|
| **Near-far** | a near mobile covers a far one in the same cell | **power control** |
| **Adjacent channel** | imperfect filters let nearby frequencies in | good filters, keep channels apart |
| **Co-channel** | another cell uses the same frequency | **distance** (larger N). **Raising power does not help** |

On voice channels it causes cross talk. On control channels it causes missed and blocked calls.

::: rule Signal to interference ratio
$$\frac SI=\frac{(D/R)^n}{n_0}=\frac{(\sqrt{3N})^n}{n_0}\qquad n_0=6\text{ (first tier)}$$
$$N\ge\frac13\left(n_0\frac SI\right)^{2/n}$$
Change dB to a ratio **first**: $\dfrac SI=10^{dB/10}$. Then take the **next valid** N.
:::
::: ex Smallest N {Chapter 1, example 7 and Quiz 1}
$n=4$, six interferers. AMPS needs 18 dB, GSM needs 12 dB.
---
AMPS: $10^{1.8}=63.1=\dfrac{9N^2}6$, $N=6.49$, so **N = 7**. GSM: $15.85=\dfrac{9N^2}6$, $N=3.25$, so **N = 4**
:::
::: ex Check the candidates {Chapter 1, example 8}
15 dB needed. (a) $n=4$ (b) $n=3$. Choose from 3, 7, 12, 13.
---
(a) N = 7: $\dfrac{(4.583)^4}6=73.5$, that is **18.66 dB**. Enough: **N = 7**
(b) N = 7: 16.04 = 12.05 dB, too low. N = 12: $\dfrac{6^3}6=36=15.56$ dB. **N = 12**
:::
::: ex Minimum cell radius {Chapter 1, example 9}
N = 7, 890 MHz, $P_t=10$ W, gains 6 and 3 dBi, $n_1=2.5$ (own cell), $n_2=4$ (interferer), $S/I\ge26$ dB, one interferer, $d_0=1$ km.
---
1. $\lambda=0.337$ m, $P_r(d_0)=\dfrac{10(4)(2)(0.337)^2}{(4\pi)^2(1000)^2}=5.76\times10^{-8}$ W $=-42.4$ dBm
2. Own cell at the edge: $-42.4-25\log R$
3. Interferer at $D-R=4.58R-R=3.6R$: $-42.4-40\log(3.6R)=-42.4-22.25-40\log R$
4. $S/I=22.25+15\log R=26$, so $R=10^{3.75/15}=\mathbf{1.78}$ km (the slide writes 1.65)

$P_r(d_0)$ cancels. You only need $n_1$, $n_2$ and $D-R$.
:::

## Handoff
When the signal gets weak at the edge, the MSC gives the call a new channel in the next cell.
| Hard handoff | Soft handoff |
|---|---|
| **break before make** | **make before break** |
| one base station at a time, short cut | two or more at the same time, no cut |
| GSM | CDMA / UMTS |
!fig handoff | The margin gives the MSC time to finish before the signal is lost.
::: rule Handoff numbers
$$\Delta P=P_{r,HO}-P_{r,min}\qquad P_r(d)=P_0-10n\log\frac d{d_0}\qquad d=d_0\,10^{\frac{P_0-P_r}{10n}}\qquad\Delta t=\frac{d_{max}-d_{HO}}v$$
ΔP **too large**: unnecessary handoffs, load on the MSC. ΔP **too small**: not enough time, the call drops. Faster mobile: ΔP must **increase**.
:::
::: ex Handoff time {Chapter 1, example 10}
$P_0=0$ dBm at 1 m, $n=2.5$, $P_{min}=-88$, $P_{HO}=-80$ dBm, 80 km/h.
---
$d_{max}=10^{88/25}=3311$ m, $d_{HO}=10^{80/25}=1585$ m, $\Delta d=1726$ m, $\Delta t=\dfrac{1726}{22.2}=\mathbf{77.7}$ s
If the speed drops to 10 m/s the margin can **decrease**.
:::

## More capacity
| Method | Idea | Price |
|---|---|---|
| **Cell splitting** | divide a busy cell into smaller ones. R smaller, **D/R constant** | more base stations, more handoffs |
| **Sectoring** | three 120° or six 60° directional antennas. R constant, less interference, so smaller N. With 120° only **2** of 6 interferers remain | more antennas and handoffs, less trunking efficiency |
| **Microcell zone** | three zone sites, one base station. The channel follows the mobile | no handoff at the MSC. Good on highways |
| **Umbrella cell** | a big cell for fast users above small cells for slow users | |

**Repeater**: amplifies and re-sends everything, **noise too**: SNR is not better and **no capacity is added**. **Relay** (LTE type 1): decodes, corrects, encodes again, then amplifies: SNR improves.

## Trunking
A few channels are shared by many users, because not everybody calls at once.
::: rule Traffic
$$A_u=\lambda H\ \text{Erlang}\qquad A=N_{users}A_u\qquad N_{users}=\frac A{A_u}$$
$\lambda$ calls per **hour**, $H$ duration in **hours**. One Erlang = one channel busy for one hour.
$$P_b=\frac{A^C/C!}{\sum_{k=0}^CA^k/k!}=\text{GoS (Erlang B)}$$
:::
**Erlang B**: blocked calls are **cleared** (lost). **Erlang C**: blocked calls are **delayed** (queue). GoS = probability of blocking in the busiest hour.

| Channels | GoS 0.01 | 0.005 | 0.002 | 0.001 |
|---|---|---|---|---|
| 5 | 1.36 | 1.13 | 0.900 | 0.762 |
| 10 | 4.46 | 3.96 | 3.43 | 3.09 |
| 20 | 12.0 | 11.1 | 10.1 | 9.41 |
| 24 | 15.3 | 14.2 | 13.0 | 12.2 |
| 40 | 29.0 | 27.3 | 25.7 | 24.5 |
| 70 | 56.1 | 53.7 | 51.0 | 49.2 |
| 100 | 84.1 | 80.9 | 77.4 | 75.2 |

::: tip Not in the table?
Practice has an **Erlang B calculator** for any number of channels.
:::
::: ex Users per cell {Chapter 1, example 11}
$A_u=0.1$, GoS 0.5%: 5, 10, 20, 100 channels.
---
$1.13/0.1=\mathbf{11}$ · $3.96/0.1=\mathbf{39}$ · $\mathbf{111}$ (slide 110) · $\mathbf{809}$. Round **down**.
:::
::: ex Three operators {Chapter 1, example 12}
2 million people. A: 394 cells, 20 channels. B: 98 cells, 70. C: 49 cells, 100. GoS 1%, 2 calls per hour, 3 minutes.
---
1. $A_u=2(3/60)=0.1$ Erlang
2. A: $12/0.1=120$ users per cell, $\times394=\mathbf{47280}$ (2.36%)
3. B: $561(98)=\mathbf{54978}$ (2.75%). C: $841(49)=\mathbf{41209}$ (2.06%)
4. Total **143467**, **7.17%**
:::
::: ex The whole city {Chapter 1, example 13}
1300 km², N = 7, R = 2 km, 40 MHz, duplex 60 kHz, GoS 1%, $A_u=0.03$.
---
1. $A_{cell}=10.4$, cluster 72.8 km², $1300/72.8\approx\mathbf{18}$ clusters
2. $40000/60=666$ channels, $666/7=\mathbf{95}$ per cell
3. The slide reads the 100-channel row: $A=84.1$ Erlang per cell (exact value for 95: 79.4)
4. Total $84.1(7)(18)=\mathbf{10596.6}$ Erlang, users $=\dfrac{10596.6}{0.03}=\mathbf{353220}$
5. Users per channel $=353220/666=\mathbf{530}$ · at one time with 8 slots: $95(8)(7)(18)=\mathbf{95760}$
:::
::: mcq
Q: Co-channel interference is reduced by...
- raising the power of all cells
* increasing the reuse distance
- a sharper filter
- shorter calls
> Raising power raises the interference too.
Q: Soft handoff is...
- break before make
* make before break
- only in GSM
- without a base station
> The new link is ready before the old one is cut.
Q: A user makes 3 calls per hour of 4 minutes each. $A_u=$
- 12 E
- 0.75 E
* 0.2 E
- 0.02 E
> $3(4/60)$.
Q: In cell splitting, the ratio D/R...
* stays constant
- doubles
- halves
- becomes 1
> The geometry is only scaled.
Q: Erlang C is for systems where a blocked call...
- is lost
* waits in a queue
- is sent to another operator
- pays more
> B cleared, C delayed.
Q: A repeater...
- adds capacity
- improves SNR
* extends coverage but amplifies the noise too
- decodes and corrects errors
> The relay is the one that decodes.
:::

=== lec2 | lectures | Chapter 2 | Propagation, path loss, access and generations | Chapter 2, the propagation lecture and Sheet 3
## Why the signal gets weak
| Impairment | Scale | Cause |
|---|---|---|
| **Free space loss** | smooth, predictable | energy spreads with distance (inverse square) |
| **Large-scale fading** (shadowing) | slow | big obstacles: buildings, hills, trees |
| **Small-scale fading** (multipath, Doppler) | very fast, within half a wavelength | copies of the signal arrive at different times and add or cancel |

!fig fading | Received power against log distance: a line, plus slow shadowing, plus fast multipath.

| Mechanism | Happens when the object is |
|---|---|
| **Reflection** | very **large** compared with the wavelength |
| **Diffraction** | a sharp **edge**: the wave bends around it |
| **Scattering** | **small**, about a wavelength or less (lamp posts, signs) |
| **Refraction** | another **material**: the wave changes direction inside it |

## Which propagation for which system
**Line of sight**: satellite and microwave links. **Ground wave** follows the earth (low frequencies). **Sky wave** is reflected by the ionosphere. A cellular link is mostly **not** line of sight.
**Doppler shift**: when the mobile moves, the received frequency changes by $f_d=\dfrac v\lambda\cos\theta$.
**Fading cures**: **diversity** (send or receive the same signal at another time, on another frequency or with another antenna) and **equalisation** (undo the multipath distortion).
::: tip Why is the uplink on the lower frequency?
Lower frequency means less path loss, so the phone needs less power. The base station has mains electricity, so it takes the harder direction.
:::

## Free space model (line of sight)
::: rule Friis and FSPL
$$P_r=\frac{P_tG_tG_r\lambda^2}{(4\pi d)^2}\qquad\lambda=\frac cf\qquad G=\frac{4\pi A_e}{\lambda^2}$$
$$FSPL=32.4+20\log f_{MHz}+20\log d_{km}\qquad P_r=P_t+G_t+G_r-FSPL$$
Isotropic antenna: $G=0$ dBi.
:::
::: tip Fast free space
Distance × 2 costs **6 dB**. Distance × 10 costs **20 dB**. With exponent n: $10n\log$ of the ratio.
:::
::: ex Received power {Propagation lecture}
1.8 GHz, isotropic, $P_r(1\text{ km})=1$ µW. $P_r$ at 2, 5 and 20 km (a) free space (b) $n=3$ (c) $n=4$.
---
1. $1\,\mu W=-60$ dBW. $FSPL(1)=32.4+65.1=97.5$ dB, $P_t=37.5$ dBW
2. (a) **−66.02**, **−73.98**, **−86.02** dBW
3. (b) $-60-30\log(d)$: **−69.03**, **−80.97**, **−99.03** dBW
4. (c) $-60-40\log(d)$: **−72.04**, **−87.96**, **−112.04** dBW
:::

## Log-distance model (real environments)
::: rule Log-distance
$$P_r(d)=P_r(d_0)-10n\log\frac d{d_0}$$
| Environment | n |
|---|---|
| free space | 2 |
| urban | 2.7 to 3.5 |
| shadowed urban | 3 to 5 |
| in building, line of sight | 1.6 to 1.8 |
| obstructed in building | 3 to 6 |
| obstructed in factories | 4 to 6 |
:::
$d_0$: 1 km in large cells, 100 m or 1 m in small ones.

## Hata models (from Sheet 3)
::: rule Median path loss, urban
Okumura-Hata, up to 1500 MHz:
$$L=69.55+26.16\log f-13.82\log h_b-a(h_m)+(44.9-6.55\log h_b)\log d$$
Hata-COST 231, above 1500 MHz:
$$L=46.3+33.9\log f-13.82\log h_b-a(h_m)+(44.9-6.55\log h_b)\log d+C_M$$
Small and medium city: $a(h_m)=(1.11\log f-0.7)h_m-(1.56\log f-0.8)$
$C_M$: 0 dB medium city and suburban, **3 dB** metropolitan and downtown. $f$ in MHz, $d$ in km, heights in m.
:::
| Area | Correction |
|---|---|
| large city | $a=8.29(\log1.54h_m)^2-1.1$ up to 1500 MHz, $a=3.2(\log11.75h_m)^2-4.97$ above |
| suburban | $L_{urban}-2(\log\frac f{28})^2-5.4$ |
| open, rural | $L_{urban}-4.78(\log f)^2+18.33\log f-40.94$ |

::: rule Finding n from measurements (minimum mean square error)
$$n=-\frac{\sum P_i\log(d_i/d_0)}{10\sum(\log(d_i/d_0))^2}\qquad\text{when }P(d_0)=0\text{ dBm}$$
:::
::: watch Limits of the models
Okumura-Hata: 150 to 1500 MHz. COST 231: 1500 to 2000 MHz. Both: 1 to 20 km, base station 30 to 200 m, mobile 1 to 10 m, large cells only. The rural constant is 40.94 for a desert and 35.94 for countryside.
:::
::: ex Received power with COST 231 {Chapter 2, example 1.5}
1800 MHz, large city, $h_b=40$, $h_m=3$ m, $P_t=37.5$ dBW. Power at 2, 5, 10, 20 km?
---
1. $a(h_m)=3.2(\log35.25)^2-4.97=2.69$ dB
2. Slope $44.9-6.55\log40=34.41$
3. $L(2)=46.3+110.35-22.14-2.69+10.36+3=145.2$ dB
4. $P_r=37.5-L$: **−107.7, −121.4, −131.7, −142.1** dBW

The slide writes −104.69, −118.37, −128.73 and −139.08. It says $C_M=3$ dB but forgets to add it, so every value is 3 dB too good.
:::
::: ex Find n from four measurements {Chapter 2, example 1.6}
100, 200, 1000, 2000 m: 0, −25, −35, −39 dBm. Then the power at 4 km.
---
$n=\dfrac{25(0.301)+35+39(1.301)}{10(0.0906+1+1.693)}=\mathbf{3.35}$ · $P(4\text{ km})=-33.5\log40=\mathbf{-53.7}$ dBm
:::

## Multiple access
| | Users are separated by | Used in |
|---|---|---|
| FDMA | frequency, all the time | 1G |
| TDMA | time slot, whole channel | 2G (with FDMA) |
| CDMA | **code**, all time and frequency, part of the power | 3G |
| OFDMA | subcarriers **and** time | 4G |
| NOMA | **power** level | after 4G |

## Generations and the industry
| | Year | What |
|---|---|---|
| 0G | 1960 | car phone, 40 kg, one big tower |
| 1G | 1979 | analog voice, FM, FDMA, 30 kHz: AMPS, NMT, TACS |
| 2G | 1992 | digital, circuit switched, GSM |
| 2.5G, 2.75G | 1994 to 1998 | HSCSD, GPRS, EDGE |
| 3G | 1999 | UMTS, CDMA2000, 2 Mb/s |
| 4G | after 2006 | LTE, all IP |
| 5G | 2021 | 1 to 10 Gb/s, everything connected, cars |

AMPS: uplink 824 to 849, downlink 869 to 894 MHz, 832 channels: 790 voice and 42 control.
**Operators** (Orange, Vodafone, Etisalat, WE) sell the service. **Vendors** (Huawei, Ericsson, Samsung) sell the equipment. **Contractors** build and maintain the sites. A **cell site** has the BTS, antennas, GPS, backup power and the backhaul link.
::: ex Network capacity {Chapter 2, examples 1.1 and 1.2}
(a) GSM 900, N = 7, 2000 clusters. (b) 15 × 10 km, R = 0.8 km, 750 channels, 8 slots, N = 3 or 7.
---
(a) 124 channels, 17 per cell, **136** users per cell, 952 per cluster, **1 904 000** users
(b) $A_{cell}=1.663$ km². N = 3: 30 clusters, 2000 users per cell, $750(8)(30)=\mathbf{180\,000}$. N = 7: 13 clusters, about 857 users per cell, $\mathbf{78\,000}$
(For N = 7 the slide writes 285 users per cell: $\frac{750}7\times8=857$.)
:::
::: mcq
Q: Lamp posts and street signs cause...
- reflection
- diffraction
* scattering
- refraction
> Small objects.
Q: Free space: the distance becomes ten times larger. The received power falls by...
- 10 dB
* 20 dB
- 40 dB
- 6 dB
> $20\log10$.
Q: Shadowing is also called...
* large-scale fading
- small-scale fading
- Doppler
- diffraction
> Caused by large obstacles.
Q: For 2100 MHz you use...
- Okumura-Hata
* Hata-COST 231
- only free space
- Erlang B
> Above 1500 MHz.
:::

=== lec3 | lectures | Chapter 3 | GSM (2G) | Chapter 3, 73 slides, and lectures 5 and 6 of the lectures folder
## Numbers to memorise
| | P-GSM 900 | E-GSM 900 | DCS 1800 | PCS 1900 |
|---|---|---|---|---|
| Uplink (MHz) | 890 to 915 | 880 to 915 | 1710 to 1785 | 1850 to 1910 |
| Downlink (MHz) | 935 to 960 | 925 to 960 | 1805 to 1880 | 1930 to 1990 |
| Bandwidth | 25 MHz | 35 | 75 | 60 |
| Duplex distance | 45 MHz | 45 | 95 | 80 |
| Carriers | **124** | 174 | 374 | 299 |

Carrier 200 kHz, **FDMA + TDMA**, 8 users per carrier, **GMSK**, 270.833 kb/s, data 9.6 kb/s, speech 13 kb/s.
Security: SIM authentication, A5/x encryption, TMSI to hide the identity.

## Time structure
!fig burst | The normal burst: 156.25 bits in 577 µs.
| Part | Bits | Job |
|---|---|---|
| tail (2×) | 3 | always zeros, mark start and stop |
| data (2×) | 57 | encrypted speech or data |
| stealing flag (2×) | 1 | was this burst taken for **FACCH** signalling? |
| training sequence | 26 | estimate the channel, equalise **multipath** |
| guard period | 8.25 | about 30 µs, stops bursts overlapping |

::: rule Speed
$$R=\frac{156.25}{0.5769\text{ ms}}=270.833\text{ kb/s}\qquad\text{per user}=\frac{270.833}8=33.854\text{ kb/s}$$
Frame = 8 slots = 1250 bits = **4.615 ms**. Multiframe = 26 frames = **120 ms** (51 for broadcast channels).
:::
**Transmission chain**: speech encoder (13 kb/s) → channel encoder (22.8) → interleaver → ciphering → burst assembly (33.85) → modulator. Reception is the mirror.

**Power classes**: GSM 900 class 1 to 4 is 2, 0.8, 0.25, 0.13 W in the slides. GSM 1800 class 1 and 2 is 1 and 0.25 W. Why classes: battery, interference, range, design. BTS: 8 classes, 2.5 to 320 W for GSM 900, adjusted in 2 dB steps.

## Architecture (learn this drawing)
!fig gsm | Three subsystems. The blocks talk through the Um, Abis and A interfaces.
| Block | Job in one line |
|---|---|
| **MS** = ME + SIM | the phone. ME has the **IMEI**, SIM has the **IMSI** |
| **BTS** | radio: coding, ciphering, modulation, power control, timing advance |
| **BSC** | controls many BTSs: radio resources, **handover**, power |
| **TRAU** | speech 64 ↔ 13 kb/s, rate adaptation for data |
| **MSC** | switching, routing, paging, handover, **billing** |
| **GMSC** | the gate to other networks (PSTN) |
| **HLR** | permanent database, **one per network**: IMSI, MSISDN, services, current location |
| **VLR** | temporary copy for visitors in the MSC area: TMSI, LAI |
| **AuC** | Ki and algorithms A3, A8, makes the triples |
| **EIR** | IMEI lists: **white** (valid), **black** (stolen, barred), **grey** (watched) |
| **OMC** | fault, configuration, software and performance management |

RSS = MS + BSS (BTS, BSC, TRAU). NSS = MSC, GMSC, HLR, VLR, AuC, EIR. OSS = OMC. **NSS + OSS = core network**.

## Identities
::: rule Build the numbers
$$\text{IMSI}=\text{MCC (3)}+\text{MNC (2)}+\text{MSIN (10)}$$
$$\text{MSISDN}=\text{CC}+\text{NDC}+\text{SN}\qquad\text{(the number you dial)}$$
$$\text{LAI}=\text{MCC}+\text{MNC}+\text{LAC}\qquad\text{CGI}=\text{LAI}+\text{CI}$$
$$\text{IMEI}=\text{TAC (8)}+\text{SN (6)}+\text{CD (1)}=15\text{ digits},\ \texttt{*\#06\#}$$
:::
| Egypt | MCC | MNC | CC | NDC |
|---|---|---|---|---|
| Orange | 602 | 01 | 20 | 12 |
| Vodafone | 602 | 02 | 20 | 10 |
| Etisalat | 602 | 03 | 20 | 11 |

Other MCC: Germany 262, Canada 302, UAE 424. Other CC: Germany 49, USA 1, UK 44.

**Service areas, large to small**: national → PLMN (one operator) → MSC/VLR → location area → cell. The network pages a phone in its whole **location area**.
!fig areas | Each box is inside the next one.

## Call sequences
**Mobile to mobile**: MS-A → BTS → BSC → MSC-A → **HLR** (where is B?) → VLR-B gives the roaming number **MSRN** → MSC-B → **paging** through BSC and BTS → B answers → traffic channel → talk → MSC releases.
**Land to mobile**: PSTN dials the MSISDN → **GMSC** → asks the HLR (MAP "send routing information") → serving MSC → VLR → paging in the location area → TCH → talk.
**Mobile to land**: MS → BTS → BSC → MSC (checks authentication, balance, resources) → GMSC → PSTN → local exchange → rings.

## Channels
**Physical channel** = one time slot on one carrier (a lorry). **Logical channel** = what is inside (the load).
!fig gsmch | The logical channel tree.
| Channel | Direction | For |
|---|---|---|
| TCH/F, TCH/H | both | speech 13 or 6.5 kb/s (22.8 or 11.4 gross) |
| FCCH | down | frequency correction |
| SCH | down | time synchronisation, BSIC |
| BCCH | down | cell information |
| PCH | down | paging a mobile |
| **RACH** | **up** | the mobile asks for a channel |
| AGCH | down | the answer: here is your channel |
| SDCCH | both | call setup, authentication, SMS, location update |
| SACCH | both, slow | measurement reports, power, timing advance |
| FACCH | both, fast | **handover**. Steals slots from the TCH |

::: ex Customers of an operator {Chapter 3, example 3.3}
Two operators share 25 MHz. 200 kHz, N = 7, 3 sectors, 7 traffic channels per carrier, 1000 sites.
---
$12.5/0.2\approx63$ carriers · $63/7=9$ per site · **3 per sector** · $3(7)=21$ per sector, 63 per site · $\times1000=\mathbf{63000}$ users
:::

## Evolution
| | Generation | How | Top speed |
|---|---|---|---|
| **HSCSD** | 2.5G | circuit switched, joins n slots of 14.4 | $8(14.4)=115.2$ kb/s |
| **GPRS** | 2.5G | **packet** switched, adds **SGSN** and **GGSN**, codes CS-1 to CS-4 | $8(21.4)=171.2$ kb/s |
| **EDGE** | 2.75G | **8-PSK**, MCS-1 to MCS-9, link adaptation | $8(59.2)=473.6$, practical 384 kb/s |

GPRS codes: CS-1 9.05, CS-2 13.4, CS-3 15.6, CS-4 21.4 kb/s. CS-1 has the most protection, CS-4 none. In EDGE, MCS-1 to 4 use GMSK (8.4 to 17.6) and MCS-5 to 9 use 8-PSK (22.4 to 59.2).
::: mcq
Q: Which database is there only once per network?
- VLR
* HLR
- BSC
- BTS
> The VLR is one per MSC area.
Q: The training sequence is used to...
- encrypt
* estimate the channel and equalise multipath
- mark the end
- carry speech
> 26 known bits.
Q: The mobile asks for a channel on...
- AGCH
- PCH
* RACH
- BCCH
> The only common control channel in the uplink.
Q: A stolen phone is blocked by its...
- IMSI in the HLR
* IMEI in the EIR
- TMSI in the VLR
- MSISDN in the MSC
> Black list.
Q: GPRS with 4 slots of CS-2 gives...
* 53.6 kb/s
- 85.6 kb/s
- 13.4 kb/s
- 57.6 kb/s
> $4(13.4)$.
Q: LAI is made of...
- CC + NDC + SN
* MCC + MNC + LAC
- MCC + MNC + MSIN
- TAC + SN + CD
> Add CI and you get the CGI.
:::

=== lec4 | lectures | Chapter 4 | UMTS (3G) and WCDMA | Chapter 4, 75 slides
## Specifications
2G problems: coverage, low speed, quality, latency. 3G goals: capacity, spectral efficiency, multimedia, **2 Mb/s** indoors (below 10 km/h), **384 kb/s** up to 120 km/h, global roaming, works with 2G. Standard by **3GPP**.

| | UMTS |
|---|---|
| Uplink / downlink | 1920 to 1980 / 2110 to 2170 MHz, duplex distance 190 MHz |
| Channel | **5 MHz** |
| Access | **WCDMA**: same time, same frequency, different **code** |
| Chip rate | **3.84 Mcps** |
| Frame | 10 ms = 38400 chips = 15 slots of 2560 chips |
| Spreading factor | 4 to 256 up, 4 to 512 down |
| Modulation | QPSK down, BPSK up |
| Security | 128-bit, **mutual** authentication with USIM |

## Spreading
!fig dsss | Multiply by the code: narrow and tall becomes wide and low. Multiply again: back to narrow.
::: rule Spreading factor
$$SF=\frac{T_{bit}}{T_{chip}}=\frac{R_{chip}}{R_{bit}}=G_p\qquad R_{chip}=3.84\text{ Mcps}$$
$$\left(\frac SN\right)_{out}=\left(\frac SN\right)_{in}G_p\qquad\text{in dB: add }10\log G_p$$
High bit rate = **small** SF. Low bit rate = large SF.
:::
**To despread**: the receiver needs the same code, **synchronised**. Multiply chip by chip, add over one bit. Positive sum: bit +1. Negative: bit −1. **Zero: the code was not used.**
::: rule Orthogonal codes
$$\sum_iC_j(i)C_k(i)=0$$
**OVSF tree**: from a code $C$ make $(C,\ C)$ and $(C,\ -C)$. SF 4 codes: 1111, 11−1−1, 1−11−1, 1−1−11.
:::
!fig ovsf | The code tree. If a code is used, nothing below it can be used.
::: ex Two users, by hand {Method of figures 4.7 to 4.9}
$C_1=(1,-1,1,-1)$ sends +1. $C_2=(1,1,-1,-1)$ sends −1. Find the signal in the air and recover both.
---
1. User 1: $(1,-1,1,-1)$. User 2: $(-1,-1,1,1)$. Sum: $\mathbf{(0,-2,2,0)}$
2. × $C_1$: $(0,2,2,0)$, sum $+4$, $4/4=\mathbf{+1}$
3. × $C_2$: $(0,-2,-2,0)$, sum $-4$, $-4/4=\mathbf{-1}$
:::

## Capacity
::: rule Users per cell
$$N=\frac{G_p}{(E_b/I_0)(1+rif)}+1\qquad N_{Walsh}=\frac{R_{chip}}{R_{code}}\qquad N_{max}=\min(N,\ N_{Walsh})$$
$E_b/I_0$ as a **ratio**, not dB. $rif$ = interference from other cells (0 for a single cell).
:::
**Soft capacity**: there is no fixed number of channels. Each new user adds a little noise for everybody.
::: ex Users {Chapter 4, example 4.1}
$R_{bit}=15$ kb/s, $E_b/I_0=9$ dB.
---
$G_p=3840/15=256$, $9\text{ dB}=7.94$, $N=\dfrac{256}{7.94}+1=\mathbf{33}$ users
:::
::: ex Signal to noise {Chapter 4, examples 4.2 and 4.3}
(a) 4.8 kb/s, $P_s=25$ mW, $N=2$ W. (b) 9.6 kb/s, $G_p=26.02$ dB, 15 mW, 1.5 W.
---
(a) $G_p=800=29.03$ dB, in: $0.0125=-19.03$ dB, out: $\mathbf{10}$ dB
(b) $G_p=400$, $R_{chip}=\mathbf{3.84}$ Mcps, in −20 dB, out $4=\mathbf{6}$ dB
:::
::: ex Chip rate from the users {Chapter 4, example 4.4}
$E_b/I_0=10$ dB, 3.84 kb/s, 101 users.
---
$R_{chip}=3.84\times10^3(100)(10)=\mathbf{3.84}$ Mcps
:::
::: ex Interference or codes? {Chapter 4, example 4.5}
7.5 kb/s, Walsh rate 30 kb/s. (a) 10 dB, rif 0.6 (b) 5 dB, 0.6 (c) 5 dB, 0.2.
---
$G_p=512$, $N_{Walsh}=3840/30=128$
(a) $\dfrac{512}{10(1.6)}+1=\mathbf{33}$ (the slide writes 32) · (b) $\dfrac{512}{3.16(1.6)}+1=\mathbf{102}$ (the slide writes 89) · (c) 135.9, more than 128 codes: **128** users
:::

## Codes in WCDMA
| | Channelization (OVSF) | Scrambling (PN, Gold) |
|---|---|---|
| Changes the bandwidth? | **yes**, it spreads | **no** |
| Downlink | separates **users in one cell** | separates **cells** (512 primary) |
| Uplink | separates **services of one user** | separates **users** |
| How many | SF codes | $2^{18}-1$ down, $2^{24}$ up |

## Architecture (learn this drawing)
!fig umts | UE, UTRAN and core network, with the interface names.
| Interface | Between |
|---|---|
| **Cu** | USIM and ME |
| **Uu** | UE and Node B (radio) |
| **Iub** | Node B and RNC |
| **Iur** | RNC and RNC (**soft handover**) |
| **Iu** | RNC and core network (IuCS, IuPS) |

- **Node B** (= BTS): radio, modulation, CDMA coding, **closed loop** power control.
- **RNC** (= BSC): admission, handover, channel allocation, ciphering, **open loop** and outer loop power control.
- **Core**: circuit switched (MSC, GMSC) and packet switched (SGSN, GGSN). HLR, AuC, EIR shared.

## Channels
**Logical** = what type of information. **Transport** = how it is sent. **Physical** = the real frequency and code.
| Logical | |
|---|---|
| DTCH (both), CTCH (down) | traffic |
| BCCH, PCCH (down), DCCH, CCCH (both) | control |

| Transport | Direction |
|---|---|
| DCH | both, dedicated |
| DSCH, BCH, PCH, FACH | down |
| RACH, CPCH | **up** |

## Power control
Why: near-far effect, less interference = **more capacity**, battery.
!fig pc | Inner loop between Node B and UE, outer loop between RNC and Node B.
| Loop | Who | How often |
|---|---|---|
| **Open** | UE estimates the loss from the downlink pilot, sends, raises the power until it gets an answer | only at the start |
| **Inner (closed)** | Node B compares SIR with the target, sends **TPC** bits | **1500 times per second** |
| **Outer (closed)** | RNC compares BLER with the target, changes the SIR target | every 10 ms or more |

## Evolution
| | Release | Generation | Speed |
|---|---|---|---|
| UMTS | R99, R4 | 3G | 2 Mb/s |
| **HSDPA** | R5 | 3.5G | 14.4 Mb/s down |
| **HSUPA** | R6 | 3.75G | 5.76 Mb/s up (one slide says 15.76, a slip) |
| HSPA+ | R7 | 3.9G | 21 down, 12 up, MIMO, 64-QAM |
| Dual cell HSPA+ | R8 | 3.9G | 42 Mb/s |

**Six ideas of HSDPA**: adaptive modulation and coding (power fixed, rate changes), fast scheduling in **Node B**, **H-ARQ** with soft combining, short **TTI 2 ms** (was 10), new channels (HS-DSCH, HS-SCCH, HS-PDSCH with **SF 16**, HS-DPCCH), new MAC-hs.
| Scheduler | Gives the channel to | Result |
|---|---|---|
| Round Robin | each in turn | fair time, poor speed |
| Proportional Fair | best **relative** quality | good and fair |
| Max SIR | best quality | fastest, not fair |
::: rule HSDPA throughput
$$R=\frac{3.84\text{ Mcps}\times\text{bits per symbol}\times\text{code rate}\times\text{codes}}{SF=16}$$
16-QAM, rate ¾, 5 codes: $\dfrac{3.84(4)(0.75)(5)}{16}=\mathbf{3.6}$ Mb/s. Maximum: 16-QAM, rate 1, 15 codes: **14.4** Mb/s
:::
::: mcq
Q: $R_{bit}=30$ kb/s. SF =
- 256
* 128
- 64
- 512
> $3840/30$.
Q: In the downlink, different cells are separated by...
- channelization codes
* scrambling codes
- time slots
- frequencies
> Channelization codes separate the users inside the cell.
Q: The interface used for soft handover between RNCs?
- Iub
- Uu
* Iur
- Iu
> r between two RNCs.
Q: The inner loop power control runs at...
- 100 Hz
* 1500 Hz
- 15 Hz
- 3.84 MHz
> Once in each slot: 15 slots per 10 ms.
Q: Which HSDPA scheduler is the fairest in time but ignores the channel?
* Round Robin
- Max SIR
- Proportional Fair
- H-ARQ
> Each in turn.
Q: Code (1,1,−1,−1) and which code are orthogonal?
- (1,1,−1,−1)
- (−1,−1,1,1)
* (1,−1,1,−1)
- (1,1,−1,1)
> $1-1-1+1=0$.
:::

=== lec5 | lectures | Chapter 5 | LTE (4G) and LTE-Advanced | Chapter 5, 61 slides, and the older version of 67 slides
## The road to 4G
| | GSM | GPRS | EDGE | UMTS | HSDPA | HSPA+ | LTE | LTE-A |
|---|---|---|---|---|---|---|---|---|
| G | 2 | 2.5 | 2.75 | 3 | 3.5 | 3.9 | 4 | 4 |
| Peak | 9.6 k | 171.2 k | 384 k | 2 M | 14.4 M | 42 to 84 M | **300 M** | **1 G** |

LTE = **3GPP Release 8**, LTE-A = **Release 10**.
::: rule LTE targets
All-IP, packet only · 300 Mb/s down, 75 up (one slide says 150) in 20 MHz · latency below 5 ms (below 10 in another table) · bandwidth **1.4, 3, 5, 10, 15, 20 MHz** · MIMO 4×4 · best at 0 to 15 km/h, works to 350 or 500 km/h · FDD (25 bands) and TDD (11 bands, numbers 33 to 43)
Downlink **OFDMA**, uplink **SC-FDMA**. Security: EPS-AKA, AES and SNOW 3G, GUTI hides the IMSI, IPsec.
:::
**LTE-Advanced adds**: carrier aggregation (5 carriers = **100 MHz**), MIMO 8×8 down and 4×4 up, relay nodes, **CoMP** (several base stations work together), small cells (HetNet), ICIC and eICIC. 1 Gb/s down, 500 Mb/s up.

## Architecture (learn this drawing)
!fig lte | Two parts only: E-UTRAN (just eNBs) and the EPC. There is no RNC: its work moved to the eNB.
| Block | Job |
|---|---|
| **eNB** | all radio work: admission, resources, handover, ciphering |
| **MME** | control plane: authentication, bearers, tracking the idle UE |
| **HSS** | the subscriber database (the old HLR) |
| **S-GW** | user data: routing, anchor for handover between eNBs and to 2G, 3G |
| **P-GW** | door to the Internet: gives the **IP address**, QoS, anchor for WiFi |

Interfaces: **X2** eNB to eNB · **S1** eNB to EPC (S1-MME control, S1-U user) · LTE-Uu radio · S6a MME to HSS · S11 MME to S-GW · S5 S-GW to P-GW · SGi to the Internet.
| UE state | IP address | Position known to |
|---|---|---|
| Detached | no | nobody |
| Idle | yes | a **tracking area** |
| Active (connected) | yes | the **eNB** |

## Why OFDM
**One wide carrier**: short symbols, so delayed copies disturb the next symbol (**ISI**), and the channel is frequency selective: a heavy equaliser is needed.
**Many narrow carriers**: each one is slow, long symbols, flat channel, simple receiver.
::: rule Orthogonality
$$\Delta f=\frac1{T_b}\qquad\Delta f=15\text{ kHz}\ \Rightarrow\ T_b=66.7\ \mu s\gg\text{delay spread (2 to 3 µs)}$$
The spectra **overlap** but do not disturb each other: at the peak of one, all others are zero. So OFDM saves bandwidth against FDM.
:::
!fig ofdm | IFFT in the transmitter, FFT in the receiver. Learn the order.
**Guard time** stops ISI. **Cyclic prefix** = a copy of the end of the symbol put in the guard time: it **keeps orthogonality** in multipath. Normal **4.68 µs** (5.2 for the first symbol), extended **16.67 µs**.
**OFDM** gives users different **times** only. **OFDMA** gives them different times **and frequencies**.

::: ex BPSK on 4 subcarriers {Chapter 5, example 5.1}
Bits 1100 1110 1000. Find the time samples of each symbol.
---
1. 1 → +1, 0 → −1. Symbols: $(1,1,-1,-1)$, $(1,1,1,-1)$, $(1,-1,-1,-1)$
2. 4-point IFFT: $x(n)=\dfrac14\sum X(k)\,j^{nk}$
3. $x(0)=\frac{X_0+X_1+X_2+X_3}4$, $\ x(1)=\frac{X_0+jX_1-X_2-jX_3}4$
4. $x(2)=\frac{X_0-X_1+X_2-X_3}4$, $\ x(3)=\frac{X_0-jX_1-X_2+jX_3}4$
5. Symbol 1: $\mathbf{0,\ 0.5+j0.5,\ 0,\ 0.5-j0.5}$
6. Symbol 2: $\mathbf{0.5,\ j0.5,\ 0.5,\ -j0.5}$. Symbol 3: $\mathbf{-0.5,\ 0.5,\ 0.5,\ 0.5}$
7. Receiver: S/P, FFT gives $(1,1,-1,-1)$, demodulate: **1100**
:::
::: watch Conjugate at the end
The slides make the IFFT from an FFT graph: $x^*(n)=\text{FFT}(X^*/N)$. The output is the **conjugate**, so change the sign of $j$ once more. The transmitter slide forgets it for symbol 1 (it writes $0.5-j0.5$ first), but the receiver slide has the right order.
:::
::: ex QPSK on 4 subcarriers {Chapter 5, example 5.2}
Bits 11 00 11 10, phases: 11 = π/4, 01 = 3π/4, 00 = 5π/4, 10 = 7π/4. The slide puts the **phases** into the IFFT.
---
$X=\left(\frac\pi4,\frac{5\pi}4,\frac\pi4,\frac{7\pi}4\right)$ gives $x=\left(\mathbf{\frac{7\pi}8,\ -j\frac\pi8,\ -\frac{5\pi}8,\ j\frac\pi8}\right)$. The FFT returns the phases, and the bits are 11 00 11 10.
In a real system the complex points $e^{j\theta}$ go into the IFFT, not the angles.
:::

## Resource grid and frame
!fig grid | Time to the right, frequency up. One small square is one resource element.
::: rule Count
$$\text{RB}=12\text{ subcarriers}\times0.5\text{ ms}=180\text{ kHz}\times7\text{ symbols}=84\text{ RE}\quad(72\text{ with extended CP})$$
Frame **10 ms** = 10 subframes of **1 ms** = 20 slots of **0.5 ms** = 140 symbols (normal CP). The scheduler gives **pairs** of RBs (1 ms).
RE carries 2, 4 or 6 bits (QPSK, 16-QAM, 64-QAM).
:::
| Bandwidth (MHz) | 1.4 | 3 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|---|
| Resource blocks | 6 | 15 | 25 | 50 | 75 | 100 |
| Subcarriers | 72 | 180 | 300 | 600 | 900 | 1200 |
| Occupied (MHz) | 1.08 | 2.7 | 4.5 | 9 | 13.5 | 18 |
| FFT size | 128 | 256 | 512 | 1024 | 1024 | 2048 |

(Real LTE uses FFT 1536 for 15 MHz. The slide table says 1024.)
::: rule Resource block calculation (all except 1.4 MHz)
$$RB=\frac{BW}{200\text{ kHz}}\qquad\text{subcarriers}=12RB\qquad BW_{occ}=\text{subcarriers}\times15\text{ kHz}\qquad\text{guard (each side)}=\frac{BW-BW_{occ}}2$$
**1.4 MHz**: $N_{ref}=\lfloor1400/180\rfloor=7$, guard $=\dfrac{1400-(7-1)180}2=160$ kHz, occupied 1080 kHz, 6 RB, 72 subcarriers.
:::
::: ex Data rate {Older Chapter 5, last slide}
20 MHz, 16-QAM, normal CP, 25% overhead. Rate with 1, 2×2 and 4×4 antennas? And 64-QAM with 4×4?
---
1. $1200(4)=4800$ bits per symbol, 14 symbols per ms = 14000 per second
2. Raw $=\mathbf{67.2}$ Mb/s, real $=67.2(0.75)=\mathbf{50.4}$ Mb/s
3. 2×2: **100.8**, 4×4: **201.6** Mb/s
4. 64-QAM, 4×4: $1200(6)(14000)(0.75)(4)=\mathbf{302.4}\approx300$ Mb/s
:::
::: mcq
Q: LTE uplink uses...
- OFDMA
* SC-FDMA
- WCDMA
- TDMA
> A single carrier keeps the peak power low for the phone.
Q: Which block gives the UE its IP address?
- MME
- S-GW
* P-GW
- HSS
> P for the packet data network.
Q: How many resource blocks in 10 MHz?
* 50
- 100
- 25
- 600
> $10000/200$.
Q: The cyclic prefix is...
- zeros after the symbol
* a copy of the end of the symbol placed before it
- the training sequence
- the DC subcarrier
> It keeps the carriers orthogonal.
Q: eNBs talk to each other through...
- S1
* X2
- Iur
- S6a
> S1 goes to the core.
Q: One resource element with 64-QAM carries...
- 2 bits
- 4 bits
* 6 bits
- 64 bits
> $\log_264$.
:::

=== sheet1 | sheets | Sheet 1 | Cells, capacity, interference | Problem set 1 solution, recalculated, homework included
::: q 1.1 and 1.2. Capacity from the band
(1.1) 880 to 915 and 925 to 960 MHz, 200 kHz, 8 slots, N = 4, 3000 clusters. (1.2, homework) 1850 to 1910 and 1930 to 1990 MHz, N = 7, 2700 clusters.
---
(1.1) $35/0.2=\mathbf{175}$ channels · $175/4=43.75$, **43** per cell · $43(8)=\mathbf{344}$ users · cluster **1376** · network **4.128 million**
(1.2) **300** channels · **42** per cell · **336** users · cluster **2352** · network **6.35 million**
:::
::: q 1.3. 50 × 30 km, N = 12, R = 5 km, 60 MHz, 200 kHz, 8 slots
---
$A_{cell}=65$, cluster 780 km², $1500/780\approx\mathbf2$ clusters · 300 channels, 25 per cell, **200** users per cell, 2400 per cluster · **4800** users
:::
::: q 1.4 (homework). 25 × 15 km, N = 7, R = 2 km, 1000 channels
---
$A_{cell}=2.5981(4)=10.39$, cluster 72.75 km², $375/72.75=5.15$ clusters · 5 clusters × 1000 = **5000** users (one user per channel), or 5.15 → 6 clusters, 6000, if the whole area must be covered. With 8 time slots multiply by 8.
:::
::: q 1.5 and 1.6. Received power, $P_r(0.5\text{ km})=1$ µW, $d$ = 1, 2.5, 5, 10 km
(1.5) $n=3$. (1.6, homework) $n=4$.
---
Ratios $d/d_0$: 2, 5, 10, 20
(1.5) **−69.03, −80.97, −90, −99.03** dBW
(1.6) **−72.04, −87.96, −100, −112.04** dBW
:::
::: q 1.7. A and B are co-channel, $i=1,j=2$, 15 dB needed, $n=2.5$
(a) N (b) S/I (c) is it enough? (d) 20 MHz, 25 kHz simplex: channels.
---
1. (a) $N=1+4+2=\mathbf7$
2. (b) $\dfrac{(\sqrt{21})^{2.5}}6=7.49=\mathbf{8.75}$ dB
3. (c) No. $31.62=\dfrac{(\sqrt{3N})^{2.5}}6$ gives $N\ge22.15$. The sheet picks **27** ($i=j=3$)
4. (d) $\dfrac{20\text{ MHz}}{50\text{ kHz}}=\mathbf{400}$ duplex, $400/27=\mathbf{14}$ per cell, cluster capacity **400**

A smaller valid size exists: **25** ($i=5,j=0$) gives 15.66 dB, which is enough, with 16 channels per cell. Mention it if the question says "minimum".
:::
::: q 1.8 (homework). The same drawing, 18 dB, $n=3$, 25 MHz, 200 kHz simplex
---
(a) **N = 7** · (b) $16.04=\mathbf{12.05}$ dB · (c) Not enough: $N\ge17.44$, take **19** (18.56 dB) · (d) $\dfrac{25}{0.4}=\mathbf{62}$ duplex channels, **3** per cell, cluster **62**
:::
::: q 1.9. Minimum radius for 30 dB
N = 12, 900 MHz, 20 W, 10 and 3 dBi, $n_1=2$, $n_2=3.5$.
---
1. $D=6R$, interferer at $5R$
2. $S/I=35\log(5R)-20\log R=24.46+15\log R=30$
3. $R=10^{5.54/15}=\mathbf{2.34}$ km (the sheet writes 2.31)

The sheet's −65.6 "dBm" is really dBW (−35.5 dBm). It cancels, so the answer is not affected.
:::
::: q 1.10 (homework). 20 dB, 30 and 10 dBi, 50 W, $n_1=2$, $n_2=2.5$, the same $i=j=2$ drawing
---
$N=12$, interferer at $5R$: $S/I=25\log5+5\log R=17.47+5\log R=20$, $R=10^{2.53/5}=\mathbf{3.2}$ km. Power, gains and frequency cancel.
:::

=== sheet2 | sheets | Sheet 2 | Handoff and trunking | Problem set 2 solution, recalculated, homework included
::: q 2.1. Handoff between two base stations
$P_0=0$ dBm at 1 m, $n=2$, $P_{min}=-74$, $P_{HO}=-73$ dBm. Margin, distances, time at 100 and 120 km/h.
---
$\Delta P=\mathbf1$ dB · $d_{HO}=10^{73/20}=\mathbf{4.467}$ km · $d_{max}=10^{74/20}=\mathbf{5.012}$ km · $\Delta d=545$ m · 100 km/h: $\mathbf{19.6}$ s · 120 km/h: $\mathbf{16.4}$ s. Faster user, less time, so increase ΔP.
:::
::: q 2.2 (homework). $P_0=5$ dBm at 10 m, $n=2.5$, $P_{min}=-90$, handoff needs 4 s
---
1. $d_{max}=10\cdot10^{95/25}=\mathbf{63.1}$ km
2. $d_{HO}=d_{max}-4v$, $\Delta P=25\log\dfrac{d_{max}}{d_{max}-4v}$. The sheet gives no speed. For 60 km/h: $4v=66.7$ m, $\Delta P=\mathbf{0.011}$ dB
3. The limit is much farther than BS2 (2.5 km), so the call is never lost because of a weak signal here.
4. Large margin: useless handoffs. Small margin: dropped calls.
:::
::: q 2.3 and 2.4. Users for a given GoS
(2.3) $A_u=0.2$, GoS 0.2%. (2.4, homework) $A_u=0.5$, GoS 1%. Channels 5, 10, 20, 100.
---
| Channels | 5 | 10 | 20 | 100 |
|---|---|---|---|---|
| 2.3 A | 0.9 | 3.43 | 10.1 | 77.4 |
| **2.3 users** | **4** | **17** (sheet 16) | **50** | **387** |
| 2.4 A | 1.36 | 4.46 | 12.0 | 84.1 |
| **2.4 users** | **2** | **8** | **24** | **168** |
:::
::: q 2.5. Three operators, 1 million people, GoS 0.5%, $A_u=0.1$
A: 350 cells, 24 channels. B: 90, 40. C: 35, 70.
---
| | A per cell | users per cell | total | share |
|---|---|---|---|---|
| A | 14.2 | 142 | **49 700** | 4.97% |
| B | 27.3 | 273 | **24 570** | 2.46% |
| C | 53.7 | 537 | **18 795** | 1.88% |
| all | | | **93 065** | **9.31%** |

The sheet writes 39 700 for A. $142\times350=49\,700$, so its total 83 065 and 8.3% are wrong too.
:::
::: q 2.6 (homework). A: 300 cells, 40 channels. B: 80, 70. C: 40, 100. GoS 0.2%
---
A: $257(300)=\mathbf{77100}$ (7.71%) · B: $510(80)=\mathbf{40800}$ (4.08%) · C: $774(40)=\mathbf{30960}$ (3.1%) · total **148 860**, **14.9%**
:::
::: q 2.7. City of 1500 km², N = 12, R = 5 km, 25 MHz, 200 kHz, GoS 0.2%, $A_u=0.5$
---
1. $A_{cell}=64.95$, cluster 779.4 km², 1.92 → **2** clusters
2. $25/0.2=125$ channels, $125/12=\mathbf{10}$ per cell
3. 10 channels at 0.2%: $A=\mathbf{3.43}$ Erlang per cell
4. Total $3.43(12)(2)=\mathbf{82.3}$ Erlang
5. Users $=82.3/0.5=\mathbf{164}$
6. Per channel: $164/125=\mathbf{1.3}$
:::
::: watch The sheet solves 2.7 with 7 cells
The question says 12-cell reuse, but the sheet divides by **7**: 17 channels, then reads the 20-channel row (10.1 Erlang), 141 Erlang and 282 users. It also divides by the 17 channels of one cell for the last part. The method is right, the numbers are not.
:::
::: q 2.8 (homework). The same city, 75 MHz, GoS 0.5%, $A_u=0.4$
---
$1500/64.95=23.1$, about **24** cells (2 clusters) · $375/12=\mathbf{31}$ channels per cell · table for 31: $A=\mathbf{19.85}$ Erlang · total $19.85(24)=\mathbf{476.4}$ Erlang · users $\mathbf{1191}$ · per channel $1191/375=\mathbf{3.2}$
:::

=== sheet3 | sheets | Sheet 3 | Path loss models | Problem set 3 solution, recalculated, homework included
::: q 3.1 and 3.2. Horn antennas in free space
(3.1) 1 W, 60 GHz, 4.6 × 3.5 cm, $d$ = 1, 100, 1000 m. (3.2, homework) 2 W, 10 GHz, 6 × 5 cm, $d$ = 10, 100, 1000 m. Aperture efficiency 1.
---
(3.1) $\lambda=5$ mm, $A_e=16.1$ cm², $G=\dfrac{4\pi A_e}{\lambda^2}=809=\mathbf{29.08}$ dBi · FSPL **67.96, 107.96, 127.96** dB · $P_r=0+58.16-FSPL=\mathbf{-9.8,\ -49.8,\ -69.8}$ dBW
(3.2) $\lambda=3$ cm, $A_e=30$ cm², $G=41.9=\mathbf{16.22}$ dBi · FSPL **72.4, 92.4, 112.4** dB · $P_r=3+32.44-FSPL=\mathbf{-36.95,\ -56.95,\ -76.95}$ dBW
:::
::: q 3.3. From GSM (940 MHz, 2 km) to UMTS (2100 MHz, 4 km), downtown, $h_b=35$, $h_m=1$ m
Extra transmit power (a) free space (b) Hata models?
---
1. (a) $20\log\dfrac{2100}{940}+20\log2=6.98+6.02=\mathbf{13}$ dB
2. (b) GSM, Okumura-Hata: $a=-1.24$, $L=\mathbf{137.7}$ dB (sheet 137.15)
3. UMTS, COST with $C_M=3$: $a=-1.39$, $L=\mathbf{162.9}$ dB (sheet 162.15)
4. Difference **25.2** dB (sheet 25)

The real models need 12 dB more than free space, because they include buildings and antenna heights.
:::
::: q 3.4 (homework). DCS 1800, 2.5 km, to 2100 MHz with the same power, $h_b=40$, $h_m=1.5$. New radius?
---
(a) Free space: $R=2.5\cdot\dfrac{1800}{2100}=\mathbf{2.14}$ km
(b) COST: $L_{1800}(2.5)=151.1$ dB. The same loss at 2100 gives $R=\mathbf{2.15}$ km
:::
::: q 3.5 and 3.6. Path loss exponent from measurements, $d_0=100$ m
(3.5) 100, 200, 1000, 4000 m: 0, −24, −30, −59 dBm. Power at 3.5 km. (3.6, homework) 100, 500, 1000, 2000 m: 0, −25, −30, −36 dBm. Power at 5 km.
---
(3.5) $\log$ ratios 0, 0.301, 1, 1.602: $n=\dfrac{24(0.301)+30+59(1.602)}{10(0.0906+1+2.567)}=\mathbf{3.6}$ · $P=-36\log35=\mathbf{-55.6}$ dBm $=\mathbf{2.74}$ nW
(3.6) $n=\mathbf{2.96}$ · $P=-29.6\log50=\mathbf{-50.4}$ dBm $=9.2$ nW
:::

=== sheet4 | sheets | Sheet 4 | GSM | Sheet 4 solution
::: q 1. Bit rate and frame
148 bits in 546 µs, the slot is 577 µs with 8.25 guard bits. Speed, bits and duration of a frame?
---
$R=\dfrac{156.25}{0.5769\text{ ms}}=\mathbf{270.83}$ kb/s · $156.25(8)=\mathbf{1250}$ bits · $0.5769(8)=\mathbf{4.615}$ ms
:::
::: q 2. Codes of two operators
Germany: MCC 262, CC 49. D1: MNC 01, NDC 171, LAC 10. D2: MNC 02, NDC 172, LAC 11. Do they overlap? IMSI, MSISDN, LAI?
---
They **overlap** in the same country.
| | D1 | D2 |
|---|---|---|
| IMSI | 262 01 xxxxxxxxxx | 262 02 xxxxxxxxxx |
| MSISDN | 49 171 xxxxxxx | 49 172 xxxxxxx |
| LAI | 262 01 10 | 262 02 11 |
:::
::: q 3. How many sites for Egypt?
65 million customers, one operator, 25 MHz, 200 kHz, 17 dB, $n=3.5$, 3 sectors per site, 7 slots per carrier.
---
1. $10^{1.7}=50=\dfrac{(\sqrt{3N})^{3.5}}6$ gives $N=8.7$. The sheet picks **12** (9 is also valid and smaller)
2. $125/12=\mathbf{10}$ carriers per cell, $10(7)=\mathbf{70}$ users
3. $\dfrac{65\times10^6}{70}=\mathbf{928572}$ cells, $\div3=\mathbf{309524}$ sites
:::

=== sheet5 | sheets | Sheet 5 | UMTS: codes, capacity, HSDPA | Problem set 5 solution, recalculated, homework included
::: q 4.1. Four users, build the signal
$C_1=(1,1,1,1),\ C_2=(1,-1,1,-1),\ C_3=(1,1,-1,-1),\ C_4=(1,-1,-1,1)$. Bits: 1, −1, 1, 1.
---
| User | bit × code |
|---|---|
| 1 | 1, 1, 1, 1 |
| 2 | −1, 1, −1, 1 |
| 3 | 1, 1, −1, −1 |
| 4 | 1, −1, −1, 1 |
| **Sum** | **2, 2, −2, 2** |

Check user 2: $(2-2-2-2)/4=-1$ ✓. You can try other bits in the [lab](#lab).
:::
::: q 4.2 (homework). The same with other codes
$C_1=(-1,1,-1,-1),\ C_2=(-1,-1,-1,1),\ C_3=(-1,-1,-1,-1),\ C_4=(-1,-1,1,1)$. Bits: 1, −1, 1, 1.
---
$(-1,1,-1,-1)+(1,1,1,-1)+(-1,-1,-1,-1)+(-1,-1,1,1)=\mathbf{(-2,\ 0,\ 0,\ -2)}$
:::
::: watch The codes of 4.2 are not orthogonal
$C_1\cdot C_3=2$, not 0. So a receiver cannot recover the bits: user 2 gets 0. The sheet has probably a typing mistake. The sum above is still what the question asks for.
:::
::: q 4.3. Two mobiles with different spreading factors
MS1 sends 1, 1, −1, −1 with $C_{8,7}$. MS2 sends 1, −1, 1, −1 with $C_{4,2}$. (a) SF? (b) First eight chips. (c) MS2 recovers its data.
---
1. (a) The first number is the SF: **8** and **4**
2. (b) From the code tree: $C_{8,7}=(1,-1,-1,1,-1,1,1,-1)$, $C_{4,2}=(1,-1,1,-1)$
3. MS1, one bit: $1,-1,-1,1,-1,1,1,-1$
4. MS2, two bits: $1,-1,1,-1,\ -1,1,-1,1$
5. Sum: $\mathbf{2,-2,0,0,-2,2,0,0}$
6. (c) × $C_{4,2}$, first four: $2+2+0+0=4$, $/4=\mathbf{+1}$. Next four: $-2-2+0+0=-4$, $/4=\mathbf{-1}$ ✓
:::
::: q 4.4 (homework). MS1: −1, 1, −1, 1 with $C_{8,3}$. MS2: 1, 1, −1, −1 with $C_{16,10}$
---
1. SF **8** and **16**. $C_{8,3}=(1,1,-1,-1,-1,-1,1,1)$, first half of $C_{16,10}=(1,-1,1,-1,-1,1,-1,1)$ and the second half is the same
2. First eight chips: $-C_{8,3}+C_{16,10}=\mathbf{0,-2,2,0,0,2,-2,0}$
3. Next eight: $2,0,0,-2,-2,0,0,2$
4. MS2 multiplies 16 chips by its code: $8+8=16$, $/16=\mathbf{+1}$ ✓
:::
::: rule Rate, spreading factor and codes left
$SF=\dfrac{3840}{R\text{ (kb/s)}}$: 960 → 4, 480 → 8, 240 → 16, 120 → 32, 30 → 128.
A user with spreading factor SF takes the share $\dfrac1{SF}$ of the tree. Codes left at level $L$: $\left(1-\sum\dfrac1{SF}\right)L$
:::
::: q 4.5. Codes left for voice (30 kb/s)
Six data users: 240, 240, 240, 480, 480, 480 kb/s.
---
1. SF 16 three times, SF 8 three times. Voice: SF 128
2. Sheet method: $((2^3-3)\cdot2-3)\cdot2^{7-4}=7\cdot8=\mathbf{56}$
3. Share method: $\left(1-\frac38-\frac3{16}\right)128=\frac7{16}(128)=\mathbf{56}$ ✓
:::
::: q 4.6 (homework). Voice code rate 50 kb/s
Data users: 120, 120, 240, 240, 480, 480 kb/s.
---
1. SF 32, 32, 16, 16, 8, 8. Used: $\frac2{32}+\frac2{16}+\frac28=\frac7{16}$
2. $3840/50=76.8$ is not a power of 2, so take the lower one, **SF 64** (60 kb/s, enough for 50)
3. $\frac9{16}(64)=\mathbf{36}$ codes
:::
::: q 4.7 and 4.8. Processing gain and SNR
(4.7) 9.6 kb/s, 45 mW, noise 3 W. (4.8, homework) 14.4 kb/s, 50 mW, 5 W.
---
(4.7) $G_p=\mathbf{400}=26.02$ dB · in $0.015=\mathbf{-18.24}$ dB · out $6=\mathbf{7.78}$ dB
(4.8) $G_p=\mathbf{266.7}=24.26$ dB · in $0.01=\mathbf{-20}$ dB · out $2.67=\mathbf{4.26}$ dB
:::
::: q 4.9. Users, 4.8 kb/s, Walsh 30 kb/s
(a) 7 dB, no other cells (b) 8 dB, rif 0.5 (c) 5 dB, rif 0.2.
---
$G_p=800$, $N_{Walsh}=128$
(a) $\dfrac{800}{5.01}+1=160.6$, more than the codes: **128** · (b) $\dfrac{800}{6.31(1.5)}+1=85.5$: **85** · (c) $\dfrac{800}{3.16(1.2)}+1=211.8$: **128**
:::
::: q 4.10 (homework). 28.8 kb/s, Walsh 50 kb/s
(a) 9 dB (b) 10 dB, rif 0.4 (c) 5 dB, rif 0.3.
---
$G_p=133.3$, $N_{Walsh}=3840/50=76$: never the limit. (a) 17.8: **17** · (b) 10.5: **10** · (c) 33.4: **33**
:::
::: q 4.11. Which codes does MS2 use before and after handoff?
Downlink to MS2: data 960, video 480, control 240 kb/s. Uplink: 960, 960, 240. In NB1 (scrambling code SC1), MS1 already uses $C_{8,0},C_{8,2},C_{8,6}$. In NB2 (SC3), MS3 uses $C_{8,1},C_{8,3},C_{8,7}$. SC2, SC4 are taken by MS1 and MS3 in the uplink.
---
1. SF: 960 → **4**, 480 → **8**, 240 → **16**
2. Downlink: the scrambling code belongs to the **cell**, and no code may be above or below a used one
3. Uplink: the scrambling code belongs to the **phone** (a new one, SC5), so its whole tree is free

| Case | Direction | Scrambling | Channelization (one good choice) |
|---|---|---|---|
| Before, NB1 | down | SC1 | $C_{4,2}+C_{8,1}+C_{16,6}$ |
| | up | SC5 | $C_{4,0}+C_{4,1}+C_{16,8}$ |
| After, NB2 | down | **SC3** | $C_{4,2}+C_{8,0}+C_{16,4}$ |
| | up | SC5 | the same as before |

4. Voice codes left in case 1: $\left(1-\frac38-\frac14-\frac18-\frac1{16}\right)128=\mathbf{24}$
5. Voice activity: a silent user makes no interference, so it **increases** the capacity
:::
::: tip How to see if two codes clash
$C_{SF,k}$ has children $C_{2SF,2k}$ and $C_{2SF,2k+1}$. To find the parent, halve $k$ and drop the remainder. $C_{16,6}\to C_{8,3}\to C_{4,1}$.
:::
::: q 4.12 (homework). One cell, MS2 with 960, 240 and 30 kb/s down, 960, 480 and 30 up
MS1 uses $C_{8,0},C_{8,2},C_{8,6}$ in the downlink.
---
1. Down, SC1: $C_{4,2}+C_{16,2}+C_{128,24}$
2. Up, SC3: $C_{4,0}+C_{8,3}+C_{128,64}$
3. Voice codes left: $\left(1-\frac38-\frac14-\frac1{16}\right)128-1=40-1=\mathbf{39}$
:::
::: watch Slip in the answer of 4.12
The sheet gives $C_{128,15}$ for the uplink, but it is a child of $C_{4,0}$, which carries the data (all of $C_{128,0}$ to $C_{128,31}$ are). Use one from $C_{128,32}$ to $C_{128,47}$ or from 64 up.
:::
::: q 4.13. HSDPA, 15 codes shared by three users
16-QAM, rate ¾. Codes in the 8 intervals of 2 ms: UE1: 11, 8, 5, 10, 11, 2, 0, 0. UE2: 4, 7, 7, 0, 0, 13, 15, 9. UE3: 0, 0, 3, 5, 4, 0, 0, 6. Average rate of each?
---
1. One code: $\dfrac{3.84(4)(0.75)}{16}=0.72$ Mb/s
2. Averages: $\frac{47}8=5.875$, $\frac{55}8=6.875$, $\frac{18}8=2.25$ codes
3. UE1 **4.23**, UE2 **4.95**, UE3 **1.62** Mb/s. Together 10.8, the rate of 15 codes ✓

| Mb/s | 5 codes | 10 | 15 |
|---|---|---|---|
| QPSK ¼, ½, ¾ | 0.6, 1.2, 1.8 | 1.2, 2.4, 3.6 | 1.8, 3.6, 5.4 |
| 16-QAM ½, ¾, 1 | 2.4, 3.6, 4.8 | 4.8, 7.2, 9.6 | 7.2, 10.8, 14.4 |

(The sheet rounds 10.8 down to 10.7.)
:::
::: q 4.14. HSUPA channel rates
---
| Codes | Rate |
|---|---|
| 1, SF 256 to SF 4 | 15 to 960 kb/s |
| 2 × SF 4 | $2(0.96)=\mathbf{1.92}$ Mb/s |
| 2 × SF 2 | $2(1.92)=\mathbf{3.84}$ Mb/s |
| 2 × SF 4 + 2 × SF 2 | $\mathbf{5.76}$ Mb/s |

So the true peak of HSUPA is **5.76 Mb/s**.
:::

=== midterm | exam | Midterm Spring 2026, solved | 20 marks, 5 questions of 4 | Midterm model answer, recalculated
::: q 1. System capacity (4)
960 channels, cell 6 km², area 2000 km². (a) N = 4 (b) N = 7 (c) compare.
---
(a) Cluster 24 km², $2000/24=83.3\to84$, $C=84(960)=\mathbf{80640}$ (240 per cell)
(b) Cluster 42 km², $47.6\to48$, $C=48(960)=\mathbf{46080}$ (137 per cell)
(c) Small N: more clusters, more capacity, **more** co-channel interference. Large N: less capacity, **less** interference.
Round the clusters **up**: the whole area must be covered.
:::
::: q 2. Free space (4)
900 MHz, gains 1, $P_r(500\text{ m})=10$ µW. $P_r$ at 1, 5, 30 km?
---
$FSPL(0.5)=32.4+59.08-6.02=85.46$ dB · $P_r=-50$ dBW, $P_t=\mathbf{35.46}$ dBW · **−56.02**, **−70**, **−85.56** dBW
Shortcut: $-50-20\log(d/0.5)$
:::
::: q 3. Cluster size (4)
18 dB, $n=3.5$, six interferers, N from 3, 4, 7, 12.
---
$63.1=\dfrac{(3N)^{1.75}}6$, $(3N)^{1.75}=378.6$, $N\ge9.9$, so **N = 12** (19.45 dB)
:::
::: q 4. Users with Erlang B (4)
800 000 people. X: 200 cells, 24 channels. Y: 120 cells, 40. 3 calls per hour, 2 minutes, GoS 1%.
---
$A_u=3(2/60)=0.1$ · X: $15.3/0.1=\mathbf{153}$ per cell · Y: $29/0.1=\mathbf{290}$ per cell
The question asks for each **system**: X $=153(200)=\mathbf{30600}$, Y $=290(120)=\mathbf{34800}$. The model answer stops at users per cell.
:::
::: q 5. Handoff (4)
$P_0=5$ dBm at 1 m, $n=3$, $P_{min}=-90$, $P_{HO}=-85$ dBm, 60 km/h. (a) limit distance (b) time (c) at 100 km/h, what happens to ΔP?
---
(a) $30\log d=95$, $d=\mathbf{1.468}$ km · (b) $30\log d=90$, $d_{HO}=\mathbf{1}$ km, $\Delta t=\dfrac{468}{16.67}=\mathbf{28.1}$ s · (c) The time needed by the network is fixed, so Δd is larger and **ΔP must increase**.
:::

=== quiz1 | exam | Quiz 1, solved | 10 marks | Quiz 1 model answer, checked
::: q 1. Channel impairments (3)
Discuss free space loss, large-scale and small-scale fading.
---
**Free space loss**: the wave spreads over a larger area, inverse square law. **Large-scale fading (shadowing)**: large obstacles such as buildings and hills block the path. **Small-scale fading (multipath, Doppler)**: copies bounce from objects, arrive at different times and add or cancel, within half a wavelength.
:::
::: q 2. AMPS 18 dB and GSM 12 dB, $n=4$ (3)
---
$N=\sqrt{\dfrac{63.1(6)}9}=6.49\to\mathbf7$ · $N=\sqrt{\dfrac{15.85(6)}9}=3.25\to\mathbf4$
:::
::: q 3. Cluster size for $n=4$ and $n=3$ from 3, 7, 12 (4)
---
The model answer: $n=4$: **N = 7** (18.66 dB). $n=3$: N = 7 gives 12.05 dB, so it takes **N = 12** (15.56 dB).
:::
::: watch 12 dB or 15 dB?
The printed question says **12 dB**, but the model answer uses the 15 dB of the lecture example. With 12 dB, N = 7 is already enough for $n=3$ (12.05 dB). Read the number in your paper, not the one you remember.
:::

=== quiz2 | exam | Quiz 2, solved | 10 marks, four questions | Quiz 2 model answer, recalculated
::: q 1. The whole city (4)
1300 km², N = 7, R = 2 km, 40 MHz, duplex 60 kHz, GoS 1%, $A_u=0.03$.
---
It is example 13 of [Chapter 1](#lec1b), word for word: **18** clusters · **95** channels per cell · **84.1** Erlang per cell · **10596.6** Erlang · **353 220** users · **530** per channel · **95 760** at one time.
:::
::: q 2. Describe the GSM logical channel types (2)
---
!fig gsmch | Draw the tree and write one line for each group.
**TCH** carries speech and data. **BCH** (FCCH, SCH, BCCH) broadcasts to every phone in the cell. **CCCH** (PCH, RACH, AGCH) sets up access. **DCCH** (SDCCH, SACCH, FACCH) is for one phone only.
:::
::: q 3. Draw the GSM architecture (1)
---
!fig gsm | RSS, NSS and OSS, with the interfaces.
:::
::: q 4. WCDMA users (3)
7.5 kb/s, Walsh rate 30 kb/s. (a) 10 dB, rif 0.6 (b) 5 dB, rif 0.2.
---
$G_p=512$, $N_{Walsh}=128$. (a) $\dfrac{512}{10(1.6)}+1=\mathbf{33}$ (the lecture writes 32) · (b) 135.9, more than 128 codes: $\mathbf{128}$
:::
::: tip What the two quizzes and the midterm say
Quiz 1 and Quiz 2 used **lecture examples with the same numbers**. So before the final, solve every example of Chapters 3, 4 and 5 again without looking.
:::

=== ideas | exam | Question ideas: keywords and steps | See the word, know the method | All chapters, sheets and exams
| The question says | It is | Go to |
|---|---|---|
| cluster size, reuse distance | $N=i^2+ij+j^2$, $D=\sqrt{3N}R$ | [Chapter 1a](#lec1) |
| service area, radius, capacity | cell area → cluster → M → C | [Midterm 1](#midterm) |
| simplex, duplex, control channels | channels per cell | [Chapter 1a](#lec1) |
| S/I in dB, first tier | ratio → N → next valid | [Chapter 1b](#lec1b) |
| minimum radius, two exponents | $10n_2\log\frac{D-R}R$ and R | [Sheet 1.9](#sheet1) |
| threshold, speed, time for the MSC | two distances | [Chapter 1b](#lec1b) |
| calls per hour, GoS, residents | Erlang B | [Sheet 2](#sheet2) |
| isotropic, free space | FSPL | [Chapter 2](#lec2) |
| path loss exponent, reference distance | log-distance | [Chapter 2](#lec2) |
| measurements at four distances | least squares n | [Sheet 3.5](#sheet3) |
| urban, antenna heights | Hata | [Sheet 3.3](#sheet3) |
| time slot, guard bits, frame | 270.833 kb/s | [Sheet 4](#sheet4) |
| MCC, MNC, NDC | IMSI, MSISDN, LAI | [Sheet 4](#sheet4) |
| draw the architecture | GSM, UMTS or LTE blocks | [3](#lec3), [4](#lec4), [5](#lec5) |
| slots, coding scheme | n × rate | [Chapter 3](#lec3) |
| orthogonal codes left for voice | share of the code tree | [Sheet 5](#sheet5) |
| scrambling and channelization codes, handoff | cell code down, phone code up | [Sheet 5](#sheet5) |
| chip rate, processing gain | $SF=R_c/R_b$ | [Chapter 4](#lec4) |
| $E_b/I_0$, rif, Walsh | users, then min | [Chapter 4](#lec4) |
| codes sequence, transmitted signal | spread, add, despread | [Chapter 4](#lec4) |
| 16-QAM, code rate, codes | HSDPA throughput | [Chapter 4](#lec4) |
| guard band, resource blocks | BW ÷ 200 kHz | [Chapter 5](#lec5) |
| bits, 4 subcarriers | IFFT | [Chapter 5](#lec5) |
| compare, discuss | make a small **table** | [Rules](#rules) |

::: rule Before you calculate
**dB or ratio? km or m? hours or minutes? one direction or two? round up or down?** Clusters and N: **up**. Channels and users: **down**.
:::

=== suggest | exam | Suggested questions for the final | Practice questions with answers | Not from the lecturer
**No past final is on Moodle for this course**, so these are practice questions I wrote. The midterm covered Chapters 1 and 2, so give extra time to **GSM, UMTS and LTE**.
::: q S1. Capacity and interference
18 MHz per direction, 200 kHz, 8 slots, 15 dB needed, $n=4$, first tier. Smallest N, users per cell, and the number of clusters for 900 km² with R = 2 km.
---
$31.62=\dfrac{9N^2}6$, $N=4.59\to\mathbf7$ · $90/7=12$ carriers, $\mathbf{96}$ users · cluster $7(10.4)=72.8$ km², $12.4\to\mathbf{13}$
:::
::: q S2. Draw the GSM architecture and explain what happens when a landline calls a mobile
---
!fig gsm | Name the blocks and the interfaces Um, Abis, A.
PSTN → GMSC → HLR (send routing information) → serving MSC → VLR → paging in the location area → RACH, AGCH, SDCCH setup → TCH → conversation → release.
:::
::: q S3. Which GSM logical channels are used, in order, when a mobile starts a call?
---
FCCH and SCH (synchronise) → BCCH (cell information) → **RACH** (request) → **AGCH** (channel given) → **SDCCH** (authentication, setup) → **TCH** with SACCH (talk) → **FACCH** if a handover is needed.
:::
::: q S4. CDMA by hand
$C_1=(1,1,1,1)$, $C_2=(1,-1,1,-1)$, $C_3=(1,-1,-1,1)$. Bits +1, −1, +1. Signal in the air? Recover user 2. What does code $(1,1,-1,-1)$ give?
---
$(1,1,1,1)+(-1,1,-1,1)+(1,-1,-1,1)=\mathbf{(1,1,-1,3)}$ · × $C_2$: $1-1-1-3=-4$, bit **−1** · × $(1,1,-1,-1)$: $1+1+1-3=\mathbf0$, nobody uses this code
:::
::: q S5. WCDMA capacity
12.2 kb/s voice, $E_b/I_0=5$ dB, rif = 0.55. Users?
---
$G_p=3840/12.2=314.75$, $5\text{ dB}=3.162$, $N=\dfrac{314.75}{3.162(1.55)}+1=65.2\to\mathbf{65}$ users
:::
::: q S6. HSDPA
QPSK, rate ½, 10 codes. Throughput? And which value of TTI and SF?
---
$\dfrac{3.84(2)(0.5)(10)}{16}=\mathbf{2.4}$ Mb/s, TTI 2 ms, SF 16
:::
::: q S7. LTE numbers
15 MHz, 64-QAM, normal CP, 2×2 MIMO, 25% overhead. RBs, subcarriers, guard band, rate?
---
$75$ RBs, $900$ subcarriers, occupied 13.5 MHz, guard $\mathbf{0.75}$ MHz each side · $900(6)(14000)=75.6$ Mb/s, × 0.75 = 56.7, × 2 = $\mathbf{113.4}$ Mb/s
:::
::: q S8. OFDM
BPSK, 4 subcarriers, bits 1010. Time samples? Check with the FFT.
---
$X=(1,-1,1,-1)$: $x(0)=0$, $x(1)=\dfrac{1-j-1+j}4=0$, $x(2)=\dfrac{1+1+1+1}4=1$, $x(3)=0$. So $\mathbf{(0,0,1,0)}$. FFT: $X(k)=(-1)^k$ ✓
:::
::: q S9. Compare 2G, 3G and 4G
Access, channel width, switching, core, base station, handover.
---
| | GSM | UMTS | LTE |
|---|---|---|---|
| Access | FDMA + TDMA | WCDMA | OFDMA / SC-FDMA |
| Channel | 200 kHz | 5 MHz | 1.4 to 20 MHz |
| Switching | circuit | circuit + packet | **packet only** (IP) |
| Base station, controller | BTS, BSC | Node B, RNC | eNB, **none** |
| Core | MSC, HLR | MSC, SGSN, GGSN | MME, S-GW, P-GW, HSS |
| Handover | hard | soft | hard, prepared over X2 |
| Peak | 9.6 kb/s | 2 Mb/s | 300 Mb/s |
:::
::: q S10. Open loop against closed loop power control
---
Open: only at the start, the UE estimates from the pilot, not exact. Closed inner: Node B, SIR, TPC, **1500 Hz**, beats fast fading. Closed outer: RNC, BLER, sets the SIR target. Reasons: near-far, capacity, battery.
:::
::: qa
Q: Why does LTE have no RNC?
A: Its work moved into the eNB. Fewer nodes mean less delay and lower cost.
Q: Why is N = 1 possible in 3G?
A: Cells are separated by scrambling codes, not by frequency.
Q: Difference between HLR and VLR?
A: HLR: one per network, permanent data. VLR: one per MSC area, temporary copy for visitors.
Q: What does the cyclic prefix do?
A: It removes ISI and keeps the subcarriers orthogonal in multipath.
Q: What is soft capacity?
A: In CDMA there is no hard limit of channels. Each new user raises the interference a little.
Q: Difference between a repeater and a relay?
A: The repeater only amplifies, noise included. The relay decodes, corrects and sends again.
Q: Why can raising the power not cure co-channel interference?
A: Every cell would raise its power, so the interference rises by the same amount.
Q: Physical and logical channel in GSM?
A: Physical: a time slot on a carrier. Logical: the type of information carried in it.
Q: Hard and soft handoff?
A: Hard: break before make (GSM). Soft: make before break (UMTS).
Q: OFDM and OFDMA?
A: OFDM shares users in time only. OFDMA shares them in time and frequency.
:::

=== rules | rules | Revision sheet | Rules, steps, drawings and traps | All chapters
## Rules
::: rule Cells
$$A=2.6R^2\quad N=i^2+ij+j^2\quad D=R\sqrt{3N}\quad K=\frac SN\quad M=\frac{A_{tot}}{NA_{cell}}\quad C=MS$$
N: 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27
:::
::: rule Interference and handoff
$$\frac SI=\frac{(\sqrt{3N})^n}6\qquad d=d_0\,10^{(P_0-P_r)/10n}\qquad\Delta t=\frac{d_{max}-d_{HO}}v\qquad\Delta P=P_{HO}-P_{min}$$
:::
::: rule Traffic
$$A_u=\lambda H\qquad\text{users per cell}=\frac{A_{table}}{A_u}\qquad\text{total}=\text{users per cell}\times\text{cells}$$
:::
::: rule Path loss
$$FSPL=32.4+20\log f_{MHz}+20\log d_{km}\quad P_r=P_t+G_t+G_r-L\quad P_r(d)=P_r(d_0)-10n\log\frac d{d_0}\quad G=\frac{4\pi A_e}{\lambda^2}$$
:::
::: rule GSM
124 carriers of 200 kHz · 8 slots · 156.25 bits in 577 µs · 270.833 kb/s · frame 4.615 ms · multiframe 26 = 120 ms · GMSK · HSCSD 115.2, GPRS 171.2, EDGE 473.6 kb/s
IMSI = MCC + MNC + MSIN · MSISDN = CC + NDC + SN · LAI = MCC + MNC + LAC · CGI = LAI + CI
:::
::: rule UMTS
$$SF=G_p=\frac{3.84\text{ M}}{R_b}\quad N=\frac{G_p}{(E_b/I_0)(1+rif)}+1\quad R_{HSDPA}=\frac{3.84\cdot b\cdot r\cdot codes}{16}$$
5 MHz · frame 10 ms · 15 slots · 1500 Hz power control · Uu, Iub, Iur, Iu
:::
::: rule LTE
$$RB=\frac{BW}{200\text{ kHz}}\quad\text{subcarriers}=12RB\quad R=\text{subcarriers}\times b\times14000\times\text{layers}$$
15 kHz · 66.7 µs · RB = 180 kHz × 0.5 ms = 84 RE · frame 10 ms, subframe 1 ms, slot 0.5 ms · CP 4.68 or 16.67 µs · X2, S1
:::

## Steps for each question
::: idea Capacity of a city
Cell area $2.6R^2$ → cluster area $N\times A_{cell}$ → clusters $M$ = city ÷ cluster area → channels: band ÷ channel width, **÷ 2 if duplex** and each way is 25 or 30 kHz → $C=MS$.
:::
::: idea Smallest N from S/I
dB to ratio $10^{dB/10}$ → $\frac{(\sqrt{3N})^n}6\ge$ ratio → solve $N$ → take the **next valid** N → check in dB.
:::
::: idea Handoff time
$d_{max}$ from $P_{min}$ → $d_{HO}$ from $P_{HO}$ → subtract → km/h ÷ 3.6 → $\Delta t=\Delta d/v$.
:::
::: idea Trunking
$A_u=\lambda H$ (both in **hours**) → channels in a cell $S/N$ → Erlangs from the table → ÷ $A_u$ → round **down** → × cells.
:::
::: idea Path loss
Free space: MHz and km in the formula → $P_r=P_t+G_t+G_r-L$ in **dBm**.
Other exponent: $P_r(d)=P_r(d_0)-10n\log\frac d{d_0}$.
:::
::: idea WCDMA users
$G_p=\frac{3.84\text M}{R_b}$ → $E_b/I_0$ from dB to ratio → $N$ → round **down** → compare with the number of codes, take the **smaller**.
:::
::: idea CDMA by hand
Bits as ±1 → multiply by each code → add chip by chip → receiver: multiply by the code, add, ÷ length → sign is the bit.
:::
::: idea LTE rate
BW ÷ 200 kHz = RB → × 12 = subcarriers → × bits (2, 4, 6) → × 14000 → × layers.
:::
## Draw from memory
!fig gsm | GSM: RSS, NSS and OSS with Um, Abis and A.
!fig umts | UMTS: Uu, Iub, Iur, Iu.
!fig lte | LTE: only eNBs and the EPC. X2 and S1.
!fig gsmch | GSM logical channels.
!fig cluster | Cluster of 7.
!fig ofdm | OFDM transmitter and receiver.
## Marks people lose
::: watch Check before you hand it in
S/I left in dB inside the formula · N that is not in the list 1, 3, 4, 7, 9, 12, 13 · calls per hour with minutes · dBm mixed with dBW (+30) · users rounded up · an architecture without the interface names · "compare" answered in lines, not in a table
:::
