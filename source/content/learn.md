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

@@ lec1b.1
Interference is a signal from another user that enters your receiver. Noise can be beaten with more power. Interference often cannot, because the other user can raise the power too.

1. **Near-far.** Two phones send to the same tower. The near one arrives thousands of times stronger and covers the far one. Cure: **power control**. The tower tells the near phone to send less, so all arrive equally strong.
2. **Adjacent channel.** Your neighbour on the frequency axis leaks into your channel because filters are not perfect. Cure: better filters, and never give neighbour channels to the same cell.
3. **Co-channel.** A cell further away uses exactly your frequency. A filter cannot help, because the frequency is the same. Raising the power does not help either, because that cell would do the same. Only **distance** helps, and distance means a larger N.

**The S/I formula, step by step.** At the cell edge you are at distance $R$ from your tower. The interferers are at about $D$. Power falls with distance to the power $n$, so

$$\frac SI=\frac{R^{-n}}{n_0D^{-n}}=\frac{(D/R)^n}{n_0}=\frac{(\sqrt{3N})^n}{n_0}$$

The transmit power cancels. Only the geometry (N) and the environment (n) are left. $n_0$ is the number of interferers in the first ring: **6** with normal antennas, **2** with 120° sectors, **1** with 60° sectors.

**Using it.** The system tells you the S/I it needs (AMPS 18 dB, GSM about 12 dB). Change it to a ratio, solve for N, and take the next allowed value above it.
%%
!ar الـ power control بيخلي كل الموبايلات توصل للبرج بنفس القوة. والـ tier التاني بعيد فبنهمله.

**Why it matters.** Interference is the main limit of a cellular system. It is worse in cities, because the noise floor is higher and there are many base stations and mobiles.

**Power control in one picture:** without it UE1, UE2 and UE3 arrive with different levels and the strongest covers the weakest. With it all arrive with the same level. Each user sends **just enough** power.

**Adjacent channel rule:** keep the frequencies inside one cell as far apart as possible.

**From watts to the formula**

1. Power law: $P_r(d)=P_0\left(\dfrac d{d_0}\right)^{-n}$, with $n$ from 2 (line of sight) to 6.
2. Signal: $S\propto R^{-n}$. Each interferer: $I\propto D^{-n}$.
3. All base stations send the same power, so $P_0$ cancels: $\dfrac SI=\dfrac{R^{-n}}{n_0D^{-n}}$.

The cells of the **second tier** are so far away that we ignore them.

@@ lec1b.2
A call must continue while you move from one cell to the next. Moving the call to a new channel in the new cell is a **handoff** (handover).

**How it goes.** The phone and the tower measure the signal all the time. When it falls below the handoff level $P_{HO}$, the MSC looks for a better cell, reserves a channel there, and tells the phone to change. All this takes a few seconds. If the signal reaches $P_{min}$ first, the call is lost.

**The margin** $\Delta P=P_{HO}-P_{min}$ is the safety space.

- Too large: the handoff starts too early. The MSC does many useless handoffs.
- Too small: there is not enough time and the call drops.

**From power to time.** The log-distance law gives the distance for each level. The time is the distance between the two points divided by the speed. A faster car has less time, so it needs a larger margin.

**Hard or soft.** In GSM the next cell uses another frequency, so the phone must leave the old one first: **break before make**, a very short cut. In CDMA all cells use the same frequency, so the phone can listen to two towers together: **make before break**, no cut.

**Why handoffs get priority.** A dropped call annoys people more than a call that never started. So networks keep some channels only for handoffs (guard channels) or let handoff requests wait in a queue.
%%
!ar أنواع الـ handoff من ناحية الشبكة: **intra-cell** تردد تاني في نفس الخلية، **intra-BSS** خلية تانية على نفس الـ BSC، **inter-BSS** على BSC تاني، **inter-MSC** على MSC تاني.
!ar في الـ soft handoff: المحطة الجديدة تعدي **T_ADD** فتدخل الـ active set. القديمة تنزل تحت **T_DROP** فيبدأ عداد. لو العداد خلص تخرج، ولو رجعت قوية العداد يتلغي.

**Handoff types, seen from the network** (the course outline names them)

!fig hotypes | The higher the level, the more equipment must help.

| Type | From → to | Who does it |
|---|---|---|
| **Intra-cell** | another frequency in the **same cell**, because of narrow-band interference | BSC |
| **Intra-BSS** | another cell of the **same BSC** | BSC |
| **Inter-BSS** | a cell of **another BSC**, same MSC | MSC |
| **Inter-MSC** | a cell of **another MSC** | both MSCs together |

**Handoff types, seen from the link:** hard and soft, in the table above.

**Soft handoff step by step (3G)**

!fig softho | The active set is the list of base stations the phone talks to at the same time.

1. BS2 rises above **T_ADD**: it joins the **active set**. The phone talks to both.
2. BS1 falls below **T_DROP**: a timer **T_TDROP** starts.
3. If BS1 rises above T_DROP again, the timer is cancelled.
4. If the timer ends, BS1 leaves the active set. Only BS2 is left.

**Is the signal really falling?** It can be a short fade. So the base station watches it for a while and makes sure that the mobile is moving away before it starts the handoff.

**Proper and improper handoff.** Improper: the level falls below the minimum before the new channel is ready, so the call ends. Proper: the change happens at the threshold, above the minimum.

@@ lec1b.3
The city grows but the spectrum does not. Three ways to serve more people with the same channels:

**1. Cell splitting.** Replace a busy cell with smaller ones, each with its own tower and less power. If the radius becomes half, the area is a quarter, so about **four** times as many cells and four times the capacity. $D$ shrinks together with $R$, so $D/R$ and S/I do **not** change.

How much must the power fall? The edge must still receive the same power: $P_{t2}=P_{t1}(R_2/R_1)^n$. With $n=4$ and half the radius that is $1/16$, or 12 dB less.

**2. Sectoring.** Keep the cell but replace the round antenna with three antennas of 120° (or six of 60°). Each looks in one direction, so it hears only the interferers in front of it: 2 instead of 6 for 120°. S/I improves by a factor of 3 (4.8 dB), and the operator can move to a **smaller N**. That brings the capacity. The price: each sector has only a third of the channels, so trunking is less efficient, and there are handoffs between sectors.

**3. Microcell zone.** Three antennas at the edge of the cell share one base station. When the phone moves from one zone to the next, the base station switches the **same channel** to the other antenna. So no handoff is needed, and the power is low.

**Umbrella cell.** A large cell above many small ones. Fast cars use the large one (few handoffs), people who walk use the small ones (high capacity).

**Repeater or relay?** A repeater is like a loudspeaker: it repeats everything, the noise too. It extends coverage but adds no capacity. A relay listens, understands, corrects the errors and speaks again.
%%
!ar الـ splitting بيحصل بالتدريج، فالقنوات بتتقسم مجموعتين: واحدة للخلايا الصغيرة وواحدة للكبيرة. والـ sectoring هو الوحيد اللي بيضيع شوية trunking efficiency.

**Splitting in detail**

- The new small cells have their own base station, a **lower antenna** and less power.
- The new base stations stand halfway between the large ones. The ratio Q stays the same, so the frequency plan can be scaled down.
- Not all cells split on one day. During the change the channels are in **two groups**: one for small cells (slow users), one for large cells (fast users). At the start the small group has few channels, and at the end the large group has none.
- Price: many base stations, and the channel assignment is complicated.

**Sectoring in detail**

- Good: better S/I, smaller N, more capacity, **without less transmit power**.
- Bad: more handoffs, more load on switching, more antennas, less trunking efficiency.

**Microcell zone in detail**

- Three zone sites at the edge, one base station in common, joined by coaxial cable, fibre or microwave.
- The zone with the strongest signal serves the mobile, and the channel is active **only in that zone**.
- So there is less co-channel interference, no loss of trunking efficiency and no handoff at the MSC. Good for highways, city corridors and places that are hard to reach.

**Splitting and the zone method keep the trunking efficiency. Sectoring loses some of it.**

**Repeaters** are bidirectional and work on the whole band. Use them in buildings, valleys and tunnels. A **distributed antenna system** (DAS) or directional antennas spread the signal inside. They help coverage, not capacity.

**LTE relay, type 1:** RF down-conversion → demodulate and decode → encode and modulate again → up-conversion → power amplifier. It can work in half or full duplex, and on the same carrier (inband) or another one (outband). Used at the cell edge.

@@ lec1b.4
A cell with 24 channels can serve 150 people, because they do not all talk at the same moment. Sharing a few channels between many users is **trunking**.

**Two numbers describe one user:** how often he calls ($\lambda$, calls per hour) and how long he talks ($H$, in hours). Their product is his traffic $A_u=\lambda H$ in **Erlang**. It is the part of the hour in which he keeps a channel busy.

**One number describes the service:** the **grade of service** (GoS). It is the probability that a call finds all channels busy in the busiest hour. 1% means one call in a hundred is refused.

**Erlang B** connects the three: number of channels, traffic, blocking. The formula is long, so you read the table. Go to the row of your channels and the column of your GoS. The number there is the **traffic the cell can carry**, in Erlang.

Then divide by the traffic of one user, and you have the number of users.

**Why is one big group better than two small ones?** 20 channels at 1% carry 12.0 Erlang. Two separate groups of 10 carry only $2\times4.46=8.9$. In a big group, a free channel is easier to find. This is **trunking efficiency**, and it is the reason sectoring loses a little capacity.

**Erlang B or C?** In B a refused call disappears. In C it waits in a queue until a channel is free. This course calculates with B.
%%
!ar فروض Erlang B: المكالمات عشوائية (Poisson)، والمستخدمين كتير، وأي قناة فاضية متاحة للكل، والمكالمات الطويلة أقل احتمالا.

| Word | Meaning |
|---|---|
| set-up time | time to give a channel to a user who asks |
| blocked call | a call that finds no free channel |
| holding time $H$ | average length of a call |
| request rate $\lambda$ | average number of calls in an hour |
| traffic intensity $A$ | how busy the channels are, in Erlang (no unit) |
| load | traffic of the whole system |

One channel can carry from 0 to 1 Erlang. Busy for 30 minutes in an hour is 0.5 Erlang.

**What Erlang B assumes**

1. Calls arrive at random (Poisson) and do not depend on each other.
2. There are very many users, but a **finite** number of channels.
3. Every free channel can be used by everybody.
4. Long calls are less probable than short ones (exponential).
5. A blocked user goes back to the pool and may try again at any time.

**Erlang C** asks another question: what is the probability that the caller **waits longer than** a given time?

| Channels | GoS 0.01 | 0.005 | 0.002 | 0.001 |
|---|---|---|---|---|
| 2 | 0.153 | 0.105 | 0.065 | 0.046 |
| 4 | 0.869 | 0.701 | 0.535 | 0.439 |
| 30 | 20.34 | 19.03 | 17.5 | 16.68 |
| 31 | 21.19 | 19.85 | 18.2 | 17.44 |
| 41 | 29.89 | 28.23 | 26.5 | 25.24 |

@@ lec2.1
Between the tower and your phone the signal loses power for three different reasons. They act together, but each one has its own size in space.

**1. Free space loss.** The energy spreads over a larger and larger ball. At double distance the surface is four times larger, so you catch a quarter of the power (6 dB less). This is smooth and easy to calculate.

**2. Large-scale fading (shadowing).** A building or a hill stands in the way. When you walk behind it, the power falls by 10 or 20 dB, and it comes back when you leave the shadow. It changes slowly, over tens of metres.

**3. Small-scale fading.** The signal reaches you on many paths: directly, from a wall, from a bus. Each path has another length, so the waves arrive with different phases. If two are in step they add. If they are opposite they cancel, and the signal nearly disappears. Move half a wavelength (about 16 cm at 900 MHz) and everything is different. That is why it is so fast.

**Two results of multipath.** The copies arrive at different times, so one symbol runs into the next: **inter-symbol interference (ISI)**. And if you move, each path changes its frequency a little: the **Doppler** effect.

**What makes the paths?** Compare the object with the wavelength. Much larger (a wall, the ground): **reflection**. A sharp edge (a roof): **diffraction**, the wave bends into the shadow. As small as the wavelength or smaller (leaves, a lamp post): **scattering** in all directions. Another material: **refraction**, the direction changes inside it.
%%
!ar الـ free space loss بيتحسب بالظبط. الـ shadowing والـ multipath عشوائيين. وكل ما التردد يعلى الموجة تتصرف زي النور.

**Three facts the lecture adds**

- Most mobile links have **no line of sight**, and the speed of the phone changes how the fading looks.
- Free space loss is **deterministic**: you can calculate it exactly. Shadowing and multipath are random.
- The higher the frequency, the more the wave behaves like light. Then even a wall, a truck or trees can block it.

**Reflection:** a perfect conductor reflects everything. A dielectric (glass, brick) reflects a part and lets the rest in. **Refraction** is the change of direction of that rest.

@@ lec2.2
**Three ways a radio wave can travel.** Ground wave follows the surface of the earth (long and medium wave radio). Sky wave goes up, is turned back by the ionosphere and comes down far away (short wave). **Line of sight** goes straight, above about 30 MHz. Mobile networks, satellites and microwave links are in the third group. But in a city, a phone seldom sees the tower, so it lives from reflected and diffracted waves.

**Doppler.** When you drive towards the tower you meet more waves each second, so the frequency looks higher. When you drive away it looks lower. The change is $f_d=\frac v\lambda\cos\theta$, where $\theta$ is the angle between your direction and the wave. At 90° nothing changes.

**How do we live with fading?**

- **Diversity.** Use two copies that do not fade together, and take the better one or add them. Time diversity sends again later, frequency diversity uses another frequency, space diversity uses two antennas.
- **Equalisation.** The receiver learns what the channel does to known bits (the training sequence), then does the opposite to the data. It removes the ISI.
- **Channel coding** corrects the errors that are left.
%%
!ar أكبر Doppler لما تكون ماشي على البرج على طول، لأن $\cos0=1$.

| | Path | Frequency | Example |
|---|---|---|---|
| Ground wave | follows the earth | below 2 MHz | AM radio |
| Sky wave | reflected by the ionosphere | 2 to 30 MHz | short wave |
| Line of sight | straight | above 30 MHz | satellite, microwave, FM, mobile |

**Largest Doppler shift:** when you drive straight to the tower, $\cos0=1$ and $f_d=v/\lambda$.

@@ lec2.3
**When do you use it?** When nothing stands between the two antennas: satellites, microwave links, or a question that says "free space".

**Where Friis comes from.** The transmitter sends $P_tG_t$ in your direction. At distance $d$ it is spread over a ball with the surface $4\pi d^2$. The receiving antenna catches what falls on its area $A_e=\frac{G_r\lambda^2}{4\pi}$. Multiply the three and you have Friis.

**Why does a higher frequency lose more?** The space does not eat it. A small wavelength means a small antenna area for the same gain, so you catch less.

**In dB it is only adding.** The losses of the path are collected in one number, the **FSPL**. Then $P_r=P_t+G_t+G_r-FSPL$. This line is the **link budget**.

**Antenna gain.** An antenna does not make power. It points the power in one direction, like the mirror of a torch. An **isotropic** antenna sends equally in all directions: gain 1, or 0 dBi. For a horn or a dish the gain depends on its area measured in wavelengths: $G=4\pi A_e/\lambda^2$.
%%
!ar الـ 32.4 جاية من $20\log\frac{4\pi}c$ بوحدات MHz و km، عشان كده الوحدات دي إجبارية.

**Friis in two steps**

1. Power density at distance $d$: $P_d=\dfrac{P_tG_t}{4\pi d^2}$ in W/m².
2. Power collected: $P_r=P_dA_e$ with $A_e=\dfrac{G_r\lambda^2}{4\pi}$.

The constant 32.4 comes from $20\log\dfrac{4\pi}{c}$ with MHz and km. That is why the units must be **MHz and km**.

For a horn $A_e=e_a\times$ (width × height). If no efficiency is given, take 1. Typical values are 0.6 to 0.75.

@@ lec2.4
In a city the power falls faster than in free space, because buildings and the ground take their part. We do not calculate each building. We say: the power falls with $d^n$ and measure $n$.

**How to use the model**

1. Somebody measures the power at one reference distance $d_0$ (near the tower, but not too near). This one number already holds the transmit power, the gains and the frequency.
2. For any other distance, subtract $10n\log(d/d_0)$.

**What n means.** $n=2$ is free space. In a city it is about 3 to 4, so at ten times the distance you lose 30 to 40 dB. Inside a building along a corridor it can be less than 2, because the walls guide the wave.

**Solving for the distance.** Sometimes the power is given and the distance is asked (handoff, coverage). Turn the formula: $\log\frac d{d_0}=\frac{P_r(d_0)-P_r}{10n}$, then 10 to the power of it.
%%
!ar المسافة $d_0$ جوه المباني 1 m، وبره 100 m أو 1 km، ولازم تكون في الـ far field.

**Inside a building** the distances are short, and the level changes with the walls, the furniture and even an open door. So $d_0$ is 1 m indoors, and 100 m or 1 km outdoors. It must be in the **far field** of the antenna.

In watts the same law is $P_r(d)=P_r(d_0)\left(\dfrac d{d_0}\right)^{-n}$.

@@ lec2.5
Free space is too kind, and the log-distance model needs a measurement. Engineers Okumura and Hata measured in Tokyo and wrote formulas that need only four things: **frequency, distance, height of the tower, height of the phone**.

**What each term does**

- $69.55+26.16\log f$: a higher frequency loses more.
- $-13.82\log h_b$: a higher tower loses less.
- $-a(h_m)$: a correction for the height of the phone. At 1.5 m it is almost 0.
- $(44.9-6.55\log h_b)\log d$: the slope. Divide it by 10 and you have the exponent $n$. For $h_b=30$ m it is 35.2, so $n\approx3.5$.
- $C_M=3$ dB: only for the centre of a big city, in COST 231.

**Choosing the model.** Up to 1500 MHz (GSM 900): Okumura-Hata. Above it (1800, 2100 MHz): COST 231. Then choose $a(h_m)$ for the size of the city.

**Finding n from measurements.** You have powers at several distances and look for the line that fits best. "Best" means the sum of the squared errors is the smallest: **minimum mean square error**. Write $E(n)=\sum(P_i+10nx_i)^2$ with $x_i=\log(d_i/d_0)$, set the derivative to zero, and you get $n=-\frac{\sum P_ix_i}{10\sum x_i^2}$.
%%
!ar إثبات القانون: اكتب الخطأ، فاضل، وساوي بالصفر، هيطلع قانون $n$.

**How the least squares formula appears**

1. The model says $P_i'=-10n\,x_i$ with $x_i=\log\dfrac{d_i}{d_0}$ (and $P(d_0)=0$).
2. Error: $E(n)=\sum(P_i+10nx_i)^2$
3. Derivative equal to zero: $\sum 2(P_i+10nx_i)(10x_i)=0$
4. So $n=-\dfrac{\sum P_ix_i}{10\sum x_i^2}$.

The practical models are better than free space, because they include the city and the antenna heights.

@@ lec2.6
One tower, many phones, one piece of air. Multiple access is the rule that keeps the users apart. Think of a rectangle: frequency on one side, time on the other.

- **FDMA** cuts it into horizontal stripes. Each user has his own frequency for the whole call. Simple, but an empty stripe is wasted, and guard bands are needed between stripes.
- **TDMA** cuts it into vertical stripes. All users have the same frequency but take turns. It needs exact timing and guard times.
- **GSM uses both**: carriers of 200 kHz, each with 8 time slots.
- **CDMA** does not cut. Everybody uses everything, and each user has a **code**. All other users look like noise, so the number of users has a soft limit.
- **OFDMA** cuts in both directions into small tiles. The tower gives each user the tiles where his channel is good, and changes it every millisecond.
- **NOMA** lets two users share one tile with different power. The receiver first reads the strong one, subtracts it, then reads the weak one.

**Do not mix up** multiple access (who shares) with duplexing (up and down: FDD, TDD).
%%
!ar كل طريقة وليها تمن: FDMA محتاج guard band، و TDMA محتاج guard time، و CDMA محتاج power control.

**Guard band** (FDMA) and **guard time** (TDMA) are the price of sharing with sharp borders. CDMA needs **power control** in their place. OFDMA needs exact frequency and timing.

@@ lec2.7
Each generation was made to solve the problem of the one before it.

- **1G**: phone calls while moving. Analog, no security, few users, a different system in each country.
- **2G**: digital speech, so better quality, encryption, SMS, and the same GSM everywhere. Data was very slow.
- **2.5G and 2.75G**: packets. You pay for data, not for time, and the connection stays open.
- **3G**: a new wide radio channel with codes. Video calls and real Internet.
- **4G**: only IP packets, OFDMA, small delay. Speech is an application (VoLTE).
- **5G**: very high speed, very small delay and very many devices (cars, machines).

**Circuit or packet?** Circuit switching keeps a line for you even when you are silent. Packet switching sends pieces only when there is something to send, so many users share the line.

**Who is who.** The operator has the licence and the customers. The vendor makes the equipment. The contractor builds the sites. In a **cell site** you find the antennas, the base station, batteries or a generator, GPS for exact timing, and the **backhaul**, which is the link to the core network.
%%
!ar كل جيل بيحل مشكلة اللي قبله. 1G مكانش فيه roaming، و 2G نته بطيء، و 3G سرع، و 4G كله IP، و 5G كل حاجة متوصلة.

- **0G (1960):** MTA in Sweden, with vacuum tubes, 40 kg. One tower for a region, transmitters that reached 50 miles, few channels.
- **1G (1979):** first network by NTT in Japan. NMT in the Nordic countries, TACS in the UK, AMPS in America. Martin Cooper of Motorola made the first handheld phone. Voice with FM, control with FSK. The systems did not fit together: **no roaming**.
- **2G:** the GSM group started in 1982, the first commercial network was in Germany in 1992. Other 2G systems: D-AMPS, and CDMA IS-95A with 9.6 or 14.4 kb/s.
- **2.5G:** WAP brought web pages to the phone, and location services began. IS-95B reached 115.2 kb/s.
- **3G (IMT-2000):** from 144 kb/s to more than 2 Mb/s. GSM became **WCDMA (UMTS)**, IS-95 became **CDMA2000**. Always on.
- **4G:** at least 100 Mb/s down and 50 Mb/s up, voice over IP.
- **5G:** 1 to 10 Gb/s, Internet of Everything, cars that talk to each other, NOMA and millimetre waves.

**Vendors in the lecture:** Alcatel-Lucent, Ericsson, Huawei, Samsung, Nokia, ZTE, NEC, Juniper, Ciena, TP-Link, D-Link. **Contractors** build towers, lay fibre and repair in emergencies.

The network has three parts: **RSS** (phone and base stations), **NSS** (switching) and **OSS** (operation). The next chapter opens each one.

@@ lec3.1
GSM joins FDMA and TDMA. First the band is cut into **carriers** of 200 kHz. Then each carrier is cut in time into **8 slots**. One user has one slot on one carrier, again and again.

**FDD.** Each carrier has a partner: uplink in the lower band, downlink 45 MHz higher (GSM 900). That distance is the **duplex distance**. It keeps the strong transmitted signal out of the phone's own receiver.

**Calculate the carriers:** $25\text{ MHz}/200\text{ kHz}=125$. One is left empty as a guard, so **124**. Times 8 slots: 992 channels. Carrier number $n$ has the uplink frequency $890+0.2n$ MHz, and the downlink is 45 MHz above it.

**Why 900 and 1800?** 900 MHz reaches further and goes better through walls, so it covers the countryside. 1800 MHz has more bandwidth (374 carriers) and smaller cells, so it serves the city.

**GMSK** is the modulation: 1 bit per symbol, and the wave has a constant amplitude. The amplifier of the phone can work at full efficiency, which saves the battery.

**Three kinds of security:** the SIM proves who you are (authentication), A5 encrypts the air, and the TMSI hides your real number.
%%
!ar مميزات GSM: صوت مؤمن و roaming في العالم كله. وعيبه: البيانات بطيئة.

| | |
|---|---|
| **Good in GSM** | secure and reliable voice, roaming in the whole world, mature |
| **Weak in GSM** | slow data, not efficient for multimedia |

GSM 900 has a wavelength of about 33 cm, GSM 1800 about 17 cm. A network of one operator is a **PLMN**.

@@ lec3.2
**What is a burst?** The piece of signal a phone sends in its slot. It lasts 577 µs and has room for 156.25 bits. Not all of them are your speech:

- **2 × 57 data bits** in two halves.
- **26 training bits in the middle.** The receiver knows them. By comparing what arrives with what it expects, it learns the multipath channel and can undo it. They are in the middle so that no data bit is far from them.
- **3 tail bits** at each end give the amplifier and the decoder time to start and stop.
- **2 stealing flags** say if a half was taken for an urgent message (FACCH).
- **8.25 guard bits**: silence of 30 µs, so that phones at different distances do not overlap.

**Timing advance.** A far phone hears the tower later, and its answer comes back later again. So the tower tells it to send earlier. With this, the guard time can stay small.

**The time ladder.** Slot 0.577 ms → frame of 8 slots, 4.615 ms → multiframe of 26 frames, 120 ms. In the 26 frames, 24 carry speech, one carries the SACCH and one is empty so that the phone can listen to neighbour cells.

**Follow the speech:** 13 kb/s from the encoder → channel coding adds protection, 22.8 kb/s → training, flags and guard bits, 33.85 kb/s. That is exactly one eighth of 270.833 kb/s.

**Interleaving** spreads neighbour bits over many bursts. If one burst is lost, each word loses only a few bits, and the channel code can repair them.
%%
!ar احفظ سلسلة السرعات: 13 ثم 22.8 ثم 33.85 ثم 270.83 kb/s.

**Transmitter chain with the rates:** microphone → speech encoder **13** kb/s → channel encoder **22.8** → interleaver → ciphering → burst assembly and multiplexing **33.85** → modulator **270.83**.

**Receiver chain:** demodulator → burst disassembly → deciphering → de-interleaver → channel decoder → speech decoder → loudspeaker.

148 bits are sent in 546 µs. With the 8.25 guard bits the slot is 156.25 bits in 577 µs.

| Phone class | GSM 900 | GSM 1800, 1900 |
|---|---|---|
| 1 | 2 W (33 dBm) | 1 W (30 dBm) |
| 2 | 0.8 W (29 dBm) | 0.25 W (24 dBm) |
| 3 | 0.25 W (24 dBm) | |
| 4 | 0.13 W (21 dBm) | |

More power gives more range, but empties the battery and disturbs other cells. The base station changes its power in steps of **2 dB**: at least 6 steps for the coverage, up to 15 steps for downlink power control.

@@ lec3.3
Learn the drawing as a path, then hang the databases on the MSC.

**Path:** phone → **BTS** (the radio) → **BSC** (manages many BTSs) → **MSC** (the exchange) → **GMSC** (the gate) → landline network.

**Links:** phone to BTS is **Um**, BTS to BSC is **Abis**, BSC to MSC is **A**.

**Three subsystems**

- **RSS**, the radio part: phones and the base station subsystem.
- **NSS**, the switching part: exchanges and databases.
- **OSS**, operation and maintenance: watches errors, changes settings.

**Why is there a BSC?** Handovers between two cells of the same BSC are done there, and the MSC is not disturbed.

**HLR and VLR, the favourite question.** The **HLR** is the home file: one per network, permanent, with your number, your services and where you are now. When you enter a new MSC area, its **VLR** copies your file from the HLR. Each call then asks the near VLR, not the far HLR. When you leave, the copy is deleted.

**How authentication works.** The SIM and the AuC share a secret key $K_i$ that never goes over the air. The network sends a random number RAND. Both sides calculate an answer SRES with the algorithm A3. If the two answers are equal, you are real. From the same numbers A8 makes the key $K_c$ for encryption with A5. The three values (RAND, SRES, $K_c$) are the **triplet**.

**EIR** checks the device, not the person: white list is fine, black list is stolen, grey list is watched.
%%
!ar وظايف كل مربع في سطر. وأهم مقارنة: HLR دايم وواحد للشبكة، و VLR مؤقت وواحد لكل منطقة MSC.

**BTS, eight jobs:** channel coding with interleaving, ciphering, building the burst, modulation, power control, timing advance, frequency hopping, synchronisation.

**BSC, its jobs:** gives and takes radio channels, handover between its BTSs, power and timing advance, switches traffic between BTS and MSC, watches the links to the BTSs, measures the traffic.

**TRAU:** changes speech between 64 kb/s (the MSC is a normal telephone exchange) and 13 or 6.5 kb/s. Signalling passes without change.

**MSC, its jobs:** switching and routing, signalling with other MSCs, paging, call forwarding, handover between BSCs, charging, traffic measurement.

| | HLR | VLR |
|---|---|---|
| How many | one for the network | one for each MSC area |
| Data | **permanent** | **temporary** copy |
| Holds | IMSI, MSISDN, address of the current VLR and MSC, services, authentication data | TMSI, LAI, services, idle or busy |
| Why | the master file, routes incoming calls and SMS | quick answers near the user |

**AuC:** makes the triplets when the VLR asks, and sends them through the HLR.

**OMC, its jobs:** fault, configuration, software, security and performance management, statistics, charging. OMC-B looks after the BSS, OMC-S after the switching part.

@@ lec3.4
Three different things need a number: the **person** (SIM), the **device**, and the **place**.

- **IMSI**: the name of the SIM inside the network. 15 digits. Country, operator, subscriber. You never dial it.
- **MSISDN**: the number people dial. Country code, operator code, subscriber number.
- **TMSI**: a temporary name given by the VLR. It is sent over the air in place of the IMSI, so nobody can follow you.
- **IMEI**: the serial number of the device, 15 digits. `*#06#` shows it.
- **MSRN**: a temporary phone number used only to route one call to the exchange where you are.
- **LAI** and **CGI**: the place. LAI names a location area, CGI names one cell in it.

**Why two numbers, IMSI and MSISDN?** You can change your SIM and keep your phone number. Only the link between the two in the HLR changes.

**MCC or CC?** Both mean the country. MCC is for mobile networks (Egypt 602), CC is for telephone calls (Egypt 20).

**Location area.** The network does not know your exact cell while you do nothing. It knows a group of cells. When you enter a new group, the phone reports: **location update**. When a call comes, the network calls you in all cells of the group: **paging**. Large areas mean more paging, small areas mean more updates.
%%
!ar جوه الـ SIM: بيانات دايمة (IMSI و Ki) ومؤقتة (TMSI و LAI). لو غيرت LAI بنحدث الـ VLR، ولو غيرت منطقة الـ VLR بنحدث الـ HLR كمان.

**What is inside the SIM?**

| Kind | Data |
|---|---|
| permanent | IMSI, Ki, MSISDN |
| temporary | TMSI, LAI, CGI |
| services | language, phone book, service numbers |

**IMEI** = TAC (8, the type and maker) + SN (6) + CD (1). A phone with two SIMs has two IMEIs. The EIR can lock a stolen phone.

**The areas, with their codes**

| Area | Named by | Note |
|---|---|---|
| national | MCC, CC | one country |
| PLMN | MNC, NDC | one operator. NCC is a short code for the radio (inside BSIC) |
| MSC/VLR area | address in the HLR | a base station belongs to one MSC only |
| location area | **LAC**, LAI | typically about 30 cells. From one cell up to the whole MSC area |
| cell | **CI**, CGI | one BTS |

New LAI: update the **VLR**. New VLR area: update the **HLR** too.

@@ lec3.5
**Every call to a mobile answers two questions.** Where is he? (ask the HLR) Is he there now? (page the location area)

**Landline calls a mobile, in full**

1. The landline network sees the number and sends the call to the **GMSC**.
2. The GMSC asks the **HLR**: where is this MSISDN?
3. The HLR asks the **VLR** of that area, which gives a temporary number, the **MSRN**.
4. With the MSRN the GMSC connects the call to the right **MSC**.
5. The MSC asks its VLR for the location area and the TMSI.
6. All BSCs and BTSs of the area send a **paging** message (PCH).
7. The phone answers on **RACH** and gets a channel on **AGCH**.
8. Authentication and ciphering on **SDCCH**.
9. The phone rings, a **TCH** is given, and you talk.

**Mobile calls a mobile.** The first half is the outgoing call from A to its own MSC. Then MSC-A does the job of the GMSC: it asks the HLR, gets the MSRN and connects to MSC-B. The rest is the same.

**Mobile calls a landline.** No search is needed. The MSC checks that you are allowed to call and have credit, then sends the call out through the GMSC.
%%
!ar موبايل لموبايل 11 خطوة، وموبايل لأرضي 7 خطوات. الفرق إن الأرضي مش محتاج بحث.

**Mobile to mobile, eleven steps**

1. A dials. The request goes to the BTS.
2. BTS → BSC → MSC-A.
3. MSC-A looks at the number. B is not here, so it asks the **HLR**.
4. The HLR answers which VLR knows B.
5. That VLR gives the roaming number, the **MSRN**.
6. The call goes to MSC-B, which asks its VLR for the state of B.
7. **Paging** of B through the BSCs and BTSs.
8. B answers, and MSC-B sets up a traffic channel.
9. B rings, A hears the tone.
10. B picks up: they talk.
11. One hangs up, and the MSC releases the channels and writes the bill.

**Mobile to landline, seven steps**

1. MS → BTS.
2. BTS → BSC.
3. MSC checks authentication, balance and free resources.
4. MSC → GMSC.
5. GMSC → PSTN → local exchange.
6. The landline rings.
7. They talk, then everything is released.

@@ lec3.6
A slot is a lorry that leaves every 4.615 ms: the **physical channel**. What it carries today is the **logical channel**.

**Group 1, traffic (TCH).** Your speech. Full rate 13 kb/s. Half rate 6.5 kb/s puts two users in one slot.

**Group 2, broadcast (BCH).** Only down, for every phone in the cell. In the order a phone needs them after you switch it on: **FCCH** to tune the frequency, **SCH** to find the time and the identity of the cell (BSIC), **BCCH** to read the cell information (operator, neighbours, rules).

**Group 3, common control (CCCH).** To start a contact. **PCH**: the network looks for a phone. **RACH**: a phone asks for a channel. It is the only one that goes up, and two phones can collide on it. **AGCH**: the network answers with a channel.

**Group 4, dedicated control (DCCH).** For one phone. **SDCCH** before the call: authentication, number, SMS. **SACCH** during the call: slow reports and power commands. **FACCH** during the call: urgent, for handover. It takes the place of speech for a moment.

**Full and half, gross and net.** 13 kb/s is speech. After channel coding it is 22.8 kb/s, the gross rate.
%%
!ar الـ 13 kb/s صافي، وبعد الحماية بتبقى 22.8. والـ half rate بياخد الـ slot مرة آه ومرة لأ.

| Channel | Carries |
|---|---|
| **BCCH** | CGI, neighbour cells, frequency hopping, which codecs, DTX |
| **SCH** | timing, TDMA frame number, **BSIC** |
| **SDCCH** | authentication, start of ciphering, IMEI check, location update, SMS |
| **SACCH** | measurement report up, timing advance and power down |
| **FACCH** | handover, IMSI detach, release of the call |

| Speech | Net | Added protection | Gross |
|---|---|---|---|
| full rate | 13 | 9.8 | **22.8** kb/s |
| half rate | 6.5 | 4.9 | **11.4** kb/s |

Half rate uses the slot in every **second** frame, so two users share it.

Physical channels are the road. Logical channels are the vehicles on it.

@@ lec3.7
GSM gives 9.6 kb/s for data. Three steps made it faster without a new radio network:

**HSCSD.** Give one user several slots. It is still circuit switched: you keep the slots even when you read and do not load anything. Expensive.

**GPRS.** Use packets. Slots are given only when there is data, and up to 8 users can share them. It needs two new routers in the core: the **SGSN** (finds and serves the phone, like the MSC) and the **GGSN** (the door to the Internet, like the GMSC). The radio stays the same. Four coding schemes: a bad channel uses CS-1 with much protection, a good one CS-4 with none.

**EDGE.** Change the modulation to 8-PSK: 3 bits per symbol, three times as fast. The symbols are closer, so it needs a good signal. When the signal is weak it goes back to GMSK. Choosing the scheme after the channel is **link adaptation**.

**The calculation is always** number of slots × rate of one slot.
%%
!ar الـ CS-1 حماية كبيرة وسرعة قليلة، والـ CS-4 من غير حماية. و EDGE من MCS-5 بيستخدم 8-PSK.

| GPRS | Code rate | kb/s per slot |
|---|---|---|
| CS-1 | 1/2 | 9.05 |
| CS-2 | 2/3 | 13.4 |
| CS-3 | 3/4 | 15.6 |
| CS-4 | 1 | 21.4 |

| EDGE | Modulation | kb/s per slot |
|---|---|---|
| MCS-1, 2, 3, 4 | GMSK | 8.4, 11.2, 14.8, 17.6 |
| MCS-5, 6, 7, 8, 9 | 8-PSK | 22.4, 29.6, 44.8, 54.4, 59.2 |

**What must be added to the network?** HSCSD: only software. GPRS: two routers, SGSN (interface **Gb** to the BSC) and GGSN, and software. EDGE: new radio hardware and software.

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
