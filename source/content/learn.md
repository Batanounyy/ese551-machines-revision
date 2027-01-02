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

@@ lec4.1
GSM could not give fast Internet: the channel of 200 kHz is too narrow. 3G starts again with a wide channel of **5 MHz** that all users share at the same time.

**Numbers that belong together.** Chip rate 3.84 Mcps. A frame lasts 10 ms, so it has $3.84\times10^6\times0.01=38400$ chips. It has 15 slots, so 2560 chips each. 15 slots in 10 ms are **1500 slots per second**, which is why power control works 1500 times per second.

**Why is 3.84 Mcps less than 5 MHz?** The filter needs some space at both sides so that it does not disturb the next carrier.

**Speed and movement.** 2 Mb/s if you stand still near the tower, 384 kb/s in a car. A fast user has a bad, quickly changing channel.

**Security** is better than in GSM. Not only the network checks you. Your USIM also checks the network, so a false base station is found: **mutual authentication**.
%%
!ar رقم القناة UARFCN هو 5 في التردد بالـ MHz. والصوت بـ convolutional code والبيانات بـ turbo code.

**What the standard asked for:** high capacity, better use of the spectrum, quality of service, security, packet data, real-time and multimedia, several services at once, roaming, and work together with 2G.

**3GPP** is a group of standard bodies: ARIB and TTC (Japan), ATIS (USA), CCSA (China), ETSI (Europe), TTA (Korea).

| UMTS band | MHz |
|---|---|
| FDD uplink | 1920 to 1980 |
| FDD downlink | 2110 to 2170 |
| TDD | 1900 to 1920 and 2010 to 2025 |
| satellite | 1980 to 2010 and 2170 to 2200 |

The carrier can move in steps of **200 kHz**. The channel number is $UARFCN=5f_{MHz}$: 1922.6 MHz is number 9613.

| Modulation | Bits | Used for |
|---|---|---|
| BPSK | 1 | pilot and synchronisation, very robust |
| QPSK | 2 | voice, data and control |
| 16-QAM | 4 | HSDPA, needs a good SNR |
| 64-QAM | 6 | HSPA+, very sensitive |

Error protection: convolutional code for voice, **turbo code** for data.

@@ lec4.2
**The trick.** Each bit is multiplied by a fast sequence of +1 and −1, the **code**. Each small piece is a **chip**. If one bit has 8 chips, the **spreading factor** is 8. The signal becomes 8 times faster, so 8 times wider in frequency, and 8 times lower in power density. It can even hide under the noise.

**The receiver multiplies by the same code again.** Because $(+1)(+1)=1$ and $(-1)(-1)=1$, the code disappears and the bit comes back, narrow and strong. Noise and other users do not fit the code, so they stay spread out. A narrow filter then removes most of them. This advantage is the **processing gain** $G_p=SF$.

**Why many users at once?** Their codes are **orthogonal**: multiply two different codes chip by chip and add, and you get 0. So each receiver sees only its own user.

**How to do it by hand**

1. Write bits as +1 and −1.
2. User row = bit × code.
3. Air = sum of the columns.
4. Receiver = air × code, add, divide by the code length.

**The code tree (OVSF).** Codes of different lengths can be used together, but only if none is the parent or child of another. A parent is repeated inside its children, so they are not orthogonal. A fast user needs a short code, and a short code blocks a large part of the tree.

**Codes need to start together.** Orthogonal codes work only when they are in time with each other. In the downlink one tower sends them all, so it is easy.
%%
!ar الكودين لازم يبدأوا مع بعض. لو واحد اتأخر chip واحدة الجمع مش هيبقى صفر.

**Time and frequency are opposite.** A bit of length $T_b$ has a spectrum that is zero at $1/T_b$. More than 90% of the power is in this first lobe. Make the pieces shorter (chips) and the spectrum becomes wider.

**The transmitter** multiplies data by the code, then modulates. **The receiver** demodulates, multiplies by the same code, adds over one bit and looks at the sign ("sum and dump"). The adding works like a narrow filter.

**Two users with different SF (figure 4.7):** SF 8 with the code 1, −1, −1, 1, −1, 1, 1, −1, and SF 4 with 1, −1, 1, −1. In the time of one SF 8 bit the other user sends two bits. Each receiver adds over its **own** code length.

**Not synchronised?** Move one of two orthogonal codes by one chip and the sum is 4, not 0. So orthogonality needs the same start.

@@ lec4.3
In FDMA and TDMA the cell is full when the last channel is taken. In CDMA there is no last channel. Each new user is noise for all others. The cell is full when the noise is so high that the needed quality $E_b/I_0$ is no longer reached.

**Where the formula comes from.** With perfect power control every user arrives with the same power $P$. You have one good signal $P$ and $N-1$ others, so the ratio before despreading is $\frac P{(N-1)P}=\frac1{N-1}$. Despreading improves it by $G_p$:

$$\frac{E_b}{I_0}=\frac{G_p}{N-1}\qquad\Rightarrow\qquad N=\frac{G_p}{E_b/I_0}+1$$

Other cells add interference too, a fraction **rif** of your own, so divide by $(1+rif)$.

**The second limit: codes.** In the downlink each user needs a code. If the code rate is 30 kb/s there are $3840/30=128$ codes. So the cell serves the **smaller** of the two numbers.

**What makes room for more users?** Lower $E_b/I_0$ (better coding), slower service (larger $G_p$), silence in speech (voice activity), sectors, and good power control.

**Cell breathing.** When many users come, the noise rises and far users cannot reach the tower any more. The cell becomes smaller. When they leave it grows again.
%%
!ar إثبات قانون عدد المستخدمين في 4 سطور: التداخل، وكثافته، وطاقة الـ bit، وبعدين القسمة.

**What the formula assumes:** one cell, $N$ active users, perfect power control, random codes, and interference that looks like white noise.

**Step by step**

1. Interference from the others: $I=(N-1)P_s$
2. Its density: $I_0=\dfrac I{R_{chip}}$
3. Energy of one bit: $E_b=\dfrac{P_s}{R_{bit}}$
4. Divide: $\dfrac{E_b}{I_0}=\dfrac{R_{chip}/R_{bit}}{N-1}=\dfrac{G_p}{N-1}$

@@ lec4.4
A WCDMA signal is multiplied by **two** codes, one after the other.

**1. Channelization code (OVSF).** Short, orthogonal. It does the spreading, so it changes the bandwidth. Its length is the SF and sets the bit rate.

**2. Scrambling code.** Long and noise-like. It is multiplied chip by chip at the same speed, so the bandwidth does not change. It is a signature that says who sent the signal.

**Why do we need both?** There are only a few OVSF codes, and they are orthogonal only when they are in time. Two towers, or two phones, are not in time with each other. So each source gets its own scrambling code and can then use the whole OVSF tree again.

**Downlink:** the source is the tower. Scrambling = which cell. Channelization = which user in the cell.

**Uplink:** the source is the phone. Scrambling = which phone. Channelization = which service of this phone.

**What happens in a handoff?** Downlink: the phone moves to another tower, so the **scrambling code changes** and it gets free channelization codes there. Uplink: the phone is still the same source, so **nothing changes**.

**N = 1.** Since cells are separated by codes, every cell can use the same 5 MHz. The reuse factor is 1 and no frequency planning is needed.
%%
!ar فيه 512 كود scrambling أساسي للخلايا في النزول، وأكتر من 16 مليون للموبايلات في الطلوع.

| | Channelization | Scrambling |
|---|---|---|
| Length down | 4 to 512 chips | 38400 chips (one 10 ms frame) |
| Length up | 4 to 256 chips (1 to 67 µs) | 38400 chips, or 256 (short) |
| Family | OVSF, orthogonal | Gold codes, noise-like |
| Number down | SF | $2^{18}-1$ exist, 8192 are used, **512** primary for cells |
| Number up | SF | $2^{24}$, about 16.8 million |

Chip rate = SF × channel bit rate. The index of a code goes from 0 to SF − 1.

Downlink channelization codes cannot be used twice in a cell. In the uplink every phone can use the same ones, because its scrambling code is different.

@@ lec4.5
The drawing looks like GSM with new names, plus a second road for data.

**Path:** UE → **Node B** → **RNC** → core network.

**Links:** **Uu** on the air, **Iub** from Node B to RNC, **Iur** between two RNCs, **Iu** to the core.

**What is new?**

- **Iur.** In GSM two BSCs never talk. In 3G a phone in soft handover can be connected to two Node Bs under different RNCs. The two RNCs must join the signals, so they need a link.
- **Two halves of the core.** Calls go the circuit way (**MSC**, **GMSC**). Internet goes the packet way (**SGSN**, **GGSN**). Both use the same HLR.

**Who does what?** The **Node B** is simple: it sends, receives and does the fast power control. The **RNC** is the brain: it decides who may enter (admission control), does handover and sets the quality target.

**Soft and softer.** Soft handover: two Node Bs at the same time. Softer handover: two sectors of the same Node B.
%%
!ar الـ Node B بيعمل inner loop بس. الـ RNC بيعمل الباقي: القبول، والـ handover، و open loop و outer loop.

**UE** = ME + **USIM**. The USIM holds the identity, runs the authentication and stores the keys.

| Node B | RNC |
|---|---|
| sends and receives, modulation | admission control |
| spreading and channel coding | channel allocation, packet scheduling |
| error handling | handover control, soft handover between two Node Bs |
| **inner loop** power control | power settings, **open loop** and **outer loop** |
| | ciphering, broadcast, cutting and joining packets |

**Working with GSM:** the BSC reaches the MSC over **A** and the SGSN over **Gb**. The RNC reaches the MSC over **Iu-CS** and the SGSN over **Iu-PS**. Both networks share one core. One RNC with its Node Bs is an **RNS**.

Inside the core ATM is used: AAL2 for calls, AAL5 for packets.

@@ lec4.6
Three layers describe the same data from three sides.

**Logical channel: what is it?** User traffic (DTCH) or control such as paging and cell information.

**Transport channel: how is it sent?** Alone or shared, with which protection. **DCH** belongs to one user. **FACH** and **DSCH** are shared. **RACH** is used by all phones to ask for access.

**Physical channel: where is it really?** A carrier frequency, a code, and a phase (I or Q).

**Example.** You open a web page. Logical: DTCH, because it is traffic. Transport: DCH, because you have a dedicated channel. Physical: DPDCH, which is carrier 1 with code $C_{16,3}$.

**Remember the direction:** only **RACH** and **CPCH** go up. Broadcast and paging always go down.
%%
!ar البيانات بتتبعت على شكل transport blocks، كل واحد 10 ms أو مضاعفاتها.

| Transport channel | For |
|---|---|
| **DCH** | one user, up and down |
| **DSCH** | shared data down, goes with a DCH |
| **BCH** | cell and system information |
| **PCH** | paging, or a change of the system information |
| **FACH** | the answer of the RNC to a phone |
| **RACH** | the phone asks for access |
| **CPCH** | small packets up, with fast power control |

Data is sent in **transport blocks**. One block takes 10 ms or a multiple of it.

@@ lec4.7
All users share one frequency, so a phone that is too loud destroys the cell for everybody. Power control keeps each phone at the **lowest power that still works**. That cures the near-far effect, makes room for more users and saves the battery.

**Open loop, before the connection.** The phone has no instructions yet. It measures the pilot of the tower, guesses the loss and starts with low power. If there is no answer, it tries again a little louder. The guess is not exact, because uplink and downlink have different frequencies and fade differently.

**Inner loop, during the connection.** In every slot the Node B compares the received SIR with the target. Too low: "up". Too high: "down". One command (TPC) in each slot, so **1500 per second**. It is faster than the fading of a walking user.

**Outer loop, slowly.** Is the target itself right? The RNC counts the wrong blocks (BLER). Too many errors: raise the SIR target. No errors at all: lower it, because power is wasted.

**One sentence for the exam:** the outer loop sets the target, the inner loop follows it, the open loop starts it.
%%
!ar ترتيب الـ loop: الـ RNC يحدد الهدف، والـ Node B يقيس ويقارن، ويبعت TPC، والـ RNC يراجع الأخطاء.

| Direction | Why control the power |
|---|---|
| Uplink | quality with least power, near-far, more capacity, battery |
| Downlink | quality, less interference to other cells, save base station power |

**The loop in order**

1. RNC sets the BLER target and sends a **SIR target** to the Node B.
2. Node B measures the SIR of the phone and compares, 1500 times in a second.
3. It sends **TPC bits**: up or down.
4. Every 10 ms or more the RNC looks at the errors again and corrects the SIR target.

1500 Hz is faster than fast fading, so the power follows the fades.

@@ lec4.8
R99 gives each user a fixed code and changes the **power** to follow the channel. HSDPA does the opposite: the power is constant and the **speed** changes.

**The six ideas, and why each helps**

1. **Adaptive modulation and coding.** Good channel: 16-QAM and little protection. Bad channel: QPSK and much protection.
2. **Fast scheduling in the Node B.** The RNC is far away. The Node B knows the channel now and gives the next 2 ms to a user who is on a peak.
3. **H-ARQ.** A wrong packet is not thrown away. It is kept and joined with the second copy (**soft combining**). Two bad copies can make one good packet.
4. **Short TTI of 2 ms** (before: 10 ms). Faster reaction and smaller delay.
5. **New channels.** Up to 15 codes with **SF 16** are shared by all users in time and code.
6. **New MAC-hs layer** in the Node B that does points 1 to 3.

**Schedulers.** Round Robin: everyone the same time. Max SIR: always the best user, highest total speed, but users at the edge get nothing. Proportional Fair: the user whose channel is best **compared with his own average**. It is the usual choice.

**Why SF 16 and 15 codes?** SF 16 gives 16 codes. One is kept for control, so 15 for data.

**HSUPA** does the same for the uplink, up to 5.76 Mb/s. **HSPA+** adds 64-QAM and MIMO, later two carriers together.
%%
!ar قبل HSDPA الـ power بيتغير والسرعة ثابتة. بعده العكس: الـ power ثابت والسرعة بتتغير حسب الـ CQI.

**Power control or rate control?**

| | Release 99 | HSDPA |
|---|---|---|
| Near user | less power, QPSK, rate 1/3 | same power, **16-QAM, rate 3/4** |
| Far user | more power, QPSK, rate 1/3 | same power, **QPSK, rate 1/3** |

The phone reports the channel with the **CQI**.

| HSDPA channel | Direction | SF |
|---|---|---|
| HS-PDSCH (carries HS-DSCH) | down, data | **16** |
| HS-SCCH | down, who gets what | 128 |
| HS-DPCCH | up, ACK and CQI | 256 |

**Why a short TTI of 2 ms is good:** the channel changes less inside it, a repeat is quicker, and the buffer is smaller. Each TTI carries one transport block of changing size, on 5 to 15 codes, shared in **time and code**.

**HSUPA (enhanced uplink, E-DCH):** fast H-ARQ, scheduling in the Node B (new MAC-e), TTI 10 ms (2 ms optional). New control channels: E-AGCH and E-RGCH give the permission, E-HICH sends ACK.

**HSPA+ and dual cell:** 64-QAM gives 21 Mb/s, MIMO with 16-QAM gives 28, both or two carriers give 42. In Release 8 the two carriers must be neighbours, from Release 9 they can be in two bands. Release 9 reaches 84 Mb/s.

@@ lec5.1
**Why a new system?** People wanted Internet, not calls. LTE throws away the circuit part: everything is an **IP packet**. That makes the network flat and fast.

**What the targets mean for the user.** 300 Mb/s is for the whole cell in 20 MHz with four antennas. Latency below 5 ms is good for games and calls. The bandwidth can be chosen from 1.4 to 20 MHz, so an operator can use a small piece of spectrum.

**Why is the uplink different?** OFDMA adds many carriers, so sometimes they all peak together. The signal has a high **peak-to-average power ratio (PAPR)**, and the amplifier must be large and wastes energy. That is fine in a tower, not in a phone. **SC-FDMA** has a lower PAPR, so the phone's battery lives longer.

**LTE-Advanced is LTE with more of everything**

- **Carrier aggregation**: up to five carriers of 20 MHz work as one of 100 MHz.
- **More antennas**: 8×8 down, 4×4 up.
- **Relay nodes**: small stations that bring the signal to the edge of the cell.
- **CoMP**: several base stations serve one user together, so an interferer becomes a helper.
- **HetNet with ICIC**: small cells inside big ones, with rules that keep them from disturbing each other.
%%
!ar WiFi و WiMAX من عيلة IEEE، و LTE كان رد 3GPP على WiMAX. والـ GUTI بيخبي الـ IMSI.

| Year, release | System | Peak | Average of a user |
|---|---|---|---|
| | GPRS | 171.2 kb/s | 50 kb/s |
| | EDGE | 384 kb/s | 150 kb/s |
| 2001, R4 | UMTS | 2 Mb/s | 384 kb/s |
| 2002, R5 | HSDPA | 14.4 Mb/s | 10 Mb/s with HSUPA |
| 2004, R6 | HSUPA | 5.76 Mb/s up | |
| R8, R9 | HSPA+ | 42 to 84 Mb/s | 20 Mb/s |

**The other family, IEEE**

| WiFi | 802.11 | b | a | g |
|---|---|---|---|---|
| Band (GHz) | 2.4 | 2.4 | 5 | 2.4 |
| Mb/s | 2 | 11 | 54 | 54 |

WiMAX (802.16) started with 30 to 40 Mb/s and later reached 1 Gb/s for fixed stations. LTE was 3GPP's answer to it.

**More LTE targets:** 200 active users in a 5 MHz cell, best speed at 0 to 15 km/h, high performance to 120 km/h, bands from about 450 MHz to 3.8 GHz, bands 1 to 25 for FDD and 33 to 43 for TDD.

| Security | With |
|---|---|
| mutual authentication | EPS-AKA |
| encryption | AES, SNOW 3G |
| integrity (no changed messages) | EIA1, EIA2 |
| hide the IMSI | **GUTI** |
| links inside the network | IPsec |

LTE-Advanced spectral efficiency: 3 bit/s/Hz down and 1.5 up.

@@ lec5.2
LTE has only two parts: the radio network **E-UTRAN**, made of eNBs only, and the core, the **EPC**.

**Where did the RNC go?** Its work moved into the **eNB**. Fewer boxes on the way mean less delay and less cost. eNBs talk directly over **X2**, for example to prepare a handover.

**Two planes.** User data and control take different roads. This is the key to the drawing:

- **Control** (dashed line): eNB → **MME** → HSS. The MME checks who you are, knows where you are and sets up the connection. It never touches your data.
- **User data** (solid line): eNB → **S-GW** → **P-GW** → Internet. The S-GW is the fixed point when you move between eNBs. The P-GW gives you the IP address and is the door to the Internet.

**Three states of a phone.** Off or not registered: **detached**. Registered but quiet: **idle**. It keeps its IP address, and the network knows only the tracking area, so it must page. Sending data: **connected**. The network knows the cell.

**Handover in LTE is hard**: one eNB at a time. But it is prepared over X2 and is very fast.
%%
!ar شبكة 3G كانت 4 مستويات، و LTE مستويين بس، عشان كده اسمها flat وأسرع.

**UMTS had four levels** (Node B, RNC, SGSN, GGSN). **LTE has two** (eNB, gateway). That is why it is called flat.

| Block | Jobs in the lecture |
|---|---|
| **eNB** | admission control, resource allocation and handover, ciphering, broadcast, header compression, repeats |
| **MME** | bearers, authentication and keys, location of the UE, from idle to active |
| **HSS** | subscription data of all users |
| **S-GW** | routes packets, fixed point between eNBs and for 2G and 3G, data for charging |
| **P-GW** | IP address, QoS, Internet, fixed point for WiFi and WiMAX |

**States.** In **idle** the phone sleeps most of the time and wakes up to listen (DRX). An **active** phone can be in sync (sends and receives) or out of sync (only receives).

@@ lec5.3
**The enemy is delay spread.** Copies of a symbol arrive 2 to 3 µs late. In a fast single-carrier system a symbol is shorter than that, so the copies fall into the following symbols: ISI.

**The idea.** Divide the fast stream into many slow streams and send each on its own **subcarrier**. With 15 kHz each symbol lasts 66.7 µs, much longer than the delay. Now a late copy disturbs only the first small part of the symbol.

**Orthogonal.** Normally carriers need space between them. If the spacing is exactly $\Delta f=1/T_b$, each subcarrier finishes a whole number of periods in one symbol. Multiply two different ones and add over the symbol, and you get zero. So they may overlap, and we save almost half of the band.

**Cyclic prefix.** Copy the last part of the symbol and put it in front. Late copies fall into this part, and the receiver throws it away. Why a copy and not silence? With a copy, the receiver always sees a complete circle of each subcarrier, so they stay orthogonal.

**IFFT and FFT.** Nobody builds 1200 oscillators. The IFFT calculates the sum of all subcarriers in one step. The receiver uses the FFT to separate them.

**The chain:** bits → mapping (QPSK) → serial to parallel → **IFFT** → parallel to serial → add CP → send. The receiver goes back: remove CP → serial to parallel → **FFT** → demap.

**Weak points of OFDM:** high PAPR, and it needs exact frequency and timing. A small frequency error destroys the orthogonality (ICI).
%%
!ar رسمة الـ FFT: رتب الدخل 0 و 2 و 1 و 3، اجمع واطرح، اضرب آخر خط في $-j$، واجمع واطرح تاني. وللـ IFFT خد الـ conjugate واقسم على 4 واعمل conjugate في الآخر.

| Single carrier | Many carriers |
|---|---|
| high rate means wide band | each carrier is narrow |
| above about 20 kHz the channel is **frequency selective** | each one sees a **flat** channel |
| complex equaliser, more complex with more bandwidth | almost no equaliser |

**What 15 kHz and 66.7 µs give:** good spectral efficiency (small guard bands), less ISI, and safety against selective fading. A 10 MHz single carrier has symbols of 0.1 µs, much shorter than the delay of 2 to 3 µs.

**The 4-point graph (learn to draw it)**

!fig fft4 | For the IFFT: take the conjugate of X, divide by 4, go through this graph, and take the conjugate again.

1. Write the inputs in **bit-reversed order**: 0, 2, 1, 3.
2. First stage: add and subtract the pairs (0, 2) and (1, 3).
3. Multiply the last line by $W_4^{-1}=-j$.
4. Second stage: add and subtract again.

For **8 points** the order is 0, 4, 2, 6, 1, 5, 3, 7, and there are three stages. The factors are $W_8^{-1}=\frac{1-j}{\sqrt2}$, $W_8^{-2}=-j$, $W_8^{-3}=\frac{-1-j}{\sqrt2}$.

**The full chain of the slides:** modulator → S/P → IFFT → P/S → add CP → DAC → × $\cos2\pi f_0t$ → channel → × $\cos2\pi f_0t$ → low-pass filter → ADC → remove CP → S/P → FFT → P/S → demodulator.

**LTE downlink (OFDMA):** the bits of UE1, UE2 and UE3 are modulated separately, then **resource element mapping** puts each user on his own subcarriers. The phone uses the FFT, **selects** its own elements, estimates the channel, equalises and demodulates.

@@ lec5.4
Draw time to the right and frequency up. LTE cuts this area into small tiles.

- **Resource element (RE)**: one subcarrier for one symbol. The smallest tile. It carries 2, 4 or 6 bits.
- **Resource block (RB)**: 12 subcarriers (180 kHz) for one slot (0.5 ms, 7 symbols). $12\times7=84$ RE. The scheduler hands out these blocks.
- **Time**: 2 slots = 1 subframe (1 ms) = 14 symbols. 10 subframes = 1 frame (10 ms).

**From MHz to Mb/s, with the reason for each step**

1. RB = BW ÷ 200 kHz. A block is 180 kHz wide, and the extra 20 kHz is the share for the guard bands at the edges.
2. × 12: subcarriers.
3. × bits per symbol: bits sent in one OFDM symbol.
4. × 14000: symbols in one second (14 in each millisecond).
5. × (1 − overhead): some tiles are used for pilots and control, not for data.
6. × layers: with MIMO, 2 or 4 streams are sent at the same time on the same frequency.

**Pilots (reference signals)** are known symbols spread over the grid. The receiver uses them to learn the channel, like the training sequence of GSM.

**Extended CP** is for very large cells with long delays. Only 6 symbols fit in a slot, so 72 RE and 12000 symbols per second.
%%
!ar أول symbol في الـ slot أطول شوية: 71.87 والباقي 71.35 µs، والمجموع 500 µs.

**How long is one symbol?**

| | CP | Whole symbol |
|---|---|---|
| normal, first in the slot | 5.2 µs | 71.87 µs |
| normal, the other six | 4.68 µs | 71.35 µs |
| extended (all six) | 16.67 µs | 83.33 µs |

Check: $71.87+6(71.35)=500$ µs, one slot.

Frames are numbered with the **SFN** from 0 to 1023 (the slide writes 1103).

| Bandwidth (MHz) | 1.4 | 3 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|---|
| Guard, each side (MHz) | 0.16 | 0.15 | 0.25 | 0.5 | 0.75 | 1 |
| Sampling (MHz) | 1.92 | 3.84 | 7.68 | 15.36 | 23.04 | 30.72 |

**Why is FFT 512 used for 5 MHz?** $512\times15$ kHz $=7.68$ MHz, more than the band. Only 300 carry data, one in the centre (DC) is empty, and the rest are guard carriers.

The smallest thing the scheduler can give is **one pair of resource blocks** for 1 ms. Each block can have its own modulation and coding. The operator can move the centre frequency in steps of 100 kHz.

Error coding in LTE: convolutional 1/3 for control, **turbo 1/3** for data.
