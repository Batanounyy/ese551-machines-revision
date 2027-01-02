The English explanation of every Mobile lecture part, then (after %%) the details of the slides.

@@ lec1.1
Your voice cannot travel far by itself, and a microphone signal is too slow to leave an antenna well. So the phone prepares it in steps, sends a high-frequency wave, and the other side undoes every step in reverse order.

1. **Format**: the microphone (a transducer) makes an electrical signal, and it is turned into bits.
2. **Source coding** removes what is not needed. Speech becomes few bits, so it takes less bandwidth.
3. **Encryption** hides the bits from other people.
4. **Channel coding** adds extra bits with a fixed rule. If noise flips a bit, the receiver finds and corrects it.
5. **Multiplexing** puts several users or streams on one link.
6. **Modulation** writes the bits on a carrier wave by changing its amplitude, frequency or phase.
7. **Amplifier and antenna** send it.

**Why modulate at all?** An antenna must be about a quarter of a wavelength long. At 1 kHz that is 75 km. At 900 MHz it is 8 cm. Modulation also lets many users sit beside each other on different carriers.

**Bits per symbol.** One symbol is one shape of the wave. With $M$ different shapes you send $\log_2M$ bits each time: QPSK has 4 shapes and 2 bits, 16-QAM has 16 shapes and 4 bits. More bits per symbol is faster, but the shapes are closer together, so noise confuses them more easily. That is why fast modulation needs a strong signal.

**Duplex.** To talk and listen at the same time you need two channels: two frequencies (**FDD**) or two time slots that change very quickly (**TDD**).

**Why dB?** Signals change by factors of millions. The logarithm turns these into small numbers, and turns multiplication into addition. **dB** compares two powers and has no unit. **dBm** and **dBW** are real powers, compared with 1 mW and 1 W.
%%
!ar الزيادة من السلايدات: أنواع القنوات السلكية واللاسلكية، والمربعات الأساسية في الرسمة (الخضرا)، والتعريفات، ومراحل الـ transceiver: RF ثم IF ثم baseband.

**Where a signal can travel.** Wired: parallel wires, twisted pair, coaxial cable, optical fibre. Wireless: ground wave, sky wave, space wave, satellite.

| | Good | Bad |
|---|---|---|
| **Wired** | secure, fast, little interference and attenuation | no mobility, many cables, hard to find the broken one |
| **Wireless** | mobility, bring your own device, easy to change by software | easier to attack, slower through walls, more noise, interference and attenuation |

**Kinds of wireless systems:** TV and radio broadcast, cordless phone, satellite, radar, mobile, GPS, WPAN (infrared, Bluetooth), WLAN (WiFi), WWAN (WiMAX).

!fig chain | Green blocks are essential. The others are optional. The receiver has the same blocks in reverse order.

**Words that can be asked as definitions**

| Word | Meaning |
|---|---|
| information | what the user wants to send (voice, picture, data) |
| signal | the electrical form of the information |
| antenna | a metal part that radiates and receives electromagnetic waves |
| channel | the path between transmitter and receiver |
| attenuation | the loss of power, larger with distance |
| distortion | the shape changes, because the channel treats frequencies differently |
| repeater | receives, amplifies and sends on, between transmitter and receiver |
| synchronisation | transmitter and receiver work with the same timing |

**The modulation formulas**

$$\text{ASK: }s_i=\sqrt{\tfrac{2E_i}T}\cos(\omega_0t+\phi)\qquad\text{FSK: }\omega_i\text{ has }M\text{ values}\qquad\text{BPSK: }s_i=\sqrt{\tfrac{2E_b}{T_b}}\cos(\omega_0t+\pi(i-1))$$

QPSK phases in this course: **11** is $\pi/4$, **01** is $3\pi/4$, **00** is $5\pi/4$, **10** is $7\pi/4$. It sends twice the bits of BPSK in the same bandwidth, and the receiver is more complex. QAM is ASK and PSK together: 8-QAM has 2 amplitudes and 4 phases.

**Inside a transceiver.** Receiver: antenna → duplexer or switch → band-pass filter → low-noise amplifier (LNA) → mixer → IF filter → automatic gain control → demodulator and A/D → digital baseband. Transmitter: baseband → D/A → modulator → up-converter → power amplifier → band-pass filter → antenna. So there are three stages: **RF, IF, baseband**, and a frequency synthesiser feeds the mixers.

| Mode | Good | Bad |
|---|---|---|
| Half duplex (switch) | a switch loses less signal than a duplexer | the receiver hears the strong signals of others |
| Full duplex (duplexer) | both talk together, both directions are separated | needs **twice the bandwidth** |

| Power | 2.5 nW | 250 nW | 25 µW | 1 mW | 2.5 mW | 250 mW |
|---|---|---|---|---|---|---|
| dBm | −56 | −36 | −16 | 0 | +4 | +24 |

**Antenna pattern words:** main lobe, minor lobes, half-power beamwidth (where the power falls 3 dB), first-null beamwidth. EIRP is the power an isotropic antenna would need to give the same signal.

@@ lec1.2
**The problem.** The frequencies are limited. With one strong tower for a whole city, each channel can be used by one person in the city. That was the first car phone system: a few users and a long waiting list.

**The idea.** Use many weak towers. Each one covers a small area, the **cell**. Because its signal dies after a few kilometres, the same frequency can be used again in another cell further away. This is **frequency reuse**, and it is the reason mobile networks can serve millions.

**What happens when cells get smaller?**

- More cells fit in the city, so each frequency is used more often: **more capacity**.
- The mobile crosses borders more often: **more handoffs**.
- Cells with the same frequency are nearer: **more interference**.
- The tower is near, so phone and tower need **less power** and the battery lives longer.

**Why a hexagon?** Real cells have no clean shape. For planning we need a shape that fills the map without gaps or overlap. Only triangles, squares and hexagons do that. For the same radius the hexagon has the biggest area and is nearest to a circle, so we need the fewest cells. Also all six neighbours are at the same distance, $d=\sqrt3R$.

**Where is the tower?** In the centre with an antenna in all directions (**center-excited**), or on three corners with antennas that look into the cell (**edge-excited**).

**The four channels.** Every call needs voice in both directions (FVC down, RVC up). Setting up the call needs control in both directions (FCC down, RCC up). Forward always means from the tower to the phone.
%%
!ar الشكل الحقيقي للخلية اسمه **footprint** ومش سداسي. والموبايل عمره ما بيكلم موبايل على طول، لازم يعدي على الـ base station.

**The old system** had one powerful transmitter and large, heavy equipment. The number of users was limited by the band. The cell idea gives more users **without more bandwidth**.

**What a cell has:** its own antenna, its own frequencies, and a base station with a transmitter, a receiver and a control unit. Two mobiles never talk directly. Everything goes through the base station.

**CAI** (common air interface) is the standard between the base station and the mobile. It has the four channels FVC, RVC, FCC, RCC. The base stations are connected to the **MTSO**, the switching office.

| Shape | Neighbours | Problem |
|---|---|---|
| square | 4 at $d$ and 4 at $1.41d$ | not at equal distances |
| circle | equal | gaps (dead zones) or overlap |
| **hexagon** | **6 at the same $d=\sqrt3R$** | none for planning |

**Real cells are not hexagons.** The real shape is the **footprint**. It depends on the ground, the buildings and the place of the antenna.

**Area.** A hexagon is six triangles: $6\times\tfrac12R^2\sin60°=2.598R^2$.

@@ lec1.3
**The cluster.** Take all the channels the operator owns, $S$. Share them between $N$ neighbour cells so that no two of them have the same channels. These $N$ cells are one **cluster**, and together they use every channel exactly once. Then copy the cluster over the whole city.

**From this picture you get every formula:**

1. One cell gets $K=S/N$ channels.
2. One cluster covers $N\times A_{cell}$.
3. The city needs $M=A_{city}/(NA_{cell})$ clusters.
4. Each cluster uses all $S$ channels, so the city has $C=M\times S$ channels.

**Why can N be only 1, 3, 4, 7, 9, 12 ...?** Clusters must fit together without gaps. That works only when $N=i^2+ij+j^2$ with whole numbers $i$ and $j$.

**Finding a cell with the same channels.** Start in your cell. Walk $i$ cells straight, turn 60° counter-clockwise, walk $j$ cells. You are now in the nearest **co-channel cell**. There are six of them around you, all at the distance $D=\sqrt{3N}R$.

**The trade.** A small N means many clusters and high capacity, but co-channel cells are near and disturb each other. A large N means clean signals and low capacity. The engineer takes the **smallest N that is still clean enough**. The next chapter shows how to calculate "clean enough".
%%
!ar إثبات $D=\sqrt{3N}R$ من قاعدة الـ cosine بزاوية 120 درجة. و $Q$ كبيرة يعني جودة أحسن وسعة أقل.

**Where $D=\sqrt{3N}R$ comes from**

1. The co-channel cells also form a large hexagon. Its centre-to-centre distance is $D$.
2. By the cosine rule with 120°: $D^2=d^2(i^2+j^2+ij)=3R^2N$.
3. So $D=\sqrt{3N}\,R$.

**Q is the co-channel reuse ratio** (also called interference rejection ratio). Small Q: large capacity, more interference. Large Q: better quality, smaller capacity.

| $i,j$ | 1,0 | 1,1 | 2,0 | 2,1 | 3,0 | 2,2 | 3,2 |
|---|---|---|---|---|---|---|---|
| $N$ | 1 | 3 | 4 | 7 | 9 | 12 | 19 |
| $Q$ | 1.73 | 3 | 3.46 | 4.58 | 5.2 | 6 | 7.55 |

N = 1 was not possible in 2G because of the interference. 3G solves it with codes. GSM normally uses 7.

**To draw it in the exam:** draw the 7 cells of one cluster as a flower (1 in the middle, 6 around), give them letters A to G, then copy the same flower beside it without gaps. Mark two cells with the same letter and the distance $D$ between them.

@@ lec1.4
Each cell has a set of channels. The question here is who decides which call gets which channel.

**Fixed assignment.** Each cell owns its channels for ever. A new call takes a free one. If all are busy, the call is **blocked**, even when the next cell is empty. To help, a busy cell may **borrow** a channel from a neighbour. The MSC allows it only if it does not disturb other calls.

**Dynamic assignment.** No cell owns anything. For each call the cell asks the MSC, and the MSC chooses a channel. It looks at how likely blocking is, how often the channel is used nearby, and the reuse distance. So channels go where the people are (a stadium on match day). The cost: the MSC must collect occupancy, traffic and signal strength (RSSI) from all cells all the time.

**Hybrid assignment.** Most channels are fixed and the rest are shared. The fixed set is used first.

**If the exam asks to compare**, use three lines: who owns the channels, blocking probability, and load on the MSC.
%%
!ar الـ DCA محتاج يعرف 3 حاجات لحظة بلحظة: القنوات المشغولة، وتوزيع الزحمة، وقوة الإشارة RSSI.

**Flow chart of fixed assignment:** user calls → is there a free channel? **Yes:** serve the call. **No:** try to borrow from a neighbour. Not possible: the call is **blocked**.

**What DCA must know in real time:** channel occupancy, traffic distribution and the signal strength (RSSI) of all channels. So the MSC needs more storage and more calculation.

**What the algorithm looks at:** how likely is a blocked call later, and is the same frequency used inside the minimum reuse distance? A frequency is given only if it is not used in the cell or in any cell that is too near.

**Purpose of all three:** more capacity and less interference.

