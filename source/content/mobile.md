=== lec1 | lectures | Chapter 1a | Wireless basics, cells and clusters | Chapter 1, slides 1 to 66, and the introduction
## The system in one line
!ar **النظام كله في سطر: مرسِل، وقناة، ومستقبِل**
### 1. The journey of your voice [[رحلة صوتك]]
Every wireless system is: **transmitter → channel → receiver**. [[أي نظام لاسلكي هو: **مرسِل (transmitter)**، وبعده **قناة (channel)**، وبعدها **مستقبِل (receiver)**.]]

Your voice cannot travel far by itself. So the phone prepares it in steps and sends a high-frequency wave. The receiver undoes every step in reverse order. [[صوتك لوحده مش بيوصل بعيد. فالموبايل بيجهزه بخطوات ويبعته على موجة عالية التردد. والمستقبِل يعكس كل خطوة بالترتيب العكسي.]]

!fig chain | Green blocks are essential. The others are optional. The receiver has the same blocks in reverse order.
!ar المربعات الخضرا أساسية والباقي اختياري. والمستقبِل فيه نفس المربعات بالعكس.

1. **Format**: the microphone makes an electrical signal, and it is turned into bits. [[**التنسيق (format):** المايك يعمل إشارة كهربية، وتتحول لـ bits.]]
2. **Source coding** removes what is not needed, so there are **fewer bits**. [[**تشفير المصدر (source coding):** يشيل الزيادة، فعدد الـ bits **يقل**.]]
3. **Encryption** hides the bits from other people. [[**التشفير السري (encryption):** يخبي الـ bits عن الناس.]]
4. **Channel coding** adds extra bits with a fixed rule. If noise flips a bit, the receiver finds and **corrects** it. [[**تشفير القناة (channel coding):** يزود bits بقاعدة ثابتة. لو الضوضاء قلبت bit، المستقبِل يلاقيه **ويصلحه**.]]
5. **Multiplexing** puts several users or streams on one link. [[**التجميع (multiplexing):** كذا مستخدم أو تيار على وصلة واحدة.]]
6. **Modulation** writes the bits on a high-frequency carrier wave. [[**التضمين (modulation):** يكتب الـ bits على موجة حاملة عالية التردد.]]
7. **Amplifier and antenna** send it. [[**المكبر والهوائي** يبعتوها.]]
### 2. Why modulate at all [[ليه التضمين أصلا]]
1. An antenna must be about a quarter of a wavelength long. At 1 kHz that is 75 km. At 900 MHz it is 8 cm. [[الهوائي لازم يبقى طوله حوالي ربع الطول الموجي. عند 1 kHz ده 75 km. وعند 900 MHz ده 8 سم.]]
2. Many users can sit beside each other on different carriers. [[ناس كتير تقدر تشتغل جنب بعض على حوامل مختلفة.]]
### 3. Digital modulation [[التضمين الرقمي]]
One **symbol** is one shape of the wave. With $M$ different shapes you send $\log_2M$ bits each time. [[**الرمز (symbol)** هو شكل واحد من الموجة. لو عندك $M$ شكل مختلف بتبعت $\log_2M$ bits في المرة.]]

| Type [[النوع]] | What changes [[إيه اللي بيتغير]] | Bits per symbol [[bits في الرمز]] |
|---|---|---|
| **ASK** amplitude shift keying [[إزاحة السعة]] | amplitude [[السعة]] | 1 |
| **FSK** frequency shift keying [[إزاحة التردد]] | frequency [[التردد]] | 1 |
| **BPSK** binary phase shift keying [[إزاحة الطور الثنائية]] | phase, 2 values [[الطور، قيمتين]] | 1 |
| **QPSK** quadrature phase shift keying [[إزاحة الطور الرباعية]] | phase, 4 values [[الطور، 4 قيم]] | 2 |
| **8-PSK** [[إزاحة الطور بـ 8 قيم]] | phase, 8 values [[الطور، 8 قيم]] | 3 |
| **16-QAM, 64-QAM** quadrature amplitude modulation [[تضمين السعة التعامدي]] | amplitude and phase [[السعة والطور]] | 4, 6 |

**Fast or safe?** More bits per symbol is faster, but the shapes are closer together, so noise confuses them more easily. Fast modulation needs a strong signal. [[**سرعة ولا أمان؟** bits أكتر في الرمز يعني أسرع، بس الأشكال بتبقى قريبة من بعض فالضوضاء تلخبطها. التضمين السريع محتاج إشارة قوية.]]

**QPSK phases in this course:** 11 is $\pi/4$, 01 is $3\pi/4$, 00 is $5\pi/4$, 10 is $7\pi/4$. QPSK sends twice the bits of BPSK in the same bandwidth, and its receiver is more complex. [[**زوايا QPSK في المادة:** 11 هي $\pi/4$، و 01 هي $3\pi/4$، و 00 هي $5\pi/4$، و 10 هي $7\pi/4$. الـ QPSK بيبعت ضعف bits الـ BPSK في نفس العرض، ومستقبِله أعقد.]]
### 4. Transmission modes [[أنواع الإرسال]]
| Mode [[النوع]] | Direction [[الاتجاه]] | Example [[مثال]] |
|---|---|---|
| **Simplex** [[اتجاه واحد]] | one way only [[اتجاه واحد بس]] | FM radio, TV, pager [[راديو وتلفزيون]] |
| **Half duplex** [[نصف مزدوج]] | two ways, **not at the same time** [[اتجاهين، **بس بالدور**]] | walkie-talkie [[جهاز لاسلكي]] |
| **Full duplex** [[مزدوج كامل]] | two ways at the same time. It takes **twice the bandwidth** [[اتجاهين مع بعض. بياخد **ضعف العرض**]] | mobile phone [[الموبايل]] |

**How?** Half duplex uses a **switch**. Full duplex uses a **duplexer**, with two frequencies (**FDD**) or two time slots that change very quickly (**TDD**). [[**إزاي؟** الـ half duplex بيستخدم **مفتاح (switch)**. والـ full duplex بيستخدم **duplexer**، بترددين (**FDD**) أو بفترتين زمن بيتبدلوا بسرعة (**TDD**).]]
### 5. Power units: the dB family [[وحدات القدرة: عيلة الـ dB]]
**Why dB?** Signals change by factors of millions. The logarithm turns these into small numbers, and turns multiplication into addition. [[**ليه dB؟** الإشارات بتتغير ملايين المرات. اللوغاريتم بيخلي الأرقام صغيرة، وبيحول الضرب لجمع.]]

::: sym
dB | Decibel: compares two powers. It has no unit | ديسيبل: مقارنة بين قدرتين. مالوش وحدة
dBm | Power compared with 1 mW | قدرة مقارنة بـ 1 mW
dBW | Power compared with 1 W | قدرة مقارنة بـ 1 W
dBi | Antenna gain compared with an isotropic antenna | كسب الهوائي مقارنة بالهوائي المثالي
dBd | Antenna gain compared with a dipole | كسب الهوائي مقارنة بالـ dipole (ثنائي القطب)
dBc | Power compared with the carrier | قدرة مقارنة بالحامل
$P_{in},\ P_{out}$ | Power before and after | القدرة قبل وبعد
:::
::: rule dB family
$$\text{dB}=10\log\frac{P_{out}}{P_{in}}\qquad P_{dBm}=10\log\frac{P}{1\text{ mW}}\qquad P_{dBW}=10\log\frac{P}{1\text{ W}}$$
$$P_{dBm}=P_{dBW}+30\qquad 0\text{ dBd}=2.14\text{ dBi}$$
To go back: ratio $=10^{dB/10}$ [[عشان ترجع للرقم العادي: النسبة $=10^{dB/10}$]]
:::
::: easy The dB without fear
Learn four numbers and you can do most conversions in your head. [[احفظ 4 أرقام وتعمل معظم التحويلات في دماغك.]]

| dB | times [[مرة]] |
|---|---|
| 0 | 1 |
| 3 | 2 |
| 7 | 5 |
| 10 | 10 |

Add dB when you multiply: 13 dB = 10 + 3, so $10\times2=20$ times. Minus means divide: −3 dB is half. [[الجمع في الـ dB هو ضرب في الأرقام العادية: 13 dB يعني 20 مرة. والسالب يعني قسمة: −3 dB يعني النص.]]
:::
| Power [[القدرة]] | 2.5 nW | 250 nW | 25 µW | 1 mW | 2.5 mW | 250 mW |
|---|---|---|---|---|---|---|
| dBm | −56 | −36 | −16 | 0 | +4 | +24 |
### 6. Words that can be asked as definitions [[كلمات ممكن تيجي تعريفات]]
::: sym
Information | What the user wants to send: voice, picture, data | المعلومات: اللي المستخدم عايز يبعته، صوت أو صورة أو بيانات
Signal | The electrical form of the information | الإشارة: الشكل الكهربي للمعلومات
Transducer | Changes one form of energy to another, like a microphone | محوّل الطاقة: بيحول شكل طاقة لشكل تاني، زي المايك
Modem | Modulator and demodulator, the "brain" | مودم: مضمّن وفاك تضمين، "المخ"
Antenna | A metal part that sends and receives electromagnetic waves | الهوائي: قطعة معدن بتبعت وتستقبل موجات كهرومغناطيسية
Channel | The path between transmitter and receiver | القناة: الطريق بين المرسِل والمستقبِل
Attenuation | The signal gets weaker with distance | التوهين: الإشارة بتضعف مع المسافة
Distortion | The shape of the signal changes, because the channel treats frequencies differently | التشوه: شكل الإشارة بيتغير، لأن القناة بتعامل كل تردد بطريقة
Repeater | Receives, amplifies and sends on | المكرر: يستقبل ويكبر ويبعت
Synchronisation | Transmitter and receiver work with the same timing | التزامن: المرسِل والمستقبِل شغالين بنفس التوقيت
:::
### 7. Wired or wireless [[سلكي ولا لاسلكي]]
| | Good [[الميزة]] | Bad [[العيب]] |
|---|---|---|
| **Wired** [[سلكي]] | secure, fast, little interference and attenuation [[آمن وسريع وتداخل وتوهين قليل]] | no mobility, many cables, hard to find the broken one [[مفيش حركة، وأسلاك كتير، وصعب تلاقي المقطوع]] |
| **Wireless** [[لاسلكي]] | mobility, bring your own device, easy to change by software [[حركة، وتستخدم جهازك، وسهل يتغير بالبرامج]] | easier to attack, slower through walls, more noise and interference [[أسهل في الاختراق، وأبطأ خلف الحيطان، وضوضاء وتداخل أكتر]] |

- **Wired channels:** parallel wires, twisted pair, coaxial cable, optical fibre. [[**قنوات سلكية:** أسلاك متوازية، وزوج مجدول، وكابل محوري، وألياف ضوئية.]]
- **Wireless channels:** ground wave, sky wave, space wave, satellite. [[**قنوات لاسلكية:** موجة أرضية، وسماوية، وفضائية، وقمر صناعي.]]
- **Wireless systems:** TV and radio, cordless phone, satellite, radar, mobile, GPS, WPAN (Bluetooth), WLAN (WiFi), WWAN (WiMAX). [[**أنظمة لاسلكية:** تلفزيون وراديو، وتليفون لاسلكي، وأقمار، ورادار، ومحمول، و GPS، و Bluetooth، و WiFi، و WiMAX.]]
### 8. Extra details of the slides [[تفاصيل زيادة من السلايدات]]
**The modulation formulas** [[**قوانين التضمين**]]

$$\text{ASK: }s_i=\sqrt{\tfrac{2E_i}T}\cos(\omega_0t+\phi)\qquad\text{BPSK: }s_i=\sqrt{\tfrac{2E_b}{T_b}}\cos(\omega_0t+\pi(i-1))$$

::: sym
$s_i$ | Signal number $i$ | الإشارة رقم $i$
$E_i,\ E_b$ | Energy of the symbol, energy of the bit | طاقة الرمز، وطاقة الـ bit
$T,\ T_b$ | Time of the symbol, time of the bit | زمن الرمز، وزمن الـ bit
$\omega_0$ | Angular frequency of the carrier. The letter is omega | التردد الزاوي للحامل. الحرف اسمه أوميجا
$\phi$ | Phase of the wave. The letter is phi | طور الموجة. الحرف اسمه فاي
:::
In FSK the frequency $\omega_i$ has $M$ different values. 8-QAM has 2 amplitudes and 4 phases. [[في FSK التردد $\omega_i$ له $M$ قيمة مختلفة. والـ 8-QAM له سعتين و 4 أطوار.]]

**Inside a phone radio (transceiver):** three stages, **RF, IF, baseband**. [[**جوه راديو الموبايل (transceiver):** 3 مراحل: **RF** تردد راديوي، و **IF** تردد متوسط، و **baseband** نطاق أساسي.]]

- **Receiver:** antenna → duplexer or switch → band-pass filter → low-noise amplifier (LNA) → mixer → IF filter → automatic gain control → demodulator and A/D → baseband. [[**المستقبِل بالترتيب:** هوائي، duplexer أو مفتاح، مرشح، مكبر قليل الضوضاء (LNA)، خلاط (mixer)، مرشح IF، تحكم تلقائي في الكسب، فك التضمين وتحويل لرقمي، baseband.]]
- **Transmitter:** baseband → D/A → modulator → up-converter → power amplifier → band-pass filter → antenna. [[**المرسِل بالترتيب:** baseband، تحويل لتناظري، مضمّن، رفع التردد، مكبر قدرة، مرشح، هوائي.]]

| Mode [[النوع]] | Good [[الميزة]] | Bad [[العيب]] |
|---|---|---|
| **Half duplex** [[نصف مزدوج]] | a switch loses less signal than a duplexer [[المفتاح بيضيع إشارة أقل]] | the receiver hears the strong signals of others [[المستقبِل بيسمع إشارات غيره القوية]] |
| **Full duplex** [[مزدوج كامل]] | both talk together, both directions are separated [[الاتنين يتكلموا مع بعض والاتجاهين مفصولين]] | needs twice the bandwidth [[محتاج ضعف العرض]] |

**Antenna words:** main lobe, minor lobes, half-power beamwidth (where the power falls 3 dB), first-null beamwidth. **EIRP** (effective isotropic radiated power) is the power an isotropic antenna would need to give the same signal. [[**كلمات الهوائي:** الفص الرئيسي (main lobe)، والفصوص الجانبية، وعرض شعاع نصف القدرة (القدرة تقل 3 dB)، وعرض أول صفر. و **EIRP** هي القدرة اللي الهوائي المثالي محتاجها عشان يدي نفس الإشارة.]]
!end
::: q Try it: power units
(a) 5 W in dBm and dBW (b) 46 dBm in W (c) A signal of 30 dBm loses 100 dB. Received power in dBm and in W? [[(أ) 5 W بالـ dBm والـ dBW. (ب) 46 dBm بالـ W. (ج) إشارة 30 dBm خسرت 100 dB، القدرة المستقبَلة كام؟]]
!hint 1 mW is 0 dBm and 1 W is 30 dBm. Losses in dB are subtracted.
!ar افتكر: 1 mW = 0 dBm و 1 W = 30 dBm. والفقد بالـ dB بيتطرح.
---
1. (a) $10\log\dfrac{5}{0.001}=\mathbf{37}$ dBm, and $10\log5=\mathbf7$ dBW. The difference is 30 ✓ [[مرة على 1 mW ومرة على 1 W. والفرق 30.]]
2. (b) $10^{46/10}=39811$ mW $=\mathbf{39.8}$ W [[ارجع من dBm لـ mW، وبعدين لـ W.]]
3. (c) $30-100=\mathbf{-70}$ dBm $=10^{-7}$ mW $=\mathbf{10^{-10}}$ W [[اطرح الفقد، وبعدين حوّل.]]
:::
::: mcq
Q: 20 W in dBm is... [[20 W بالـ dBm تساوي...]]
- 13
- 23
* 43
- 20
> $10\log20000$.
Q: A walkie-talkie is... [[الـ walkie-talkie نوعه...]]
- simplex [[اتجاه واحد]]
* half duplex [[نصف مزدوج]]
- full duplex [[مزدوج كامل]]
- FDD
> Two ways but one at a time. [[اتجاهين بس بالدور.]]
Q: 17 dB is a ratio of... [[17 dB نسبة قد إيه؟]]
- 17
* 50
- 34
- 170
> 10 + 7 dB is $10\times5$. [[10 + 7 يعني $10\times5$.]]
Q: Which block adds extra bits on purpose? [[أنهي مربع بيزود bits قاصد؟]]
- source coder [[مشفر المصدر]]
* channel coder [[مشفر القناة]]
- modulator [[المضمّن]]
- amplifier [[المكبر]]
> The extra bits correct errors. [[الـ bits الزيادة بتصلح الأخطاء.]]
Q: 16-QAM carries how many bits in one symbol? [[الـ 16-QAM بيشيل كام bit في الرمز؟]]
- 2
- 3
* 4
- 16
> $\log_216=4$.
:::

## Cells
!ar **الخلايا (cells)**
### 1. The problem and the idea [[المشكلة والفكرة]]
The frequencies are limited. With one strong tower for a whole city, each channel can be used by **one** person in the city. The first car phones worked like that: few users and a long waiting list. [[الترددات محدودة. مع برج واحد قوي للمدينة كلها، كل قناة يستخدمها شخص **واحد** في المدينة. تليفونات العربيات الأولى كانت كده: مستخدمين قليلين وقايمة انتظار طويلة.]]

**The idea:** use many weak towers. Each one covers a small area, the **cell**. Its signal dies after a few kilometres, so the same frequency can be used again in another cell further away. This is **frequency reuse**. [[**الفكرة:** أبراج كتير ضعيفة. كل برج يغطي مساحة صغيرة اسمها **خلية (cell)**. إشارته بتموت بعد كام كيلو، فنقدر نستخدم نفس التردد تاني في خلية بعيدة. ده اسمه **إعادة استخدام التردد (frequency reuse)**.]]

So there are more users **without more bandwidth**. [[يبقى مستخدمين أكتر **من غير عرض نطاق زيادة**.]]

::: easy Think of street lamps
One stadium lamp lights the city but nobody can use a second colour near it. Many small street lamps each light one street, so the same colour can be used again a few streets away. The lamp is the base station, the colour is the frequency. [[كشاف استاد واحد بينور المدينة، بس محدش يقدر يستخدم لون تاني جنبه. عواميد صغيرة كتير كل واحد ينور شارعه، فنفس اللون يتستخدم تاني بعد كام شارع. العمود هو البرج، واللون هو التردد.]]
:::
### 2. What is in a cell [[إيه اللي جوه الخلية]]
::: sym
BS | Base station: the tower, with a transmitter, a receiver and a control unit | المحطة الأساسية: البرج، فيه مرسِل ومستقبِل ووحدة تحكم
MS | Mobile station: the phone | المحطة المتنقلة: الموبايل
MTSO | Mobile telephone switching office: connects all the base stations | مكتب تحويل المحمول: بيوصل كل الأبراج ببعض
CAI | Common air interface: the standard between tower and phone | وصلة الهوا المشتركة: القاعدة بين البرج والموبايل
FVC | Forward voice channel: voice, tower to phone | قناة الصوت الأمامية: صوت من البرج للموبايل
RVC | Reverse voice channel: voice, phone to tower | قناة الصوت العكسية: صوت من الموبايل للبرج
FCC | Forward control channel: control, tower to phone | قناة التحكم الأمامية: تحكم من البرج للموبايل
RCC | Reverse control channel: control, phone to tower | قناة التحكم العكسية: تحكم من الموبايل للبرج
:::
**Forward** = downlink, from the tower to the phone. **Reverse** = uplink, from the phone to the tower. [[**Forward** يعني نازل، من البرج للموبايل. و **Reverse** يعني صاعد، من الموبايل للبرج.]]

Two phones never talk directly. Everything goes through the base station. [[موبايلين عمرهم ما بيكلموا بعض على طول. كل حاجة بتعدي على البرج.]]
### 3. Four sizes of cells [[أربع أحجام]]
| Cell [[الخلية]] | Diameter [[القطر]] | Where [[فين]] |
|---|---|---|
| **Macro** [[كبيرة]] | up to 20 km [[لحد 20 km]] | remote areas [[المناطق البعيدة]] |
| **Micro** [[صغيرة]] | 400 m to 2 km [[من 400 m لـ 2 km]] | shopping centres, airports [[المولات والمطارات]] |
| **Pico** [[أصغر]] | 4 to 200 m [[من 4 لـ 200 m]] | inside buildings [[جوه المباني]] |
| **Femto** [[الأصغر]] | up to 40 m [[لحد 40 m]] | inside rooms [[جوه الأوض]] |

::: rule Smaller cells give
**More** capacity, handoffs, complexity and interference. **Less** transmit power in the phone and the tower. [[**أكتر:** السعة، والـ handoff، والتعقيد، والتداخل. **أقل:** قدرة الإرسال في الموبايل والبرج.]]
:::
1. More cells fit in the city, so each frequency is used more often: more **capacity**. [[خلايا أكتر في المدينة، فكل تردد بيتكرر أكتر: **سعة** أكتر.]]
2. The phone crosses borders more often: more **handoffs**. [[الموبايل بيعدي حدود أكتر: **handoff** أكتر.]]
3. Cells with the same frequency are nearer: more **interference**. [[الخلايا اللي بنفس التردد أقرب: **تداخل** أكتر.]]
4. The tower is near: **less power**, and the battery lives longer. [[البرج قريب: **قدرة أقل**، والبطارية تعيش أكتر.]]
### 4. Why a hexagon [[ليه شكل سداسي]]
For planning we need a shape that fills the map with no gaps and no overlap. [[للتخطيط محتاجين شكل يملا الخريطة من غير فراغات ومن غير تداخل.]]

| Shape [[الشكل]] | Neighbours [[الجيران]] | Problem [[المشكلة]] |
|---|---|---|
| **Circle** [[دايرة]] | equal distances [[مسافات متساوية]] | gaps (dead zones) or overlap [[فراغات (مناطق ميتة) أو تداخل]] |
| **Square** [[مربع]] | 4 at $d$ and 4 at $1.41d$ [[4 على مسافة $d$ و 4 على $1.41d$]] | distances are not equal [[المسافات مش متساوية]] |
| **Hexagon** [[سداسي]] | **6 at the same $d$** [[**6 على نفس المسافة $d$**]] | none [[مفيش]] |

For the same radius the hexagon is also the nearest to a circle, so we need the **fewest cells**. [[ولنفس نصف القطر السداسي أقرب شكل للدايرة، فبنحتاج **أقل عدد خلايا**.]]

**Real cells are not hexagons.** The real shape is the **footprint**. It depends on the ground, the buildings and the place of the antenna. [[**الخلايا الحقيقية مش سداسية.** الشكل الحقيقي اسمه **footprint (البصمة)**. بيعتمد على الأرض والمباني ومكان الهوائي.]]
### 5. Where is the tower [[البرج فين]]
- **Center-excited:** in the middle, with an **omnidirectional** antenna (it sends in all directions). [[**في المركز (center-excited):** في النص، بهوائي **omnidirectional** (بيبعت في كل الاتجاهات).]]
- **Edge-excited:** on three of the six corners, with **sectored** antennas that look into the cell. [[**على الحافة (edge-excited):** على 3 من الـ 6 أركان، بهوائيات **قطاعية (sectored)** بتبص جوه الخلية.]]
!end
::: mcq
Q: Making the cells smaller gives... [[لما نصغر الخلايا...]]
- fewer handoffs [[الـ handoff يقل]]
* more capacity and more handoffs [[السعة والـ handoff يزيدوا]]
- more power in the mobile [[قدرة الموبايل تزيد]]
- less interference [[التداخل يقل]]
> The mobile crosses borders more often. [[الموبايل بيعدي حدود أكتر.]]
Q: Which cell is for one room? [[أنهي خلية لأوضة واحدة؟]]
- macro
- micro
- pico
* femto
> Up to 40 m. [[لحد 40 m.]]
Q: Edge-excited cells use... [[الخلايا edge-excited بتستخدم...]]
- omnidirectional antennas [[هوائيات بتبعت في كل الاتجاهات]]
* sectored antennas [[هوائيات قطاعية]]
- satellite dishes [[أطباق أقمار صناعية]]
- no antennas [[من غير هوائيات]]
> The base stations stand on three corners and look into the cell. [[الأبراج على 3 أركان وبتبص جوه الخلية.]]
:::

## Clusters and frequency reuse
!ar **المجموعات وإعادة استخدام التردد (هنا مسائل سؤال 1)**
### 1. The idea [[الفكرة]]
1. Take all the channels that the operator owns. [[خد كل القنوات اللي الشركة عندها.]]
2. Share them between $N$ neighbour cells, so that no two of them have the same channels. These $N$ cells are one **cluster**. [[قسمهم على $N$ خلية جنب بعض، ومفيش اتنين معاهم نفس القنوات. الـ $N$ خلية دول اسمهم **مجموعة (cluster)**.]]
3. Copy the cluster over the whole city. [[كرر المجموعة على المدينة كلها.]]

!fig cluster | A cluster of N = 7 repeated. Cells with the same letter use the same channels.
!ar مجموعة N = 7 متكررة. الخلايا اللي بنفس الحرف بتستخدم نفس القنوات.

Cells with the same letter are **co-channel cells**. [[الخلايا اللي بنفس الحرف اسمها **خلايا نفس القناة (co-channel cells)**.]]
### 2. Symbols of this part [[رموز الجزء ده]]
::: sym
$R$ | Cell radius: from the centre to a corner | نصف قطر الخلية: من المركز للركن | km
$d$ | Distance between the centres of two neighbour cells | المسافة بين مركزين خليتين جنب بعض | km
$D$ | Reuse distance: between the centres of two co-channel cells | مسافة إعادة الاستخدام: بين مركزين خليتين بنفس القنوات | km
$N$ | Cluster size: how many cells are in one cluster | حجم المجموعة: عدد الخلايا في المجموعة | cells
$i,\ j$ | Whole numbers: steps from a cell to its co-channel cell | أرقام صحيحة: خطوات من الخلية للخلية اللي بنفس القنوات | cells
$Q$ | Co-channel reuse ratio, $D/R$ | نسبة إعادة استخدام القناة | none
$1/N$ | Reuse factor: the share of the channels that one cell gets | معامل إعادة الاستخدام: نصيب الخلية من القنوات | none
$A_{cell}$ | Area of one cell | مساحة الخلية | km²
$A_{total}$ | Area of the whole city | مساحة المدينة كلها | km²
$S$ | All the channels of the operator | كل قنوات الشركة | channels
$K$ | Channels of one cell | قنوات الخلية الواحدة | channels
$M$ | Number of clusters in the city | عدد المجموعات في المدينة | clusters
$C$ | Capacity: all channels in the whole city, with the repeats | السعة: كل القنوات في المدينة كلها بالتكرار | channels
:::
### 3. The geometry [[الهندسة]]
::: rule Geometry (know all of these)
$$A_{cell}=\frac{3\sqrt3}2R^2=2.6R^2\qquad d=\sqrt3R\qquad N=i^2+ij+j^2$$
$$D=\sqrt{3N}\,R\qquad Q=\frac DR=\sqrt{3N}$$
Valid $N$: **1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28** [[القيم المسموحة لـ $N$.]]
:::
**Where they come from** [[**القوانين دي جاية منين**]]

1. Area: a hexagon is six triangles, so $6\times\tfrac12R^2\sin60°=2.6R^2$. [[المساحة: السداسي 6 مثلثات.]]
2. Valid $N$: clusters must fit together without gaps. That works only for $N=i^2+ij+j^2$. [[قيم $N$: المجموعات لازم تركب في بعض من غير فراغات. ده بيحصل بس مع $N=i^2+ij+j^2$.]]
3. Reuse distance, by the cosine rule with 120°: $D^2=d^2(i^2+ij+j^2)=3R^2N$, so $D=\sqrt{3N}R$. [[مسافة إعادة الاستخدام: من قاعدة جيب التمام بزاوية 120°.]]

| $i,j$ | 1,0 | 1,1 | 2,0 | 2,1 | 3,0 | 2,2 | 3,2 |
|---|---|---|---|---|---|---|---|
| $N$ | 1 | 3 | 4 | 7 | 9 | 12 | 19 |
| $Q$ | 1.73 | 3 | 3.46 | 4.58 | 5.2 | 6 | 7.55 |
### 4. Find the co-channel cell [[لاقي الخلية اللي بنفس القنوات]]
1. Start in your cell. Walk $i$ cells straight. [[ابدأ من خليتك. امشي $i$ خلايا على خط مستقيم.]]
2. Turn **60° counter-clockwise**. [[لف **60° عكس عقارب الساعة**.]]
3. Walk $j$ cells. You are in the nearest co-channel cell. [[امشي $j$ خلايا. انت دلوقتي في أقرب خلية بنفس القنوات.]]

There are six of them around you, all at the distance $D$. [[فيه 6 منهم حواليك، كلهم على مسافة $D$.]]

**To draw a cluster of 7 in the exam:** draw a flower, 1 cell in the middle and 6 around it, with the letters A to G. Copy the same flower beside it without gaps. Mark two cells with the same letter and the distance $D$ between them. [[**عشان ترسم مجموعة 7 في الامتحان:** ارسم وردة، خلية في النص و 6 حواليها، بالحروف من A لـ G. كرر نفس الوردة جنبها من غير فراغات. وحدد خليتين بنفس الحرف والمسافة $D$ بينهم.]]
### 5. The capacity [[السعة]]
::: rule Capacity
$$K=\frac SN\qquad M=\frac{A_{total}}{N A_{cell}}\qquad C=MS=MKN$$
Round $M$ **up** and the channels per cell **down**. [[قرب عدد المجموعات **لفوق**، والقنوات في الخلية **لتحت**.]]
:::
**Always solve in this order** [[**حل دايما بالترتيب ده**]]

1. Area of a cell: $2.6R^2$. [[مساحة الخلية.]]
2. Area of a cluster: $N\times A_{cell}$. [[مساحة المجموعة.]]
3. Number of clusters: $M$. [[عدد المجموعات.]]
4. Capacity: $C=MS$. [[السعة.]]

::: easy What the formulas say
$S$ is the box of all channels. A cluster opens the box **once** and shares it between its $N$ cells. If the city holds $M$ clusters, the box is used $M$ times. That is all of $C=MS$. [[$S$ هو صندوق كل القنوات. المجموعة بتفتح الصندوق **مرة** وتقسمه على $N$ خلية. لو المدينة فيها $M$ مجموعة، يبقى استخدمنا الصندوق $M$ مرة. وده كل معنى $C=MS$.]]
:::
### 6. Small N or large N [[N صغيرة ولا كبيرة]]
| Small N [[N صغيرة]] | Large N [[N كبيرة]] |
|---|---|
| more clusters, **more capacity** [[مجموعات أكتر و**سعة أكتر**]] | fewer clusters, less capacity [[مجموعات أقل وسعة أقل]] |
| small Q, **more interference** [[Q صغيرة و**تداخل أكتر**]] | large Q, **better quality** [[Q كبيرة و**جودة أحسن**]] |

The engineer takes the **smallest N that is still clean enough**. Chapter 1b shows how to calculate "clean enough". [[المهندس بياخد **أصغر N لسه نضيفة كفاية**. و Chapter 1b بيوريك تحسب "نضيفة كفاية" إزاي.]]

N = 1 was not possible in 2G because of the interference. 3G solves it with codes. GSM normally uses 7. [[N = 1 مكانتش تنفع في 2G بسبب التداخل. والـ 3G حلها بالأكواد. والـ GSM عادة بيستخدم 7.]]
### 7. Solved examples [[أمثلة محلولة]]
::: ex Which cluster sizes are possible? {Chapter 1, example 1}
Which of these can be a cluster size: 3, 8, 15, 21, 23, 30, 47? [[أنهي رقم من دول ينفع يبقى حجم مجموعة؟]]
---
1. The size must be $N=i^2+ij+j^2$ with whole numbers. [[لازم $N=i^2+ij+j^2$ بأرقام صحيحة.]]
2. Write the possible values: $(1,0)=1$, $(1,1)=3$, $(2,0)=4$, $(2,1)=7$, $(3,0)=9$, $(2,2)=12$, $(3,1)=13$, $(4,0)=16$, $(3,2)=19$, $(4,1)=21$, $(5,0)=25$, $(3,3)=27$, $(4,2)=28$, $(5,1)=31$, $(6,0)=36$, $(4,3)=37$, $(5,2)=39$, $(6,1)=43$, $(4,4)=48$. Stop here, because 48 is past 47. [[اكتب القيم الممكنة بالترتيب، واقف لما تعدي 47.]]
3. Look for the numbers of the question in this list. [[دور على أرقام السؤال في القايمة.]]
4. Only $\mathbf3$ ($i=1,j=1$) and $\mathbf{21}$ ($i=4,j=1$) are there. The others are not possible. [[بس 3 و 21 موجودين. الباقي مينفعش.]]
:::
::: ex Number of cells, reuse distance {Chapter 1, examples 2 and 3}
(a) 1000 km², R = 2 km: how many cells? (b) N = 19, R = 2 km: find D. Is there another shape? [[(أ) كام خلية؟ (ب) هات D. وهل فيه شكل تاني؟]]
---
1. (a) Cell: $A_{cell}=2.6R^2=2.6(4)=\mathbf{10.4}$ km² [[مساحة الخلية.]]
2. Cells: $\dfrac{1000}{10.4}=\mathbf{96}$. The slide writes 96. To cover everything you need 97. [[عدد الخلايا. السلايد كاتب 96، وعشان تغطي المدينة كلها محتاج 97.]]
3. (b) $D=\sqrt{3N}R=\sqrt{57}(2)=\mathbf{15.1}$ km [[مسافة إعادة الاستخدام.]]
4. Another shape: yes. Use $i=2,j=3$ instead of $i=3,j=2$, or turn clockwise. N is the same. [[أيوه فيه شكل تاني: اعكس $i$ و $j$، أو لف مع عقارب الساعة. و N زي ما هي.]]
:::
::: ex System capacity {Chapter 1, example 4}
1001 channels, N = 7, area 2100 km², cell 6 km². Find K, M and the capacity. [[هات قنوات الخلية، وعدد المجموعات، والسعة.]]
---
1. Channels of a cell: $K=\dfrac SN=\dfrac{1001}7=\mathbf{143}$ [[قنوات الخلية.]]
2. Cluster: $7(6)=42$ km² [[مساحة المجموعة.]]
3. Clusters: $M=\dfrac{2100}{42}=\mathbf{50}$ [[عدد المجموعات.]]
4. Capacity: $C=MS=50(1001)=\mathbf{50\,050}$ channels [[السعة.]]
:::
::: ex With control channels and time slots {Chapter 1, examples 5 and 6}
(a) 30 MHz, N = 12, simplex channel 25 kHz, 10 control channels per cell, R = 5 km, 8 users per channel. Find D and the calls in a cell. (b) 12.5 MHz, duplex 30 kHz, 20 control channels in the system, N = 9, cell 8 km², area 3600 km². Find R, D, the cells and the calls in a cell. [[(أ) هات D والمكالمات في الخلية. (ب) هات R و D وعدد الخلايا والمكالمات في الخلية.]]
---
**(a)**

1. $D=\sqrt{3(12)}R=6(5)=\mathbf{30}$ km [[مسافة إعادة الاستخدام.]]
2. Duplex channel: $2(25)=50$ kHz, $S=\dfrac{30\,000}{50}=600$ channels [[القناة المزدوجة ضعف الـ simplex. وبعدين كل القنوات.]]
3. Per cell: $\dfrac{600}{12}=50$ [[نصيب الخلية.]]
4. 10 of them are control channels **in each cell**: $50-10=\mathbf{40}$ for traffic [[منهم 10 تحكم **في كل خلية**، يبقى 40 للكلام.]]
5. Calls at one time: $40(8)=\mathbf{320}$ [[كل قناة فيها 8 مستخدمين.]]

**(b)**

1. $S=\dfrac{12\,500}{30}=416$ duplex channels [[كل القنوات، وقرب لتحت.]]
2. 20 control channels **in the system**: $416-20=396$, per cell $\dfrac{396}9=\mathbf{44}$ [[اطرح الـ 20 تحكم **من النظام كله** الأول، وبعدين اقسم.]]
3. Radius from the area: $R=\sqrt{\dfrac8{2.6}}=1.75$ km [[نصف القطر من المساحة.]]
4. $D=\sqrt{27}(1.75)=\mathbf{9.1}$ km (the slide writes 9) [[مسافة إعادة الاستخدام. السلايد كاتب 9.]]
5. Cells: $\dfrac{3600}8=\mathbf{450}$ [[عدد الخلايا.]]
6. Calls in a cell: $44(8)=\mathbf{352}$ [[المكالمات في الخلية.]]
:::
::: watch Two traps
- **Simplex or duplex?** "Simplex channel 25 kHz" for a two-way call needs **2 × 25 kHz**. If the band is given for the uplink only, use one direction. [[**simplex ولا duplex؟** قناة simplex بـ 25 kHz لمكالمة اتجاهين محتاجة **2 × 25 kHz**. لو النطاق معطى للصاعد بس، استخدم اتجاه واحد.]]
- **Control channels per cell or in the system?** Per cell: subtract after you divide by N. In the system: subtract before. [[**قنوات التحكم في الخلية ولا في النظام؟** في الخلية: اطرح بعد القسمة على N. في النظام: اطرح قبلها.]]
:::
!end
!app cells
!app hunt
::: q Try it: geometry of a cluster
$i=3$, $j=1$, $R=1.5$ km. Find N, the cell area, the cluster area, Q and D. [[هات N ومساحة الخلية ومساحة المجموعة و Q و D.]]
!hint Put the numbers into the formulas in order: N, cell, cluster, Q, D.
!ar عوض في القوانين بالترتيب: N، خلية، مجموعة، Q، D.
---
1. $N=9+3+1=\mathbf{13}$ [[حجم المجموعة من $i^2+ij+j^2$.]]
2. $A_{cell}=2.6(1.5)^2=\mathbf{5.85}$ km² [[مساحة الخلية.]]
3. Cluster: $13(5.85)=\mathbf{76.05}$ km² [[مساحة المجموعة.]]
4. $Q=\sqrt{3(13)}=\mathbf{6.24}$ [[نسبة إعادة الاستخدام.]]
5. $D=QR=6.24(1.5)=\mathbf{9.37}$ km [[مسافة إعادة الاستخدام.]]
:::
!do reuse
!do city
::: mcq
Q: N = 4, R = 3 km. D is... [[N = 4 و R = 3 km. الـ D تساوي...]]
- 6 km
* 10.4 km
- 12 km
- 36 km
> $3\sqrt{12}=10.39$.
Q: Which value can be a cluster size? [[أنهي قيمة تنفع حجم مجموعة؟]]
- 5
- 8
- 14
* 12
> $i=j=2$ gives 12. [[$i=j=2$ بتدي 12.]]
Q: Reducing N with the same cell size gives... [[لو قللنا N وحجم الخلية زي ما هو...]]
* more capacity and more interference [[سعة أكتر وتداخل أكتر]]
- more capacity and less interference [[سعة أكتر وتداخل أقل]]
- less capacity and less interference [[سعة أقل وتداخل أقل]]
- no change [[مفيش تغيير]]
> More clusters, but the co-channel cells are nearer. [[مجموعات أكتر، بس خلايا نفس القناة أقرب.]]
:::

## Channel assignment
!ar **توزيع القنوات (channel assignment): مين ياخد أنهي قناة**
### 1. The question [[السؤال]]
Each cell has a set of channels. Who decides which call gets which channel? The purpose is always more capacity and less interference. [[كل خلية ليها قنوات. مين بيقرر أنهي مكالمة تاخد أنهي قناة؟ والهدف دايما سعة أكتر وتداخل أقل.]]

::: sym
FCA | Fixed channel assignment | توزيع ثابت للقنوات
DCA | Dynamic channel assignment | توزيع ديناميكي للقنوات
HCA | Hybrid channel assignment | توزيع مختلط (هجين) للقنوات
MSC | Mobile switching centre: the exchange that controls the cells | مركز تحويل المحمول: السنترال اللي بيتحكم في الخلايا
RSSI | Received signal strength indicator: how strong the signal is | مؤشر قوة الإشارة المستقبَلة
:::
### 2. Fixed assignment [[التوزيع الثابت]]
Each cell owns its channels for ever. [[كل خلية ليها قنواتها على طول.]]

1. A user calls. Is there a free channel in the cell? [[مستخدم اتصل. فيه قناة فاضية في الخلية؟]]
2. **Yes:** serve the call. [[**أيوه:** المكالمة تشتغل.]]
3. **No:** try to **borrow** a channel from a neighbour. The MSC allows it only if it does not disturb other calls. [[**لأ:** حاول **تستلف** قناة من الجيران. الـ MSC يوافق بس لو مش هتشوش على مكالمات تانية.]]
4. Not possible: the call is **blocked**, even when other cells are empty. [[مفيش سلف: المكالمة **تترفض**، حتى لو خلايا تانية فاضية.]]
### 3. Dynamic assignment [[التوزيع الديناميكي]]
No cell owns anything. For each call the cell asks the MSC, and the MSC chooses a channel. So channels go where the people are, for example a stadium on match day. [[مفيش خلية ليها حاجة. مع كل مكالمة الخلية تسأل الـ MSC وهو يختار قناة. فالقنوات تروح مكان الناس، زي الاستاد يوم الماتش.]]

**What the MSC must know all the time:** channel occupancy, traffic distribution, and the signal strength (RSSI). [[**اللي الـ MSC لازم يعرفه طول الوقت:** القنوات المشغولة، وتوزيع الزحمة، وقوة الإشارة (RSSI).]]

**What it looks at:** how likely is a blocked call later, and is the same frequency used inside the minimum reuse distance? [[**بيبص على إيه:** احتمال رفض مكالمة بعد كده، وهل نفس التردد مستخدم جوه أقل مسافة إعادة استخدام؟]]
### 4. Hybrid assignment [[التوزيع المختلط]]
Most channels are fixed and the rest are shared. The fixed set is used first. [[معظم القنوات ثابتة والباقي مشترك. والثابت بيتستخدم الأول.]]
### 5. Compare the three [[قارن بين التلاتة]]
| Strategy [[الطريقة]] | Good [[الميزة]] | Bad [[العيب]] |
|---|---|---|
| **Fixed (FCA)** [[ثابت]] | simple, little processing [[بسيط وحسابات قليلة]] | call blocked when all are busy [[المكالمة تترفض لو الكل مشغول]] |
| **Dynamic (DCA)** [[ديناميكي]] | better use, less blocking [[استخدام أحسن ورفض أقل]] | heavy load on the MSC [[حمل كبير على الـ MSC]] |
| **Hybrid (HCA)** [[مختلط]] | works well in heavy traffic [[كويس في الزحمة]] | more complex [[أعقد]] |

**If the exam asks to compare,** use three lines: who owns the channels, blocking, and load on the MSC. [[**لو الامتحان طلب مقارنة** اكتب 3 سطور: مين صاحب القنوات، والرفض، والحمل على الـ MSC.]]

::: easy Parking places
Fixed: every flat has its own parking place, even when the owner is away. Dynamic: a guard gives a free place to every car that comes. Hybrid: some places are owned, the rest are given by the guard. [[الثابت: كل شقة ليها مكان محجوز حتى لو صاحبها مسافر. الديناميكي: سايس بيدي مكان فاضي لكل عربية تيجي. المختلط: شوية محجوز والباقي مع السايس.]]
:::
!end
::: mcq
Q: Borrowing a channel from the next cell belongs to... [[استلاف قناة من الخلية اللي جنبك تابع لـ...]]
* fixed assignment [[التوزيع الثابت]]
- dynamic assignment [[التوزيع الديناميكي]]
- power control [[التحكم في القدرة]]
- cell splitting [[تقسيم الخلايا]]
> The MSC controls the loan. [[الـ MSC بيتحكم في السلف.]]
Q: The main cost of dynamic assignment is... [[التمن الأساسي للتوزيع الديناميكي...]]
- more blocked calls [[مكالمات مرفوضة أكتر]]
* more work for the MSC [[شغل أكتر على الـ MSC]]
- larger cells [[خلايا أكبر]]
- a lower frequency [[تردد أقل]]
> It collects occupancy, traffic and RSSI all the time. [[بيجمع القنوات المشغولة والزحمة و RSSI طول الوقت.]]
Q: Hybrid assignment uses first... [[التوزيع المختلط بيستخدم الأول...]]
* the fixed set [[المجموعة الثابتة]]
- the dynamic set [[المجموعة الديناميكية]]
- the control channels [[قنوات التحكم]]
- the neighbour's channels [[قنوات الجيران]]
> Then the dynamic set when the fixed one is full. [[وبعدين الديناميكية لما الثابتة تتملي.]]
:::

=== lec1b | lectures | Chapter 1b | Interference, handoff, capacity and trunking | Chapter 1, slides 67 to 117
## Three kinds of interference
!ar **الأنواع التلاتة للتداخل (interference)**
### 1. What interference is [[يعني إيه تداخل]]
Interference is a signal from another user that enters your receiver together with your own signal. [[التداخل (interference) هو إشارة مستخدم تاني بتدخل جهاز الاستقبال بتاعك مع إشارتك.]]

Noise is different. It comes from nature and from the electronics, so sending with more power beats it. Interference comes from other users, and they can raise their power too. [[الضوضاء (noise) حاجة تانية: بتيجي من الطبيعة ومن الدوائر الإلكترونية، فلو بعت بقدرة أعلى تغلبها. أما التداخل فجاي من ناس تانية، وهما كمان يقدروا يزودوا القدرة.]]

Interference is the main limit of a cellular system. It is worse in cities, because there are many towers and many phones. [[التداخل هو أكبر حاجة بتحد من سعة شبكة المحمول. وبيزيد في المدن لأن الأبراج والموبايلات كتير.]]

**What the user notices** [[**المستخدم بيلاحظ إيه**]]

- On voice channels: cross talk, you hear another call. [[على قنوات الصوت: cross talk، يعني تسمع مكالمة حد تاني.]]
- On control channels: missed calls and blocked calls. [[على قنوات التحكم (control channels): مكالمات فايتة ومكالمات مرفوضة.]]
### 2. The three kinds and their cures [[الأنواع التلاتة وعلاج كل نوع]]
| Kind [[النوع]] | Cause [[السبب]] | Cure [[العلاج]] |
|---|---|---|
| **Near-far** [[القريب والبعيد]] | a near phone covers a far phone in the same cell [[موبايل قريب من البرج بيغطي على موبايل بعيد في نفس الخلية]] | **power control** [[التحكم في القدرة]] |
| **Adjacent channel** [[القناة المجاورة]] | the next frequency leaks in, because filters are not perfect [[التردد اللي جنبك بيتسرب عليك لأن الفلاتر مش مثالية]] | better filters, and keep the channels of one cell far apart [[فلاتر أحسن، ونباعد بين ترددات الخلية الواحدة]] |
| **Co-channel** [[نفس القناة]] | another cell uses exactly your frequency [[خلية تانية بتستخدم نفس ترددك بالظبط]] | **distance**, which means a larger N [[المسافة، يعني N أكبر]] |

1. **Near-far.** Two phones send to one tower. The near one arrives thousands of times stronger and covers the far one. With power control the tower tells each phone to send just enough, so all phones arrive equally strong. [[**القريب والبعيد:** موبايلين بيبعتوا لنفس البرج. القريب إشارته بتوصل أقوى آلاف المرات فبتغطي على البعيد. مع الـ power control البرج بيقول لكل موبايل يبعت على قد الحاجة بس، فكلهم يوصلوا بنفس القوة.]]
2. **Adjacent channel.** The signal beside you on the frequency axis passes partly through your filter. So two neighbour channels are never given to the same cell. [[**القناة المجاورة:** الإشارة اللي جنبك على محور التردد جزء منها بيعدي من الفلتر بتاعك. عشان كده مبنديش قناتين جنب بعض لنفس الخلية.]]
3. **Co-channel.** A filter cannot help, because the frequency is the same. More power does not help, because the other cell would do the same. Only distance helps. [[**نفس القناة:** الفلتر مش هينفع لأن التردد واحد. وزيادة القدرة مش هتنفع لأن الخلية التانية هتعمل زيك. المسافة بس هي الحل.]]

The rest of this part is about co-channel interference, because that is the one you calculate. [[باقي الجزء ده عن تداخل نفس القناة (co-channel)، لأنه هو اللي بييجي عليه مسائل.]]
### 3. Symbols of this part [[رموز الجزء ده]]
::: sym
$S$ | Power of your own signal | قدرة إشارتك انت | W
$I$ | Power of all the interference together | قدرة التداخل كله مع بعض | W
$S/I$ | Signal to interference ratio | نسبة الإشارة إلى التداخل | ratio or dB
$R$ | Cell radius | نصف قطر الخلية | km
$D$ | Reuse distance: from one cell to the next cell with the same frequency | مسافة إعادة الاستخدام: من الخلية لأقرب خلية بنفس التردد | km
$Q=D/R$ | Co-channel reuse ratio | نسبة إعادة استخدام القناة | none
$N$ | Cluster size: how many cells are in one cluster | حجم المجموعة (cluster): عدد الخلايا فيها | cells
$n$ | Path loss exponent: how fast the signal dies. 2 in open space, about 4 in a city | أُس فقد المسار: الإشارة بتموت بسرعة قد إيه. 2 في المكان المفتوح، وحوالي 4 في المدينة | none
$n_0$ | Number of interfering cells in the first ring | عدد الخلايا المتداخلة في أول حلقة | cells
$P_r(d)$ | Received power at the distance $d$ | القدرة المستقبَلة على مسافة $d$ | W
$d_0$ | Reference distance: a near point where the power is known | المسافة المرجعية: نقطة قريبة القدرة عندها معروفة | m or km
$P_0$ | Received power at $d_0$ | القدرة المستقبَلة عند $d_0$ | W
$\propto$ | is proportional to | يتناسب مع | 
:::
### 4. The S/I law, step by step [[قانون S/I خطوة بخطوة]]
!fig tier | Your cell is in the middle. The six grey cells use the same frequency: this is the first ring.
!ar خليتك في النص. الست خلايا الرمادي بيستخدموا نفس التردد، ودي أول حلقة (first tier).

1. Power falls with distance: $P_r(d)=P_0\left(\dfrac d{d_0}\right)^{-n}$ [[القدرة بتقل مع المسافة، بالقانون ده.]]
2. You stand at the edge of your cell, the worst place. Your tower is at the distance $R$, so $S\propto R^{-n}$. [[انت واقف على حافة الخلية، أسوأ مكان. برجك على مسافة $R$، يبقى $S\propto R^{-n}$.]]
3. A tower with the same frequency is at about the distance $D$, so one interferer gives $D^{-n}$. [[أي برج بنفس التردد على مسافة $D$ تقريبا، فالمتداخل الواحد بيدي $D^{-n}$.]]
4. There are $n_0$ of them, so $I\propto n_0D^{-n}$. [[عددهم $n_0$، يبقى $I\propto n_0D^{-n}$.]]
5. Divide. All towers send the same power, so $P_0$ and $d_0$ cancel: $\dfrac SI=\dfrac{R^{-n}}{n_0D^{-n}}=\dfrac{(D/R)^n}{n_0}$ [[اقسم. كل الأبراج بتبعت بنفس القدرة، فـ $P_0$ و $d_0$ بيروحوا.]]
6. From Chapter 1a, $D/R=\sqrt{3N}$. Put it in: $\dfrac SI=\dfrac{(\sqrt{3N})^n}{n_0}$ [[من Chapter 1a عندنا $D/R=\sqrt{3N}$. عوض بيها.]]

Only the cluster size $N$ and the environment $n$ are left. The transmit power is gone, and that is why raising it does not help. [[فاضل بس حجم المجموعة $N$ والبيئة $n$. قدرة الإرسال اختفت من القانون، وعشان كده زيادتها مش بتحل حاجة.]]

::: rule Signal to interference ratio
$$\frac SI=\frac{(D/R)^n}{n_0}=\frac{(\sqrt{3N})^n}{n_0}\qquad N\ge\frac13\left(n_0\frac SI\right)^{2/n}$$
In both formulas S/I is a **ratio**, not dB. [[في القانونين S/I **نسبة عادية (ratio)** مش dB.]]

$n_0=6$ with normal round antennas, $2$ with 120° sectors, $1$ with 60° sectors. [[$n_0=6$ مع الهوائي العادي اللي بيبعت في كل الاتجاهات، و $2$ مع قطاعات 120°، و $1$ مع قطاعات 60°.]]
:::
::: easy Where the 6 comes from
Your signal travels only $R$. Each interferer travels $D$, which is longer. So you win by $(D/R)^n$ against one of them. But six of them are against you, so divide by 6. [[إشارتك بتمشي $R$ بس، وكل متداخل بيمشي $D$ وهي أطول. فإنت أقوى من الواحد فيهم بـ $(D/R)^n$ مرة. بس هما ستة عليك، فاقسم على 6.]]

The cells of the second ring are so far away that we ignore them. [[خلايا الحلقة التانية بعيدة جدا فبنهملها.]]
:::
### 5. From dB to the cluster size N [[من الـ dB لحجم المجموعة N]]
1. Change dB to a ratio: $\dfrac SI=10^{dB/10}$ [[حوّل الـ dB لنسبة عادية.]]
2. Put it in the formula and find $N$. [[عوض في القانون وهات $N$.]]
3. Take the **next valid** size: 1, 3, 4, 7, 9, 12, 13, 16, 19, 21. [[خد **أول حجم مسموح بعد الناتج** من الأرقام دي.]]

AMPS (1G) needs 18 dB. GSM (2G) needs about 12 dB. [[نظام AMPS (الجيل الأول) محتاج 18 dB، و GSM (الجيل التاني) محتاج حوالي 12 dB.]]

::: ex Smallest N {Chapter 1, example 7 and Quiz 1}
$n=4$, six interferers. AMPS needs 18 dB, GSM needs 12 dB. Find N for each. [[$n=4$ وعندنا ست متداخلين. AMPS محتاج 18 dB و GSM محتاج 12 dB. هات N لكل واحد.]]
---
1. AMPS ratio: $10^{18/10}=10^{1.8}=63.1$ [[نسبة AMPS بعد التحويل من dB.]]
2. With $n=4$: $63.1=\dfrac{(\sqrt{3N})^4}6=\dfrac{9N^2}6$ [[مع $n=4$ الجذر أُس 4 بيبقى $9N^2$.]]
3. $N=\sqrt{\dfrac{6(63.1)}9}=6.49$, next valid size $\mathbf{N=7}$ [[الناتج 6.49، وأول حجم مسموح بعده 7.]]
4. GSM ratio: $10^{12/10}=10^{1.2}=15.85$ [[نسبة GSM.]]
5. $N=\sqrt{\dfrac{6(15.85)}9}=3.25$, next valid size $\mathbf{N=4}$ [[الناتج 3.25، وأول حجم مسموح بعده 4.]]
:::
::: ex Check the candidates {Chapter 1, example 8}
15 dB is needed. (a) $n=4$ (b) $n=3$. Choose N from 3, 7, 12, 13. [[محتاجين 15 dB. مرة $n=4$ ومرة $n=3$. اختار N من 3 و 7 و 12 و 13.]]
---
1. (a) $n=4$, try N = 7: $Q=\sqrt{3(7)}=4.583$, $\dfrac SI=\dfrac{4.583^4}6=73.5=\mathbf{18.66}$ dB [[جرب N = 7 مع $n=4$.]]
2. This is above 15 dB, and N = 3 gives only 11.3 dB. So $\mathbf{N=7}$ [[أكبر من 15 dB، و N = 3 بتدي 11.3 dB بس. يبقى N = 7.]]
3. (b) $n=3$, try N = 7: $\dfrac{4.583^3}6=16.04=\mathbf{12.05}$ dB, too low [[مع $n=3$ جرب N = 7: قليل، مش كفاية.]]
4. Try N = 12: $Q=\sqrt{36}=6$, $\dfrac{6^3}6=36=\mathbf{15.56}$ dB, enough. So $\mathbf{N=12}$ [[جرب N = 12: كفاية، يبقى N = 12.]]
5. A smaller $n$ means the interference dies more slowly, so the cells must be further apart. [[$n$ أصغر يعني التداخل بيموت أبطأ، فلازم الخلايا تبعد عن بعض أكتر.]]
:::
### 6. The smallest cell radius [[أصغر نصف قطر للخلية]]
Here the signal and the interferer do not have the same exponent, so the short formula does not work. You calculate the two received powers and subtract them. [[هنا الإشارة والتداخل مش ليهم نفس الأُس، فالقانون القصير مينفعش. احسب القدرتين المستقبَلتين واطرحهم.]]

::: sym
$P_t$ | Transmitted power | القدرة المرسَلة | W
$G_b$ | Gain of the base station antenna | كسب هوائي المحطة (البرج) | dBi
$G_m$ | Gain of the mobile antenna | كسب هوائي الموبايل | dBi
$f$ | Frequency | التردد | Hz
$\lambda=c/f$ | Wavelength. $c=3\times10^8$ m/s is the speed of light | الطول الموجي. $c$ هي سرعة الضوء | m
$n_1$ | Path loss exponent in your own cell | أُس فقد المسار جوه خليتك | none
$n_2$ | Path loss exponent from the interferer to you | أُس فقد المسار من الخلية المتداخلة لحد عندك | none
$D-R$ | Distance from the interferer to you, when you stand at the edge nearest to it | المسافة من البرج المتداخل لحد عندك، وانت على أقرب حافة ليه | km
:::
::: ex Minimum cell radius {Chapter 1, example 9}
N = 7, 890 MHz, $P_t=10$ W, $G_b=6$ dBi, $G_m=3$ dBi, $n_1=2.5$, $n_2=4$, $S/I\ge26$ dB, one interferer, $d_0=1$ km. Find the smallest $R$. [[متداخل واحد بس، و $S/I$ لازم يبقى 26 dB على الأقل. هات أصغر $R$.]]
---
1. Gains as ratios: 6 dBi is 4, 3 dBi is 2. $\lambda=\dfrac{3\times10^8}{890\times10^6}=0.337$ m [[حوّل الكسب لنسبة: 6 dBi يعني 4، و 3 dBi يعني 2. وبعدين الطول الموجي.]]
2. Power at 1 km: $P_0=\dfrac{P_tG_bG_m\lambda^2}{(4\pi)^2d_0^2}=\dfrac{10(4)(2)(0.337)^2}{(4\pi)^2(1000)^2}=5.76\times10^{-8}$ W $=-42.4$ dBm [[القدرة المستقبَلة على مسافة 1 km.]]
3. Your signal at the edge: $S=-42.4-25\log R$ [[إشارتك عند الحافة. الـ 25 هي $10n_1$.]]
4. Distance of the interferer: $D-R=\sqrt{21}R-R=3.6R$ [[مسافة المتداخل. $\sqrt{21}$ جاية من $\sqrt{3N}$ و N = 7.]]
5. Interference: $I=-42.4-40\log(3.6R)=-42.4-22.25-40\log R$ [[قدرة التداخل. الـ 40 هي $10n_2$.]]
6. Subtract: $S-I=22.25+15\log R=26$ [[اطرح. الـ $-42.4$ بيروح من الاتنين.]]
7. $R=10^{3.75/15}=\mathbf{1.78}$ km (the slide writes 1.65) [[يبقى أصغر نصف قطر 1.78 km. السلايد كاتب 1.65.]]

$P_0$ cancels, so you only need $n_1$, $n_2$ and $D-R$. [[$P_0$ بيروح، فإنت محتاج بس $n_1$ و $n_2$ و $D-R$.]]
:::
!end
::: q Try it: smallest N
16 dB is needed, $n=3.8$, six interferers. Find N. [[محتاجين 16 dB، و $n=3.8$، وست متداخلين. هات N.]]
!hint Ratio first, times 6, then the power 2/n, then divide by 3.
!ar حول الـ dB لنسبة، اضرب في 6، ارفع للأس $2/n$، واقسم على 3.
---
1. Ratio: $10^{1.6}=39.81$ [[حوّل الـ dB لنسبة.]]
2. $(3N)^{3.8/2}=6(39.81)=238.9$ [[اضرب في 6.]]
3. $3N=238.9^{1/1.9}=17.85$, so $N\ge5.95$ [[ارفع للأس $1/1.9$ وبعدين اقسم على 3.]]
4. Next valid size: $\mathbf{N=7}$ [[أول حجم مسموح بعد 5.95.]]
5. Check: $10\log\dfrac{21^{1.9}}{6}=\mathbf{17.3}$ dB, more than 16 ✓ [[اتأكد: 17.3 dB أكبر من 16.]]
:::
!do minN
!do minR
::: mcq
Q: Co-channel interference is reduced by... [[تداخل نفس القناة بيقل لما...]]
- raising the power of all cells [[نزود قدرة كل الخلايا]]
* increasing the reuse distance [[نزود مسافة إعادة الاستخدام]]
- a sharper filter [[نجيب فلتر أدق]]
- shorter calls [[نقصر المكالمات]]
> Raising power raises the interference too. [[لو زودت القدرة التداخل كمان هيزيد.]]
Q: Power control is the cure for... [[التحكم في القدرة (power control) علاج لـ...]]
* the near-far effect [[تأثير القريب والبعيد]]
- co-channel interference [[تداخل نفس القناة]]
- shadowing [[الظل (shadowing)]]
- blocking [[رفض المكالمات]]
> The near mobile is told to speak quietly. [[الموبايل القريب بيتقال له يبعت بقدرة أقل.]]
Q: 20 dB as a ratio is... [[20 dB كنسبة عادية تساوي...]]
- 20
- 2
* 100
- 1000
> $10^{20/10}$.
Q: The formula gives $N\ge7.8$. You choose... [[القانون طلع $N\ge7.8$. تختار...]]
- 7
- 8
* 9
- 12
> 8 is not a valid size. The next one is 9. [[8 مش حجم مسموح. اللي بعده 9.]]
:::

## Handoff
!ar **نقل المكالمة من خلية لخلية (handoff أو handover)**
### 1. What a handoff is [[يعني إيه handoff]]
You talk while you move. Your signal gets weak at the edge of the cell, so the network moves the call to a free channel in the next cell. This is a **handoff**, also called handover. [[انت بتتكلم وانت ماشي. الإشارة بتضعف عند حافة الخلية، فالشبكة تنقل المكالمة لقناة فاضية في الخلية اللي بعدها. ده اسمه **handoff** أو handover، يعني نقل المكالمة.]]

The words you need: [[الكلمات اللي هتحتاجها:]]

::: sym
BS or BTS | Base station, in full: base transceiver station. It is the tower of one cell | المحطة الأساسية: برج الخلية | 
BSC | Base station controller: controls a group of towers | متحكم المحطات: بيتحكم في مجموعة أبراج | 
BSS | Base station subsystem: one BSC with its towers | نظام المحطات: الـ BSC ومعاه الأبراج بتاعته | 
MSC | Mobile switching centre: controls the whole network and connects the calls | مركز تحويل المحمول (السنترال): بيدير الشبكة ويوصل المكالمات | 
:::
### 2. How it happens, in order [[بيحصل إزاي بالترتيب]]
1. The phone and the tower measure the signal all the time. [[الموبايل والبرج بيقيسوا الإشارة طول الوقت.]]
2. The signal falls. The network watches it for a while, because it can be only a short fade. It makes sure that you are really moving away. [[الإشارة تقل. الشبكة تراقبها شوية، لأنها ممكن تكون ضعفت لحظة بس (fading). وتتأكد إنك فعلا بتبعد.]]
3. The signal reaches the handoff level. The MSC looks for a better cell and reserves a free channel there. [[الإشارة توصل لمستوى النقل. الـ MSC يدور على خلية أحسن ويحجز فيها قناة فاضية.]]
4. The phone is told to change to the new channel. [[الموبايل يجيله أمر يتحول للقناة الجديدة.]]
5. All this takes a few seconds. If the signal reaches the minimum level first, the call is lost. [[كل ده بياخد كام ثانية. لو الإشارة وصلت لأقل مستوى قبل ما النقل يخلص، المكالمة تقطع.]]

**Proper handoff:** the change finishes above the minimum level. **Improper handoff:** the level falls below the minimum before the new channel is ready, so the call ends. [[**نقل سليم (proper):** النقل يخلص والإشارة لسه فوق أقل مستوى. **نقل غير سليم (improper):** الإشارة تنزل تحت أقل مستوى قبل ما القناة الجديدة تجهز، فالمكالمة تنتهي.]]

Handoffs get priority, because a dropped call annoys people more than a call that never started. The network keeps some channels only for handoffs (guard channels), or lets handoff requests wait in a queue. [[الـ handoff له أولوية، لأن المكالمة اللي بتقطع بتضايق الناس أكتر من مكالمة مبدأتش. فالشبكة بتسيب قنوات للـ handoff بس (guard channels، قنوات محجوزة)، أو بتخلي طلبات النقل تستنى في طابور.]]
### 3. Hard or soft [[نقل صلب ولا ناعم]]
| Hard handoff [[النقل الصلب]] | Soft handoff [[النقل الناعم]] |
|---|---|
| **break before make** [[يقطع القديم وبعدين يوصل الجديد]] | **make before break** [[يوصل الجديد وبعدين يقطع القديم]] |
| one tower at a time, a very short cut [[برج واحد في المرة، وفيه قطع قصير جدا]] | two or more towers at the same time, no cut [[برجين أو أكتر في نفس الوقت، ومفيش قطع]] |
| the next cell uses another frequency [[الخلية الجديدة على تردد تاني]] | all cells use the same frequency [[كل الخلايا على نفس التردد]] |
| GSM (2G) | CDMA, UMTS (3G) |
### 4. Soft handoff step by step [[النقل الناعم خطوة بخطوة]]
::: sym
T_ADD | Add threshold: a tower above it is added | حد الإضافة: البرج اللي يعدي فوقه ينضم | dB
T_DROP | Drop threshold: a tower below it may leave | حد الإسقاط: البرج اللي ينزل تحته ممكن يخرج | dB
T_TDROP | Drop timer: how long the network waits before the tower leaves | مؤقت الإسقاط: الشبكة تستنى قد إيه قبل ما تخرج البرج | s
Active set | The list of towers that the phone talks to at the same time | المجموعة النشطة: الأبراج اللي الموبايل بيكلمها في نفس الوقت | 
:::
!fig softho | The numbers in the picture are the steps below.
!ar الأرقام في الرسمة هي نفس أرقام الخطوات اللي تحت.

1. BS2 rises above T_ADD, so it joins the active set. The phone talks to both towers. [[إشارة BS2 تعدي فوق T_ADD فتدخل المجموعة النشطة. الموبايل بيكلم البرجين.]]
2. BS1 falls below T_DROP, so the timer T_TDROP starts. [[إشارة BS1 تنزل تحت T_DROP فيبدأ المؤقت T_TDROP.]]
3. If BS1 rises above T_DROP again before the timer ends, the timer is cancelled and BS1 stays. [[لو BS1 رجعت فوق T_DROP قبل ما المؤقت يخلص، المؤقت يتلغي و BS1 تفضل.]]
4. If the timer ends, BS1 leaves the active set. Only BS2 is left. [[لو المؤقت خلص، BS1 تخرج من المجموعة النشطة ويفضل BS2 بس.]]
### 5. Four types by the network level [[أربع أنواع حسب مستوى الشبكة]]
!fig hotypes | The higher the level, the more equipment must help.
!ar كل ما المستوى يعلى، أجهزة أكتر لازم تشارك في النقل.
| Type [[النوع]] | From and to [[من فين لفين]] | Who does it [[مين بينفذه]] |
|---|---|---|
| **Intra-cell** [[جوه نفس الخلية]] | another frequency in the **same cell**, because of interference on the old one [[تردد تاني في **نفس الخلية** بسبب تداخل على القديم]] | BSC |
| **Intra-BSS** [[جوه نفس الـ BSC]] | another cell of the **same BSC** [[خلية تانية على **نفس الـ BSC**]] | BSC |
| **Inter-BSS** [[بين اتنين BSC]] | a cell of **another BSC**, same MSC [[خلية على **BSC تاني** ونفس الـ MSC]] | MSC |
| **Inter-MSC** [[بين اتنين MSC]] | a cell of **another MSC** [[خلية على **MSC تاني**]] | both MSCs together [[الاتنين MSC مع بعض]] |

**Intra** means inside, **inter** means between. [[كلمة **intra** يعني جوه، و **inter** يعني بين.]]
### 6. Symbols of the calculation [[رموز المسألة]]
::: sym
$P_{HO}$ | Handoff level: the handoff starts here | مستوى بداية النقل | dBm
$P_{min}$ | Minimum level: below it the call is lost | أقل مستوى: تحته المكالمة تقطع | dBm
$\Delta P$ | Handoff margin, the safety space. $\Delta$ (delta) means difference | هامش النقل، مساحة الأمان. $\Delta$ (دلتا) يعني فرق | dB
$P_r(d)$ | Received power at the distance $d$ | القدرة المستقبَلة على مسافة $d$ | dBm
$P_0$ | Received power at the reference distance $d_0$ | القدرة المستقبَلة عند المسافة المرجعية $d_0$ | dBm
$d_0$ | Reference distance, usually 1 m | المسافة المرجعية، غالبا 1 m | m
$n$ | Path loss exponent | أُس فقد المسار | none
$d_{HO}$ | Distance from the tower where the handoff starts | المسافة من البرج اللي النقل بيبدأ عندها | m
$d_{max}$ | Largest distance: the call is lost here | أكبر مسافة: المكالمة بتقطع عندها | m
$\Delta d$ | Distance between the two points | المسافة بين النقطتين | m
$v$ | Speed of the phone | سرعة الموبايل | m/s
$\Delta t$ | Time the network has for the handoff | الوقت المتاح للشبكة عشان تنقل | s
:::
### 7. The margin and the time [[الهامش والوقت]]
!fig handoff | The margin ΔP gives the MSC the time Δt to finish before the signal is lost.
!ar الهامش ΔP بيدي الـ MSC وقت Δt يخلص فيه النقل قبل ما الإشارة تضيع.

1. The margin is the space between the two levels: $\Delta P=P_{HO}-P_{min}$ [[الهامش هو الفرق بين المستويين.]]
2. The received power falls with distance: $P_r(d)=P_0-10n\log\dfrac d{d_0}$ [[القدرة المستقبَلة بتقل مع المسافة.]]
3. Turn it around to get the distance of any level: $d=d_0\,10^{(P_0-P_r)/10n}$ [[اعكس القانون عشان تجيب المسافة لأي مستوى.]]
4. Use it twice: $P_{HO}$ gives $d_{HO}$, and $P_{min}$ gives $d_{max}$. [[استخدمه مرتين: $P_{HO}$ يدي $d_{HO}$، و $P_{min}$ يدي $d_{max}$.]]
5. Time is distance over speed: $\Delta t=\dfrac{d_{max}-d_{HO}}v$ [[الوقت = المسافة ÷ السرعة.]]

| Margin ΔP [[الهامش]] | What happens [[اللي بيحصل]] |
|---|---|
| **too large** [[أكبر من اللازم]] | the handoff starts too early: useless handoffs and load on the MSC [[النقل يبدأ بدري قوي: عمليات نقل ملهاش لازمة وحمل زيادة على الـ MSC]] |
| **too small** [[أصغر من اللازم]] | not enough time, the call drops [[الوقت مش كفاية والمكالمة تقطع]] |

A faster phone has less time, so it needs a **larger** margin. [[الموبايل الأسرع وقته أقل، فمحتاج هامش **أكبر**.]]

::: rule Handoff numbers
$$\Delta P=P_{HO}-P_{min}\qquad d=d_0\,10^{(P_0-P_r)/10n}\qquad\Delta t=\frac{d_{max}-d_{HO}}v$$
The speed must be in m/s: divide km/h by 3.6. [[السرعة لازم تبقى m/s: اقسم km/h على 3.6.]]
:::
::: easy Two doors in a corridor
You walk away from the tower. At the first door ($P_{HO}$) the network starts to find you a new cell. At the second door ($P_{min}$) your call dies. The time between the doors is all the time the network has. [[انت ماشي في طرقة وبتبعد عن البرج. عند الباب الأول ($P_{HO}$) الشبكة تبدأ تدور لك على خلية جديدة. عند الباب التاني ($P_{min}$) المكالمة تقطع. الوقت بين البابين هو كل الوقت اللي مع الشبكة.]]

A larger margin puts the doors further apart. Walking faster gives less time. [[هامش أكبر يعني البابين أبعد عن بعض. ومشي أسرع يعني وقت أقل.]]
:::
### 8. Solved example [[مثال محلول]]
::: ex Handoff time {Chapter 1, example 10}
$P_0=0$ dBm at $d_0=1$ m, $n=2.5$, $P_{min}=-88$ dBm, $P_{HO}=-80$ dBm, speed 80 km/h. How long does the MSC have? At 10 m/s, should the margin change? [[الـ MSC معاه وقت قد إيه؟ ولو السرعة بقت 10 m/s، الهامش يتغير ولا لأ؟]]
---
1. Where the call is lost: $-88=0-25\log d_{max}$, so $d_{max}=10^{88/25}=\mathbf{3311}$ m [[المسافة اللي المكالمة بتقطع عندها. الـ 25 هي $10n$.]]
2. Where the handoff starts: $-80=0-25\log d_{HO}$, so $d_{HO}=10^{80/25}=\mathbf{1585}$ m [[المسافة اللي النقل بيبدأ عندها.]]
3. Distance between them: $\Delta d=3311-1585=1726$ m [[المسافة بين النقطتين.]]
4. Speed: $v=\dfrac{80}{3.6}=22.2$ m/s [[حوّل السرعة لـ m/s.]]
5. Time: $\Delta t=\dfrac{1726}{22.2}=\mathbf{77.7}$ s [[الوقت = المسافة ÷ السرعة.]]
6. At 10 m/s the phone covers a shorter distance in the same time, so the margin can **decrease**. [[مع 10 m/s الموبايل بيمشي مسافة أقل في نفس الوقت، فالهامش ممكن **يقل**.]]
:::
!end
!app handoff
::: q Try it: handoff time
$P_0=2$ dBm at 1 m, $n=2.8$, $P_{HO}=-82$, $P_{min}=-88$ dBm, 90 km/h. How long does the MSC have? [[الـ MSC معاه وقت قد إيه؟]]
!hint The same idea as midterm question 5: two distances and a speed in m/s.
!ar نفس فكرة سؤال 5 في الميدتيرم: مسافتين، وسرعة بالـ m/s.
---
1. Handoff point: $28\log d=2+82=84$, $d_{HO}=10^3=\mathbf{1000}$ m [[نقطة بداية النقل. الـ 28 هي $10n$.]]
2. Limit: $28\log d=2+88=90$, $d_{max}=10^{3.214}=\mathbf{1637.9}$ m [[النقطة اللي المكالمة بتقطع عندها.]]
3. Difference: $637.9$ m [[الفرق بين المسافتين.]]
4. Speed: $90/3.6=25$ m/s [[السرعة بالـ m/s.]]
5. $\Delta t=637.9/25=\mathbf{25.5}$ s [[الوقت = المسافة ÷ السرعة.]]
:::
!do hand
!do margin
::: mcq
Q: Soft handoff is... [[النقل الناعم (soft handoff) هو...]]
- break before make [[يقطع القديم قبل ما يوصل الجديد]]
* make before break [[يوصل الجديد قبل ما يقطع القديم]]
- only in GSM [[في GSM بس]]
- without a base station [[من غير برج]]
> The new link is ready before the old one is cut. [[الوصلة الجديدة بتبقى جاهزة قبل ما القديمة تتقطع.]]
Q: The margin ΔP is too small. The result is... [[الهامش ΔP أصغر من اللازم. النتيجة...]]
* dropped calls [[مكالمات بتقطع]]
- too many handoffs [[عمليات نقل كتير زيادة]]
- a longer battery life [[البطارية تعيش أكتر]]
- a bigger cell [[خلية أكبر]]
> The MSC has no time to finish. [[الـ MSC مش بيلحق يخلص النقل.]]
Q: 72 km/h is... [[72 km/h تساوي...]]
- 72 m/s
* 20 m/s
- 7.2 m/s
- 259 m/s
> Divide by 3.6. [[اقسم على 3.6.]]
Q: The user drives faster and the MSC needs the same time. ΔP must... [[المستخدم بقى أسرع والـ MSC محتاج نفس الوقت. الـ ΔP لازم...]]
* increase [[يزيد]]
- decrease [[يقل]]
- stay the same [[يفضل زي ما هو]]
- become zero [[يبقى صفر]]
> In the same time the car goes further. [[في نفس الوقت العربية بتمشي مسافة أكبر.]]
Q: A call moves to a cell of another BSC under the same MSC. This handoff is... [[مكالمة اتنقلت لخلية على BSC تاني ونفس الـ MSC. النوع ده...]]
- intra-cell [[جوه نفس الخلية]]
- intra-BSS [[جوه نفس الـ BSC]]
* inter-BSS [[بين اتنين BSC]]
- inter-MSC [[بين اتنين MSC]]
> The two cells have different BSCs, so the MSC must help. [[الخليتين على اتنين BSC مختلفين، فلازم الـ MSC يساعد.]]
Q: In soft handoff a new base station joins the active set when its signal is... [[في النقل الناعم البرج الجديد يدخل المجموعة النشطة لما إشارته تبقى...]]
- below T_DROP [[تحت T_DROP]]
* above T_ADD [[فوق T_ADD]]
- equal to the noise [[قد الضوضاء]]
- above the old base station by 20 dB [[أعلى من البرج القديم بـ 20 dB]]
> T_DROP with its timer is for leaving the set. [[T_DROP والمؤقت بتاعه للخروج من المجموعة.]]
Q: The signal of BS1 rises above T_DROP again before the timer ends. What happens? [[إشارة BS1 رجعت فوق T_DROP قبل ما المؤقت يخلص. يحصل إيه؟]]
- BS1 is removed [[BS1 تخرج]]
* the timer is cancelled and BS1 stays [[المؤقت يتلغي و BS1 تفضل]]
- the call drops [[المكالمة تقطع]]
- BS2 is removed [[BS2 تخرج]]
> It was only a short fade. [[كان ضعف لحظي (fading) وخلاص.]]
:::

## More capacity
!ar **زيادة السعة (capacity): نخدم ناس أكتر بنفس الترددات**
### 1. The problem and the tools [[المشكلة والحلول]]
The city grows, but the operator gets no new frequencies. So he changes the cells. [[المدينة بتكبر، بس الشركة مش بتاخد ترددات جديدة. فبتغير شكل الخلايا.]]

1. **Cell splitting** makes the cells smaller. [[**تقسيم الخلايا (cell splitting):** نصغر الخلايا.]]
2. **Sectoring** gives each tower directional antennas. [[**التقسيم لقطاعات (sectoring):** هوائيات موجهة على كل برج.]]
3. **Microcell zone** lets the channel follow the phone inside the cell. [[**مناطق داخل الخلية (microcell zone):** القناة تمشي مع الموبايل جوه الخلية.]]

**Trunking efficiency** appears below. It means: one big group of channels serves more people than the same channels in small separate groups. Part 4 shows it with numbers. [[تحت هتقابل كلمة **trunking efficiency**، يعني كفاءة المشاركة: مجموعة قنوات كبيرة واحدة بتخدم ناس أكتر من نفس القنوات لو اتقسمت مجموعات صغيرة. Part 4 بيوضحها بالأرقام.]]
### 2. Symbols of this part [[رموز الجزء ده]]
::: sym
$R$ | Cell radius | نصف قطر الخلية | km
$D$ | Reuse distance | مسافة إعادة الاستخدام | km
$D/R$ | Reuse ratio. It decides the S/I | نسبة إعادة الاستخدام، وهي اللي بتحدد S/I | none
$N$ | Cluster size | حجم المجموعة (cluster) | cells
$R_1,\ R_2$ | Radius before and after splitting | نصف القطر قبل التقسيم وبعده | km
$P_{t1},\ P_{t2}$ | Transmitted power before and after splitting | القدرة المرسَلة قبل التقسيم وبعده | W
$n$ | Path loss exponent | أُس فقد المسار | none
$n_0$ | Number of interferers: 6, 2 or 1 | عدد الخلايا المتداخلة: 6 أو 2 أو 1 | cells
SNR | Signal to noise ratio | نسبة الإشارة إلى الضوضاء | ratio or dB
:::
### 3. Cell splitting [[تقسيم الخلايا]]
A busy cell is replaced by smaller cells. Each has its own tower, with a lower antenna and less power. [[الخلية الزحمة نبدلها بخلايا أصغر. كل واحدة ليها برج خاص بيها، بهوائي أوطى وقدرة أقل.]]

1. Half the radius gives a quarter of the area. So about **4 times** as many cells fit in the same place, and the capacity is about 4 times higher. [[لما نصف القطر يبقى النص، المساحة تبقى الربع. فحوالي **4 أضعاف** الخلايا تدخل في نفس المكان، والسعة تبقى حوالي 4 أضعاف.]]
2. $D$ gets smaller together with $R$. So **$D/R$ stays constant**, and S/I does not change. [[$D$ بتصغر مع $R$. يبقى **$D/R$ ثابتة**، و S/I مش بيتغير.]]
3. The edge must still receive the same power, so the tower sends less: $P_{t2}=P_{t1}\left(\dfrac{R_2}{R_1}\right)^n$ [[حافة الخلية لازم توصلها نفس القدرة، فالبرج يبعت أقل بالقانون ده.]]
4. With $n=4$ and half the radius: $\left(\dfrac12\right)^4=\dfrac1{16}$, which is 12 dB less. [[مع $n=4$ ونصف القطر بقى النص: القدرة تبقى $\dfrac1{16}$، يعني أقل بـ 12 dB.]]

**Not all cells split on one day.** During the change the channels are in two groups: one for the small cells (slow users) and one for the large cells (fast users). At the start the small group has few channels. At the end the large group has none. [[**الخلايا مش بتتقسم كلها في يوم واحد.** وقت التغيير القنوات بتبقى مجموعتين: واحدة للخلايا الصغيرة (المستخدم البطيء) وواحدة للخلايا الكبيرة (المستخدم السريع). في الأول مجموعة الصغيرة فيها قنوات قليلة، وفي الآخر مجموعة الكبيرة متبقاش فيها حاجة.]]

**Price:** more towers, more handoffs, and the channel assignment is complicated. [[**التمن:** أبراج أكتر، وعمليات نقل أكتر، وتوزيع القنوات بيبقى معقد.]]
### 4. Sectoring [[التقسيم لقطاعات]]
The cell keeps its size. The round antenna is replaced by three directional antennas of 120°, or six of 60°. [[الخلية بتفضل بنفس الحجم. الهوائي اللي بيبعت في كل الاتجاهات بنبدله بـ 3 هوائيات موجهة كل واحد 120°، أو 6 كل واحد 60°.]]

!fig sector | The phone is in the yellow sector. Only the two red cells point their antenna at it.
!ar الموبايل في القطاع الأصفر. الخليتين الحمر بس هما اللي هوائيهم موجه ناحيته.

1. With 120° only **2** of the 6 interferers remain. With 60° only **1**. [[مع 120° بيفضل **2** بس من الـ 6 متداخلين. ومع 60° بيفضل **1**.]]
2. So S/I becomes $6/2=3$ times better, which is 4.8 dB. [[يبقى S/I يتحسن 3 مرات، يعني 4.8 dB.]]
3. With a better S/I the operator can use a **smaller N**. Each cell then gets more channels, and that is the extra capacity. [[لما S/I يتحسن الشركة تقدر تستخدم **N أصغر**. فكل خلية تاخد قنوات أكتر، وهي دي زيادة السعة.]]

**Good:** less interference without changing the transmitted power. [[**الميزة:** تداخل أقل من غير ما نغير القدرة المرسَلة.]]

**Price:** more antennas, more handoffs, more load on switching, and **less trunking efficiency**, because the channels of the cell are divided between the sectors. [[**التمن:** هوائيات أكتر، وعمليات نقل أكتر، وحمل أكتر على التحويل، و**كفاءة مشاركة أقل** لأن قنوات الخلية بتتقسم على القطاعات.]]
### 5. Microcell zone [[مناطق داخل الخلية]]
1. Three zone sites stand at the edge of the cell. They share **one** base station, joined by coaxial cable, fibre or microwave. [[3 مواقع عند حافة الخلية، وليهم محطة **واحدة** مشتركة، متوصلين بيها بكابل محوري أو ألياف ضوئية أو microwave.]]
2. The zone with the strongest signal serves the phone. The channel is active **only in that zone**. [[المنطقة صاحبة أقوى إشارة هي اللي تخدم الموبايل. والقناة شغالة **في المنطقة دي بس**.]]
3. When the phone moves to another zone, the base station switches the **same channel** to that zone. So the MSC does no handoff. [[لما الموبايل يروح لمنطقة تانية، المحطة تنقل **نفس القناة** للمنطقة دي. فالـ MSC مش بيعمل handoff.]]

**Good:** less co-channel interference, no loss of trunking efficiency, low power. It is used on highways, in city corridors and in places that are hard to reach. [[**الميزة:** تداخل أقل، ومن غير ما نخسر كفاءة المشاركة، وقدرة قليلة. بيتستخدم على الطرق السريعة وممرات المدن والأماكن الصعبة.]]
### 6. Umbrella cell [[الخلية المظلة]]
One large cell lies above many small ones. Fast cars use the large cell, so they need few handoffs. People who walk use the small cells, and that gives high capacity. [[خلية كبيرة فوق خلايا صغيرة كتير. العربيات السريعة تستخدم الكبيرة فتحتاج handoff قليل. والناس اللي ماشية تستخدم الصغيرة، وده بيدي سعة عالية.]]

The antennas stand in the same place, with different heights and power levels. [[الهوائيات في نفس المكان، بس بارتفاعات وقدرات مختلفة.]]
### 7. Repeater or relay [[مكرر ولا مرحّل]]
| | Repeater [[المكرر]] | Relay, LTE type 1 [[المرحّل]] |
|---|---|---|
| **What it does** [[بيعمل إيه]] | amplifies everything and sends it again [[بيكبر كل حاجة ويبعتها تاني]] | decodes, corrects the errors, encodes again, then sends [[بيفك الشفرة، ويصلح الأخطاء، ويشفر تاني، وبعدين يبعت]] |
| **Noise** [[الضوضاء]] | is amplified too [[بتكبر هي كمان]] | is removed [[بتتشال]] |
| **SNR** | not better [[مش بيتحسن]] | better [[بيتحسن]] |
| **Used in** [[مكانه]] | buildings, valleys, tunnels [[المباني والوديان والأنفاق]] | the edge of the cell [[حافة الخلية]] |

A repeater is a loudspeaker: it repeats the noise too. A relay is a person who listens, understands and speaks again. [[الـ repeater زي مكبر الصوت: بيعلي الصوت والدوشة مع بعض. والـ relay زي واحد سمع وفهم وقال الكلام تاني بنفسه.]]

A repeater extends the **coverage**. It adds **no capacity**. It works in both directions and on the whole band. A distributed antenna system (**DAS**) spreads the signal inside a building, and it also helps coverage only. [[الـ repeater بيزود **التغطية** ومش بيزود **السعة**. بيشتغل في الاتجاهين وعلى النطاق كله. ونظام الهوائيات الموزعة (**DAS**) بينشر الإشارة جوه المبنى، وهو كمان للتغطية بس.]]

**Steps of the relay:** RF down-conversion → demodulate and decode → encode and modulate → up-conversion → power amplifier. It works in half or full duplex, on the same carrier (inband) or another one (outband). [[**خطوات الـ relay:** ينزل التردد، يفك التضمين والشفرة، يشفر ويضمّن تاني، يرفع التردد، وبعدين مكبر القدرة. بيشتغل half أو full duplex، وعلى نفس الحامل (inband) أو حامل تاني (outband).]]
### 8. Compare them in one table [[قارن بينهم في جدول واحد]]
| Method [[الطريقة]] | What changes, what stays [[إيه بيتغير وإيه بيفضل]] | Price [[التمن]] |
|---|---|---|
| **Cell splitting** [[تقسيم الخلايا]] | $R$ and $D$ get smaller. $D/R$ and the trunking efficiency stay. [[$R$ و $D$ يصغروا. $D/R$ وكفاءة المشاركة زي ما هم.]] | more towers and handoffs [[أبراج وعمليات نقل أكتر]] |
| **Sectoring** [[القطاعات]] | less interference, so $N$ gets smaller. $R$ stays. [[تداخل أقل، فـ $N$ تصغر. $R$ زي ما هو.]] | less trunking efficiency, more antennas and handoffs [[كفاءة مشاركة أقل، وهوائيات ونقل أكتر]] |
| **Microcell zone** [[مناطق داخل الخلية]] | less interference. The channel and the trunking efficiency stay. [[تداخل أقل. القناة وكفاءة المشاركة زي ما هم.]] | three sites for each cell [[3 مواقع لكل خلية]] |

::: easy The one line to remember
Splitting makes $R$ smaller and keeps $D/R$. Sectoring keeps $R$ and lowers the interference, so $N$ can be smaller. [[الـ splitting بيصغر $R$ ويسيب $D/R$ زي ما هي. الـ sectoring بيسيب $R$ زي ما هو ويقلل التداخل، فنقدر نصغر $N$.]]
:::
!end
::: q Try it: what does sectoring gain?
N = 4, $n=4$. S/I with an omnidirectional antenna and with 120° sectors? [[احسب S/I مع هوائي بيبعت في كل الاتجاهات (omnidirectional)، ومع قطاعات 120°.]]
!hint The same formula twice: divide by 6 once and by 2 once.
!ar نفس القانون مرتين: مرة نقسم على 6 ومرة على 2.
---
1. $(\sqrt{3N})^n=(\sqrt{12})^4=144$ [[البسط واحد في الحالتين.]]
2. Omnidirectional: $144/6=24=\mathbf{13.8}$ dB [[الهوائي العادي: اقسم على 6.]]
3. 120° sectors: $144/2=72=\mathbf{18.6}$ dB [[قطاعات 120°: اقسم على 2.]]
4. Now N = 4 passes the 18 dB of AMPS, which needed N = 7 before. [[دلوقتي N = 4 تكفي الـ 18 dB بتاعة AMPS، وكانت محتاجة N = 7 قبل كده.]]
:::
!do sir
::: mcq
Q: In cell splitting, the ratio D/R... [[في تقسيم الخلايا، النسبة D/R...]]
* stays constant [[بتفضل ثابتة]]
- doubles [[بتبقى الضعف]]
- halves [[بتبقى النص]]
- becomes 1 [[بتبقى 1]]
> The geometry is only scaled. [[الرسمة كلها صغرت بنفس النسبة.]]
Q: A repeater... [[الـ repeater (المكرر)...]]
- adds capacity [[بيزود السعة]]
- improves SNR [[بيحسن SNR]]
* extends coverage but amplifies the noise too [[بيزود التغطية بس بيكبر الضوضاء كمان]]
- decodes and corrects errors [[بيفك الشفرة ويصلح الأخطاء]]
> The relay is the one that decodes. [[اللي بيفك الشفرة هو الـ relay.]]
Q: 120° sectoring leaves how many of the six interferers? [[قطاعات 120° بتسيب كام من الست متداخلين؟]]
- 6
- 3
* 2
- 1
> With 60° only one is left. [[مع 60° بيفضل واحد بس.]]
Q: Which device cleans the signal before it sends it again? [[أنهي جهاز بينضف الإشارة قبل ما يبعتها تاني؟]]
- repeater [[المكرر]]
* relay [[المرحّل]]
- duplexer [[مفرّق الإرسال والاستقبال]]
- antenna [[الهوائي]]
> It decodes and corrects first. [[بيفك الشفرة ويصلح الأول.]]
Q: Which method loses some trunking efficiency? [[أنهي طريقة بتخسر شوية من كفاءة المشاركة؟]]
- cell splitting [[تقسيم الخلايا]]
* sectoring [[القطاعات]]
- microcell zone [[المناطق]]
- repeater [[المكرر]]
> The channels of the cell are divided between the sectors. [[قنوات الخلية بتتقسم على القطاعات.]]
:::

## Trunking
!ar **المشاركة في القنوات (trunking): ناس كتير على قنوات قليلة**
### 1. The idea [[الفكرة]]
A cell with 24 channels can serve 150 people, because they do not all talk at the same moment. Sharing a few channels between many users is called **trunking**. [[خلية فيها 24 قناة تقدر تخدم 150 واحد، لأنهم مش بيتكلموا كلهم في نفس اللحظة. مشاركة قنوات قليلة بين ناس كتير اسمها **trunking**.]]

A user gets a channel when he calls, and gives it back when he finishes. [[المستخدم ياخد قناة لما يتصل، ويرجعها لما يخلص.]]

There is one risk: you call, and all channels are busy. Then your call is **blocked**. This part calculates how many users you can accept and still keep blocking rare. [[فيه مشكلة واحدة: تتصل وتلاقي كل القنوات مشغولة، فمكالمتك **تترفض (blocked)**. الجزء ده بيحسب تقدر تقبل كام مستخدم ويفضل الرفض قليل.]]
### 2. Words and symbols [[الكلمات والرموز]]
::: sym
$\lambda$ | Request rate: calls per hour of one user. The letter is lambda | معدل الطلب: عدد مكالمات المستخدم في الساعة. الحرف اسمه لامدا | calls/h
$H$ | Holding time: average length of a call | زمن المكالمة: متوسط مدة المكالمة | h
$A_u$ | Traffic of one user | حركة (حمل) مستخدم واحد | Erlang
$A$ | Traffic intensity of one cell: how busy its channels are | كثافة الحركة في الخلية: القنوات مشغولة قد إيه | Erlang
$N_{users}$ | Number of users in one cell | عدد المستخدمين في الخلية | users
$C$ | Number of channels in one cell | عدد القنوات في الخلية | channels
$A_{ch}$ | Traffic of one channel, from 0 to 1 | حركة القناة الواحدة، من 0 لـ 1 | Erlang
GoS | Grade of service: the part of the calls that is blocked in the busiest hour | درجة الخدمة: نسبة المكالمات اللي بتترفض في ساعة الذروة | none
$P_b$ | Probability of blocking. It is the GoS of Erlang B | احتمال رفض المكالمة، وهو نفسه GoS في Erlang B | none
:::
**Set-up time:** the time to give a free channel to a user who asks. **Load:** the traffic of the whole system. [[**زمن التجهيز (set-up time):** الوقت اللي الشبكة بتاخده عشان تدي قناة لحد طلبها. **الحمل (load):** حركة النظام كله.]]
### 3. Traffic in Erlang [[الحركة بالـ Erlang]]
1. Traffic of one user is how often he calls times how long he talks: $A_u=\lambda H$ [[حركة المستخدم الواحد = بيتصل كام مرة × بيتكلم قد إيه.]]
2. Traffic of the cell is the sum over all its users: $A=N_{users}A_u$ [[حركة الخلية = مجموع كل المستخدمين.]]
3. So the number of users is $N_{users}=\dfrac A{A_u}$ [[يبقى عدد المستخدمين = حركة الخلية ÷ حركة الواحد.]]
4. Traffic of one channel: $A_{ch}=\dfrac AC$ [[حركة القناة الواحدة = حركة الخلية ÷ عدد القنوات.]]

**One Erlang** is one channel that is busy for the whole hour. Busy for 30 minutes of an hour is 0.5 Erlang. [[**واحد Erlang** يعني قناة مشغولة الساعة كلها. ولو مشغولة 30 دقيقة من الساعة يبقى 0.5 Erlang.]]

::: watch Time must be in hours
$\lambda$ is per hour, so $H$ must be in hours too. 2 calls per hour of 3 minutes: $A_u=2\times\dfrac3{60}=0.1$ Erlang. [[$\lambda$ في الساعة، يبقى $H$ لازم بالساعات كمان. مكالمتين في الساعة كل واحدة 3 دقايق: $A_u=0.1$ Erlang.]]
:::
::: easy Erlang is hours of talking per hour
You talk 3 times an hour, 2 minutes each. That is 6 minutes of 60, so 0.1 of the hour: 0.1 Erlang. Ten people like you fill one channel completely. [[بتتكلم 3 مرات في الساعة، كل مرة دقيقتين. يعني 6 دقايق من 60، يعني 0.1 من الساعة: 0.1 Erlang. عشرة زيك يملوا قناة كاملة.]]
:::
### 4. Blocking: Erlang B and Erlang C [[رفض المكالمات: Erlang B و Erlang C]]
| | Erlang B | Erlang C |
|---|---|---|
| **A blocked call** [[المكالمة المرفوضة]] | is **cleared**: it is lost [[**تضيع**]] | is **delayed**: it waits in a queue [[**تستنى** في طابور]] |
| **It answers** [[بيجاوب على]] | what is the probability that a call is refused? [[احتمال إن المكالمة تترفض كام؟]] | what is the probability that the caller waits longer than a given time? [[احتمال إن المتصل يستنى أكتر من وقت معين كام؟]] |

This course calculates with **Erlang B**. [[المادة دي بتحسب بـ **Erlang B**.]]

::: rule Erlang B
$$P_b=\frac{A^C/C!}{\sum_{k=0}^CA^k/k!}=\text{GoS}$$
$C!$ is the factorial of $C$: $4!=4\times3\times2\times1$. $\sum$ means add all the terms, from $k=0$ to $k=C$. [[$C!$ يعني مضروب $C$ (factorial). و $\sum$ (سيجما) يعني اجمع كل الحدود من $k=0$ لحد $k=C$.]]
:::
GoS = 1% means one call in a hundred is refused in the busiest hour. **A smaller GoS is a better service.** [[GoS = 1% يعني مكالمة من كل 100 بتترفض في ساعة الذروة. **كل ما GoS يقل الخدمة أحسن.**]]

**What Erlang B assumes** [[**فروض Erlang B**]]

1. Calls arrive at random (Poisson) and do not depend on each other. [[المكالمات بتيجي عشوائي (توزيع Poisson) ومش معتمدة على بعض.]]
2. There are very many users, but a finite number of channels. [[المستخدمين كتير جدا، بس عدد القنوات محدود.]]
3. Every free channel can be used by everybody. [[أي قناة فاضية متاحة لأي حد.]]
4. Long calls are less probable than short ones (exponential). [[المكالمات الطويلة أقل احتمالا من القصيرة (توزيع أُسي).]]
5. A blocked user goes back to the pool and may try again at any time. [[اللي مكالمته اترفضت يرجع مع الباقي ويقدر يحاول تاني في أي وقت.]]
### 5. The table instead of the formula [[الجدول بدل القانون]]
The formula is long, so you read a table. Go to the row of your channels and the column of your GoS. The number there is $A$, the **traffic the cell can carry** in Erlang. [[القانون طويل، فبنقرا من جدول. روح لصف عدد القنوات وعمود الـ GoS. الرقم اللي هناك هو $A$، يعني **الحركة اللي الخلية تستحملها** بالـ Erlang.]]

| Channels $C$ [[القنوات]] | GoS 0.01 | 0.005 | 0.002 | 0.001 |
|---|---|---|---|---|
| 2 | 0.153 | 0.105 | 0.065 | 0.046 |
| 4 | 0.869 | 0.701 | 0.535 | 0.439 |
| 5 | 1.36 | 1.13 | 0.900 | 0.762 |
| 10 | 4.46 | 3.96 | 3.43 | 3.09 |
| 20 | 12.0 | 11.1 | 10.1 | 9.41 |
| 24 | 15.3 | 14.2 | 13.0 | 12.2 |
| 30 | 20.34 | 19.03 | 17.5 | 16.68 |
| 31 | 21.19 | 19.85 | 18.2 | 17.44 |
| 40 | 29.0 | 27.3 | 25.7 | 24.5 |
| 41 | 29.89 | 28.23 | 26.5 | 25.24 |
| 70 | 56.1 | 53.7 | 51.0 | 49.2 |
| 100 | 84.1 | 80.9 | 77.4 | 75.2 |

::: tip Not in the table?
Practice has an **Erlang B calculator** for any number of channels. [[في Practice فيه **حاسبة Erlang B** لأي عدد قنوات.]]
:::
### 6. Solve any question of this type [[حل أي مسألة من النوع ده]]
1. Traffic of one user: $A_u=\lambda H$, in hours. [[حركة المستخدم، والوقت بالساعات.]]
2. Channels of one cell: $C$. If it is not given, divide all channels by $N$ (the cluster size). [[عدد قنوات الخلية. لو مش معطى، اقسم كل القنوات على $N$ (حجم المجموعة).]]
3. Read $A$ from the table. [[اقرا $A$ من الجدول.]]
4. Users of one cell: $A/A_u$, and round **down**. [[مستخدمين الخلية: اقسم وقرب **لتحت**.]]
5. Multiply by the number of cells. [[اضرب في عدد الخلايا.]]

::: ex Users per cell {Chapter 1, example 11}
$A_u=0.1$ Erlang, GoS 0.5%. How many users for 5, 10, 20 and 100 channels? [[كام مستخدم مع 5 و 10 و 20 و 100 قناة؟]]
---
1. Users $=\dfrac A{A_u}$, with $A$ from the column 0.005 [[خد $A$ من عمود 0.005.]]
2. 5 channels: $\dfrac{1.13}{0.1}=11.3$, so $\mathbf{11}$ [[5 قنوات.]]
3. 10 channels: $\dfrac{3.96}{0.1}=39.6$, so $\mathbf{39}$ [[10 قنوات. قرب لتحت، مش 40.]]
4. 20 channels: $\dfrac{11.1}{0.1}=\mathbf{111}$ (the slide writes 110) [[20 قناة. السلايد كاتب 110.]]
5. 100 channels: $\dfrac{80.9}{0.1}=\mathbf{809}$ [[100 قناة.]]
6. Always round **down**: one more user would break the GoS. [[دايما قرب **لتحت**: مستخدم واحد زيادة هيخلي الرفض أكتر من المسموح.]]
:::
::: ex Three operators {Chapter 1, example 12}
2 million people. A: 394 cells of 20 channels. B: 98 cells of 70. C: 49 cells of 100. GoS 1%, 2 calls per hour of 3 minutes. Users of each operator, and its share of the city? [[2 مليون نسمة وتلات شركات. احسب مستخدمين كل شركة ونسبتها من المدينة.]]
---
1. One user: $A_u=2\left(\dfrac3{60}\right)=0.1$ Erlang [[حركة المستخدم الواحد.]]
2. A: $\dfrac{12}{0.1}=120$ users per cell, $120(394)=\mathbf{47280}$ users, $\dfrac{47280}{2\times10^6}=2.36\%$ [[الشركة A: مستخدمين الخلية × عدد الخلايا، وبعدين اقسم على عدد السكان.]]
3. B: $\dfrac{56.1}{0.1}=561$, $561(98)=\mathbf{54978}$ users, $2.75\%$ [[الشركة B بنفس الطريقة.]]
4. C: $\dfrac{84.1}{0.1}=841$, $841(49)=\mathbf{41209}$ users, $2.06\%$ [[الشركة C بنفس الطريقة.]]
5. All three: $\mathbf{143467}$ users, $\mathbf{7.17\%}$ [[التلاتة مع بعض.]]
:::
::: ex The whole city {Chapter 1, example 13}
1300 km², N = 7, R = 2 km, 40 MHz, duplex channel 60 kHz, GoS 1%, $A_u=0.03$ Erlang. Find the clusters, the channels per cell and the users. [[هات عدد المجموعات، وقنوات الخلية، وعدد المستخدمين.]]
---
1. Area of a cell: $2.6R^2=2.6(4)=10.4$ km². Area of a cluster: $7(10.4)=72.8$ km² [[مساحة الخلية، وبعدها مساحة المجموعة.]]
2. Clusters: $\dfrac{1300}{72.8}=17.9\approx\mathbf{18}$ [[عدد المجموعات، وقرب لفوق عشان تغطي المدينة كلها.]]
3. Channels: $\dfrac{40000}{60}=666$ in all, $\dfrac{666}7=\mathbf{95}$ per cell [[كل القنوات، وبعدين نصيب الخلية.]]
4. The slide reads the row of 100 channels: $A=84.1$ Erlang per cell (the exact value for 95 is 79.4) [[السلايد قرا صف 100 قناة. القيمة الدقيقة لـ 95 هي 79.4.]]
5. Whole city: $84.1(7)(18)=\mathbf{10596.6}$ Erlang [[حركة المدينة كلها: الخلية × 7 × عدد المجموعات.]]
6. Users: $\dfrac{10596.6}{0.03}=\mathbf{353220}$ [[عدد المستخدمين.]]
7. Users per channel: $\dfrac{353220}{666}=\mathbf{530}$ [[عدد المستخدمين لكل قناة.]]
8. At one time, with 8 time slots in GSM: $95(8)(7)(18)=\mathbf{95760}$ calls [[أقصى عدد مكالمات في نفس الوقت، مع 8 فترات زمنية (time slots) في GSM.]]
:::
### 7. Why one big group is better [[ليه مجموعة كبيرة واحدة أحسن]]
20 channels at GoS 1% carry 12.0 Erlang. Two separate groups of 10 carry only $2\times4.46=8.9$ Erlang. The channels are the same, but in a big group it is easier to find a free one. [[20 قناة عند GoS 1% بيستحملوا 12.0 Erlang. لو قسمتهم مجموعتين كل واحدة 10، يستحملوا 8.9 بس. القنوات هي هي، بس في المجموعة الكبيرة أسهل تلاقي قناة فاضية.]]

This is **trunking efficiency**. Sectoring divides the channels of a cell into groups, so it loses a little of it. [[دي هي **كفاءة المشاركة (trunking efficiency)**. الـ sectoring بيقسم قنوات الخلية مجموعات، فبيخسر شوية منها.]]

::: watch The same letter with two meanings
- $\lambda$: **wavelength** in metres in part 1, **calls per hour** here. [[$\lambda$: **طول موجي** بالمتر في Part 1، و**مكالمات في الساعة** هنا.]]
- $A$: **area** in Chapter 1a, **traffic** in Erlang here. [[$A$: **مساحة** في Chapter 1a، و**حركة** بالـ Erlang هنا.]]
- $C$: **capacity of the system** in Chapter 1a, **channels of one cell** here. [[$C$: **سعة النظام** في Chapter 1a، و**قنوات الخلية** هنا.]]
- $N$: **cluster size**. $N_{users}$: **number of users**. [[$N$: **حجم المجموعة**. و $N_{users}$: **عدد المستخدمين**.]]
- $n$: **path loss exponent**. $n_0$: **number of interferers**. [[$n$: **أُس فقد المسار**. و $n_0$: **عدد المتداخلين**.]]
:::
!end
!app trunk
::: q Try it: users of one cell
40 channels, GoS 0.5%, every user makes 2 calls per hour of 90 seconds. How many users per cell, and in 60 cells? [[كام مستخدم في الخلية، وكام في 60 خلية؟]]
!hint 90 seconds must become hours before you multiply.
!ar الـ 90 ثانية لازم تبقى ساعات قبل ما تضرب.
---
1. $H=90/3600=0.025$ h, $A_u=2(0.025)=\mathbf{0.05}$ Erlang [[حوّل الثواني لساعات، وبعدين حركة المستخدم.]]
2. Table, 40 channels, 0.005: $A=\mathbf{27.3}$ Erlang [[من الجدول: صف 40 وعمود 0.005.]]
3. $27.3/0.05=\mathbf{546}$ users per cell [[مستخدمين الخلية الواحدة.]]
4. $546(60)=\mathbf{32760}$ users [[اضرب في عدد الخلايا.]]
:::
!do erl
!do cityT
::: mcq
Q: A user makes 3 calls per hour of 4 minutes each. $A_u=$ [[مستخدم بيعمل 3 مكالمات في الساعة كل واحدة 4 دقايق. حركته كام؟]]
- 12 E
- 0.75 E
* 0.2 E
- 0.02 E
> $3(4/60)$.
Q: Erlang C is for systems where a blocked call... [[Erlang C للأنظمة اللي المكالمة المرفوضة فيها...]]
- is lost [[تضيع]]
* waits in a queue [[تستنى في طابور]]
- is sent to another operator [[تروح لشركة تانية]]
- pays more [[تدفع أكتر]]
> B cleared, C delayed. [[في B بتضيع، وفي C بتستنى.]]
Q: 24 channels, GoS 1%, $A_u=0.1$. Users per cell? [[24 قناة، GoS 1%، و $A_u=0.1$. كام مستخدم في الخلية؟]]
- 24
* 153
- 240
- 15
> $15.3/0.1$.
Q: GoS of 0.01 means... [[GoS = 0.01 يعني...]]
* 1 call in 100 is blocked in the busy hour [[مكالمة من كل 100 بتترفض في ساعة الذروة]]
- 1% of the channels are busy [[1% من القنوات مشغولة]]
- 99% of the calls are blocked [[99% من المكالمات بتترفض]]
- the call lasts 1% of an hour [[المكالمة مدتها 1% من الساعة]]
> A smaller GoS is a better service. [[كل ما GoS يقل الخدمة أحسن.]]
Q: Which is an assumption of Erlang B? [[أنهي واحد من فروض Erlang B؟]]
- blocked calls wait in a queue [[المكالمات المرفوضة بتستنى في طابور]]
* calls arrive at random and do not depend on each other [[المكالمات بتيجي عشوائي ومش معتمدة على بعض]]
- every user has his own channel [[كل مستخدم له قناة لوحده]]
- all calls have the same length [[كل المكالمات نفس المدة]]
> Poisson arrivals. Waiting belongs to Erlang C. [[الوصول عشوائي (Poisson). والانتظار بتاع Erlang C.]]
:::

=== lec2 | lectures | Chapter 2 | Propagation, path loss, access and generations | Chapter 2, the propagation lecture and Sheet 3
## Why the signal gets weak
!ar **ليه الإشارة بتضعف في الطريق**
### 1. Three reasons together [[تلات أسباب مع بعض]]
Between the tower and your phone the signal loses power for three reasons. They act together, but each one changes at its own speed. [[من البرج لحد موبايلك الإشارة بتخسر قدرة لتلات أسباب. بيحصلوا مع بعض، بس كل واحد بيتغير بسرعة مختلفة.]]

| Reason [[السبب]] | How it changes [[بيتغير إزاي]] | Cause [[السبب]] |
|---|---|---|
| **Free space loss** [[فقد الفراغ الحر]] | smooth, you can calculate it exactly [[ناعم، وتقدر تحسبه بالظبط]] | the energy spreads with distance [[الطاقة بتتوزع كل ما المسافة تزيد]] |
| **Large-scale fading**, also called shadowing [[الخفوت الكبير، أو الظل (shadowing)]] | slow and random [[بطيء وعشوائي]] | big obstacles: buildings, hills, trees [[عوائق كبيرة: مباني وتلال وشجر]] |
| **Small-scale fading**, from multipath and Doppler [[الخفوت الصغير، من تعدد المسارات و Doppler]] | very fast and random [[سريع جدا وعشوائي]] | copies of the signal arrive together and add or cancel [[نسخ من الإشارة بتوصل مع بعض، فتجمع أو تلغي بعض]] |
### 2. The words you need [[الكلمات اللي هتحتاجها]]
::: sym
Fading | The received signal gets stronger and weaker | الخفوت: الإشارة المستقبَلة تقوى وتضعف
Multipath | The signal arrives on many paths, from walls, cars and the ground | تعدد المسارات: الإشارة بتوصل من طرق كتير، من الحيطان والعربيات والأرض
LOS | Line of sight: the two antennas see each other | خط النظر: الهوائيين شايفين بعض
ISI | Inter-symbol interference: one symbol runs into the next one | تداخل الرموز: رمز بيدخل على الرمز اللي بعده
$\lambda$ | Wavelength: the length of one wave, in metres. The letter is lambda | الطول الموجي: طول الموجة الواحدة بالمتر. الحرف اسمه لامدا
:::
### 3. Each reason in simple words [[كل سبب بكلام بسيط]]
!fig fading | The straight line is distance, the slow waves are buildings, the fast shaking is multipath.
!ar الخط المستقيم هو المسافة، والموج البطيء هو المباني، والرعشة السريعة هي تعدد المسارات.

1. **Free space loss.** The energy spreads over a larger and larger ball. At double the distance the surface of the ball is 4 times larger, so you catch a quarter of the power. That is 6 dB less. [[**فقد الفراغ الحر:** الطاقة بتتوزع على كورة بتكبر. لو المسافة بقت الضعف، سطح الكورة يبقى 4 أضعاف، فبتاخد ربع القدرة، يعني أقل بـ 6 dB.]]
2. **Large-scale fading.** A building stands in the way. When you walk behind it, the power falls by 10 or 20 dB, and it comes back when you leave the shadow. It changes over tens of metres. [[**الخفوت الكبير:** مبنى واقف في الطريق. لما تمشي وراه القدرة تنزل 10 أو 20 dB، وترجع لما تخرج من ضله. بيتغير على عشرات الأمتار.]]
3. **Small-scale fading.** Each path has another length, so the waves arrive with different phases. Two waves in step add. Two opposite waves cancel, and the signal nearly disappears. [[**الخفوت الصغير:** كل مسار طوله مختلف، فالموجات بتوصل بأطوار (phases) مختلفة. لو اتنين ماشيين مع بعض يجمعوا، ولو عكس بعض يلغوا بعض والإشارة تكاد تختفي.]]

Small-scale fading is so fast because half a wavelength changes everything. At 1 GHz that is only 15 cm. [[الخفوت الصغير سريع لأن نص طول موجة بيغير كل حاجة. عند 1 GHz ده 15 سم بس.]]

**Two results of multipath** [[**نتيجتين لتعدد المسارات**]]

- The copies arrive at different times, so one symbol runs into the next: **ISI**. [[النسخ بتوصل في أوقات مختلفة، فالرمز يدخل على اللي بعده: **ISI**.]]
- When you move, every path changes its frequency a little: the **Doppler** effect. [[لما تتحرك، كل مسار تردده يتغير شوية: تأثير **Doppler**.]]
### 4. What makes the paths [[إيه اللي بيعمل المسارات]]
Compare the object with the wavelength. [[قارن حجم الجسم بالطول الموجي.]]

| Mechanism [[الآلية]] | The object is [[الجسم]] | Example [[مثال]] |
|---|---|---|
| **Reflection** [[انعكاس]] | much **larger** than the wavelength [[أكبر بكتير من الطول الموجي]] | wall, ground [[حيطة أو أرض]] |
| **Diffraction** [[حيود]] | a sharp **edge**: the wave bends into the shadow [[حافة حادة: الموجة بتلف وتدخل الضل]] | edge of a roof [[حافة سطح مبنى]] |
| **Scattering** [[تشتت]] | **small**, about a wavelength or less: the wave goes in all directions [[صغير، قد الطول الموجي أو أقل: الموجة تروح في كل اتجاه]] | lamp post, street sign, leaves [[عمود نور أو يافطة أو ورق شجر]] |
| **Refraction** [[انكسار]] | another **material**: the wave changes direction inside it [[مادة تانية: الموجة تغير اتجاهها جواها]] | glass, brick [[إزاز أو طوب]] |

A metal wall (a perfect conductor) reflects everything. Glass and brick (dielectrics) reflect a part and let the rest in. [[الحيطة المعدن (موصل مثالي) بتعكس كل حاجة. والإزاز والطوب (مواد عازلة، dielectrics) بيعكسوا جزء ويدخلوا الباقي.]]

The higher the frequency, the more the wave behaves like light. Then even a wall, a truck or a tree can block it. [[كل ما التردد يعلى، الموجة تتصرف زي النور أكتر. ساعتها حيطة أو عربية نقل أو شجرة ممكن تمنعها.]]
!end
::: mcq
Q: Lamp posts and street signs cause... [[عواميد النور واليفط بتعمل...]]
- reflection [[انعكاس]]
- diffraction [[حيود]]
* scattering [[تشتت]]
- refraction [[انكسار]]
> Small objects. [[أجسام صغيرة.]]
Q: Shadowing is also called... [[الـ shadowing (الظل) اسمه كمان...]]
* large-scale fading [[الخفوت الكبير]]
- small-scale fading [[الخفوت الصغير]]
- Doppler
- diffraction [[حيود]]
> Caused by large obstacles. [[بيحصل من العوائق الكبيرة.]]
Q: The wave bends around the edge of a roof. This is... [[الموجة لفت حوالين حافة سطح. ده اسمه...]]
- reflection [[انعكاس]]
* diffraction [[حيود]]
- scattering [[تشتت]]
- refraction [[انكسار]]
> A sharp edge. [[حافة حادة.]]
:::

## Which propagation for which system
!ar **أنهي طريقة انتشار لأنهي نظام**
### 1. Three ways a radio wave travels [[تلات طرق تمشي بيها الموجة]]
| Way [[الطريقة]] | Path and frequency [[المسار والتردد]] | Example [[مثال]] |
|---|---|---|
| **Ground wave** [[موجة أرضية]] | follows the earth, below 2 MHz [[ماشية مع سطح الأرض، تحت 2 MHz]] | AM radio [[راديو AM]] |
| **Sky wave** [[موجة سماوية]] | turned back by the ionosphere, 2 to 30 MHz [[بترتد من طبقة الأيونوسفير، من 2 لـ 30 MHz]] | short wave radio [[الموجة القصيرة]] |
| **Line of sight** [[خط النظر]] | straight, above 30 MHz [[خط مستقيم، فوق 30 MHz]] | satellite, microwave, mobile [[قمر صناعي و microwave ومحمول]] |

Mobile frequencies are in the third group. But in a city the phone seldom sees the tower, so it lives from reflected and diffracted waves. A cellular link is mostly **not** line of sight. [[ترددات المحمول في المجموعة التالتة. بس في المدينة الموبايل نادرا ما يشوف البرج، فعايش على الموجات اللي انعكست أو لفت حوالين الحواف. يعني وصلة المحمول غالبا **مش** خط نظر.]]
### 2. Doppler: you move, the frequency changes [[Doppler: تتحرك، التردد يتغير]]
::: sym
$f_d$ | Doppler shift: the change of the received frequency | إزاحة Doppler: التغير في التردد المستقبَل | Hz
$v$ | Speed of the phone | سرعة الموبايل | m/s
$\lambda$ | Wavelength | الطول الموجي | m
$f$ | Frequency of the carrier | تردد الحامل | Hz
$c$ | Speed of light, $3\times10^8$ | سرعة الضوء | m/s
$\theta$ | Angle between your direction and the wave. The letter is theta | الزاوية بين اتجاهك واتجاه الموجة. الحرف اسمه ثيتا | degrees
:::
1. Find the wavelength: $\lambda=\dfrac cf$ [[هات الطول الموجي.]]
2. Put it in the law: $f_d=\dfrac v\lambda\cos\theta$ [[عوض في القانون.]]

- You drive **towards** the tower: you meet more waves each second, so the frequency looks higher. [[سايق **ناحية** البرج: بتقابل موجات أكتر في الثانية، فالتردد يبان أعلى.]]
- You drive **away**: it looks lower. [[سايق **بعيد** عنه: التردد يبان أقل.]]
- You drive at **90°** to the wave: $\cos90°=0$, nothing changes. [[ماشي **عمودي** على الموجة: مفيش تغيير.]]
- The largest shift is when you drive straight to the tower: $\cos0=1$, so $f_d=v/\lambda$. [[أكبر إزاحة لما تسوق على البرج على طول.]]
### 3. How we live with fading [[بنتعامل مع الخفوت إزاي]]
1. **Diversity**: use two copies that do not fade together, and take the better one or add them. Time diversity sends again later, frequency diversity uses another frequency, space diversity uses two antennas. [[**التنويع (diversity):** نستخدم نسختين مش بيضعفوا مع بعض، وناخد الأحسن أو نجمعهم. تنويع في الزمن: نبعت تاني بعد شوية. في التردد: تردد تاني. في المكان: هوائيين.]]
2. **Equalisation**: the receiver learns what the channel does to known bits (the training sequence), then does the opposite to the data. It removes the ISI. [[**المعادلة (equalisation):** المستقبِل يشوف القناة عملت إيه في bits معروفة (training sequence)، وبعدين يعمل عكسه في البيانات. ده بيشيل الـ ISI.]]
3. **Channel coding** corrects the errors that are left. [[**تشفير القناة (channel coding):** بيصلح الأخطاء الباقية.]]
### 4. Why the phone gets the lower frequency [[ليه الموبايل بياخد التردد الأقل]]
Uplink is from the phone to the tower. Downlink is from the tower to the phone. [[الـ uplink (الوصلة الصاعدة) من الموبايل للبرج. والـ downlink (الوصلة النازلة) من البرج للموبايل.]]

A lower frequency loses less power on the way, so the phone needs less power and the battery lives longer. The tower has mains electricity, so it takes the higher frequency. [[التردد الأقل بيخسر قدرة أقل في الطريق، فالموبايل يبعت بقدرة أقل والبطارية تعيش أكتر. البرج متوصل بالكهربا، فبياخد التردد الأعلى.]]
!end
::: q Try it: Doppler shift
A car at 90 km/h drives straight towards a 900 MHz base station. How much does the frequency change? [[عربية بسرعة 90 km/h ماشية على طول ناحية برج بيبعت على 900 MHz. التردد يتغير قد إيه؟]]
!hint Speed in m/s, and the wavelength is c/f.
!ar السرعة بالـ m/s، والطول الموجي $\lambda=c/f$.
---
1. $v=90/3.6=25$ m/s [[حوّل السرعة لـ m/s.]]
2. $\lambda=\dfrac{3\times10^8}{900\times10^6}=0.333$ m [[الطول الموجي.]]
3. $\theta=0$: $f_d=25/0.333=\mathbf{75}$ Hz higher. Driving away: 75 Hz lower. [[الزاوية صفر: التردد يزيد 75 Hz. ولو ماشي بعيد يقل 75 Hz.]]
:::
::: mcq
Q: You receive the same signal with two antennas and take the better one. This is... [[استقبلت نفس الإشارة بهوائيين وخدت الأحسن. ده اسمه...]]
- equalisation [[معادلة]]
* diversity [[تنويع]]
- coding [[تشفير]]
- Doppler
> Two copies rarely fade at the same moment. [[النسختين نادرا ما يضعفوا في نفس اللحظة.]]
Q: The phone uses the lower band because... [[الموبايل بيستخدم النطاق الأقل لأن...]]
* it loses less power on the way [[بيخسر قدرة أقل في الطريق]]
- it is cheaper to print [[أرخص في الطباعة]]
- the tower cannot hear high frequencies [[البرج مش بيسمع الترددات العالية]]
- it is faster [[أسرع]]
> Less loss means less transmit power and a longer battery life. [[فقد أقل يعني قدرة إرسال أقل وبطارية تعيش أكتر.]]
Q: The Doppler shift is zero when the mobile moves... [[إزاحة Doppler بتبقى صفر لما الموبايل يتحرك...]]
- towards the tower [[ناحية البرج]]
- away from the tower [[بعيد عن البرج]]
* at 90° to the direction of the wave [[عمودي على اتجاه الموجة]]
- very fast [[بسرعة كبيرة]]
> $\cos90°=0$.
:::

## Free space model (line of sight)
!ar **نموذج الفراغ الحر (البرج شايفك ومفيش عوائق)**
### 1. When you use it [[تستخدمه إمتى]]
Use it when nothing stands between the two antennas: satellites, microwave links, or a question that says "free space". [[استخدمه لما مفيش حاجة بين الهوائيين: الأقمار الصناعية، ووصلات الـ microwave، أو لو السؤال كاتب "free space".]]
### 2. Symbols of this part [[رموز الجزء ده]]
::: sym
$P_t$ | Transmitted power | القدرة المرسَلة | W, dBW or dBm
$P_r$ | Received power | القدرة المستقبَلة | W, dBW or dBm
$G_t$ | Gain of the transmitting antenna | كسب هوائي الإرسال | ratio or dBi
$G_r$ | Gain of the receiving antenna | كسب هوائي الاستقبال | ratio or dBi
$d$ | Distance between the two antennas | المسافة بين الهوائيين | m, or km in the FSPL
$f$ | Frequency | التردد | Hz, or MHz in the FSPL
$c$ | Speed of light, $3\times10^8$ | سرعة الضوء | m/s
$\lambda$ | Wavelength | الطول الموجي | m
$A_e$ | Effective area of the antenna: the area that really catches the wave | المساحة الفعالة للهوائي: المساحة اللي بتمسك الموجة فعلا | m²
$e_a$ | Efficiency of the antenna, from 0 to 1. Take 1 if it is not given | كفاءة الهوائي، من 0 لـ 1. لو مش معطاة خدها 1 | none
$P_d$ | Power density: the power in each square metre | كثافة القدرة: القدرة في كل متر مربع | W/m²
FSPL | Free space path loss: everything the path takes, as one number | فقد مسار الفراغ الحر: كل اللي الطريق بيخصمه في رقم واحد | dB
:::
**The three dB units:** dBm compares with 1 mW, dBW compares with 1 W, dBi compares with an isotropic antenna. 0 dBW = 30 dBm. [[**وحدات الـ dB التلاتة:** dBm مقارنة بـ 1 mW، و dBW مقارنة بـ 1 W، و dBi مقارنة بالهوائي المثالي (isotropic). و 0 dBW = 30 dBm.]]

An **isotropic** antenna sends equally in all directions: gain 1, or 0 dBi. An antenna does not make power. It points it in one direction, like the mirror of a torch. [[الهوائي **isotropic** (متماثل) بيبعت بالتساوي في كل الاتجاهات: كسبه 1، يعني 0 dBi. الهوائي مش بيصنع قدرة، هو بيوجهها في اتجاه، زي مراية الكشاف.]]
### 3. Where Friis comes from [[قانون Friis جاي منين]]
1. The transmitter sends $P_tG_t$ in your direction. [[المرسِل بيبعت $P_tG_t$ في اتجاهك.]]
2. At the distance $d$ it is spread over a ball with the surface $4\pi d^2$: $P_d=\dfrac{P_tG_t}{4\pi d^2}$ [[على مسافة $d$ القدرة موزعة على كورة سطحها $4\pi d^2$.]]
3. Your antenna catches what falls on its area: $A_e=\dfrac{G_r\lambda^2}{4\pi}$ [[الهوائي بتاعك بيمسك اللي بيقع على مساحته.]]
4. Multiply the two: $P_r=P_dA_e=\dfrac{P_tG_tG_r\lambda^2}{(4\pi d)^2}$. This is **Friis**. [[اضرب الاتنين. ده قانون **Friis**.]]

**Why does a higher frequency lose more?** The space does not eat it. A smaller wavelength means a smaller antenna area for the same gain, so you catch less. [[**ليه التردد الأعلى بيخسر أكتر؟** الهوا مش بيأكله. الطول الموجي الأصغر يعني مساحة هوائي أصغر لنفس الكسب، فبتمسك أقل.]]
### 4. In dB it is only plus and minus [[بالـ dB كله جمع وطرح]]
::: rule Friis and FSPL
$$P_r=\frac{P_tG_tG_r\lambda^2}{(4\pi d)^2}\qquad\lambda=\frac cf\qquad G=\frac{4\pi A_e}{\lambda^2}$$
$$FSPL=32.4+20\log f+20\log d\qquad P_r=P_t+G_t+G_r-FSPL$$
In the FSPL the frequency must be in **MHz** and the distance in **km**, because the number 32.4 already holds these units. [[في الـ FSPL التردد لازم **MHz** والمسافة **km**، لأن الرقم 32.4 محسوب على الوحدات دي.]]

For a horn or a dish: $A_e=e_a\times$ width × height. [[للهوائي البوق (horn): $A_e$ = الكفاءة × العرض × الارتفاع.]]
:::
The line $P_r=P_t+G_t+G_r-FSPL$ is called the **link budget**. [[السطر $P_r=P_t+G_t+G_r-FSPL$ اسمه **ميزانية الوصلة (link budget)**.]]

::: easy A bank account in dB
Start with $P_t$. Antennas pay in, the path takes out. What is left is $P_r$. Use the same unit from start to end: dBm with dBm, dBW with dBW. [[اعتبره حساب في البنك: بتبدأ بـ $P_t$، الهوائيات بتزود، والطريق بيخصم، واللي باقي هو $P_r$. خليك على نفس الوحدة من الأول للآخر: يا dBm يا dBW.]]
:::
::: tip Fast free space
Distance × 2 costs **6 dB**. Distance × 10 costs **20 dB**. [[المسافة × 2 تخسرك **6 dB**. والمسافة × 10 تخسرك **20 dB**.]]
:::
### 5. Solved example [[مثال محلول]]
::: ex Received power {Propagation lecture}
1.8 GHz, isotropic antennas, $P_r(1\text{ km})=1$ µW. Find $P_r$ at 2, 5 and 20 km for (a) free space (b) $n=3$ (c) $n=4$. [[تردد 1.8 GHz وهوائيات isotropic. القدرة عند 1 km هي 1 µW. هات القدرة عند 2 و 5 و 20 km: (أ) فراغ حر (ب) $n=3$ (ج) $n=4$.]]
---
1. $1\,\mu W=10^{-6}$ W $=-60$ dBW [[حوّل القدرة لـ dBW.]]
2. If $P_t$ is asked: $FSPL(1)=32.4+20\log1800=97.5$ dB, so $P_t=-60+97.5=37.5$ dBW [[لو السؤال طالب $P_t$: احسب الـ FSPL عند 1 km وزوده.]]
3. (a) Free space, $n=2$: $-60-20\log d$. Results: **−66.02**, **−73.98**, **−86.02** dBW [[(أ) الفراغ الحر: اخصم $20\log d$.]]
4. (b) $n=3$: $-60-30\log d$. Results: **−69.03**, **−80.97**, **−99.03** dBW [[(ب) اخصم $30\log d$.]]
5. (c) $n=4$: $-60-40\log d$. Results: **−72.04**, **−87.96**, **−112.04** dBW [[(ج) اخصم $40\log d$.]]
:::
The exponent $n$ of (b) and (c) is explained in the next part. [[الأُس $n$ اللي في (ب) و (ج) شرحه في الجزء اللي بعد ده.]]
!end
!app path
::: q Try it: received power
40 dBm transmitter, 15 dBi antenna, isotropic receiver, 2100 MHz, 3 km. $P_r$ in dBm and in W? [[مرسِل 40 dBm وهوائي 15 dBi ومستقبِل isotropic، على 2100 MHz ومسافة 3 km. هات $P_r$ بالـ dBm وبالـ W.]]
!hint Calculate the FSPL, then add the gains and subtract the loss.
!ar احسب الـ FSPL، وبعدين اجمع الكسب واطرح الفقد.
---
1. $20\log2100=66.44$ and $20\log3=9.54$ [[حد التردد وحد المسافة.]]
2. $FSPL=32.4+66.44+9.54=\mathbf{108.4}$ dB [[اجمعهم مع الثابت.]]
3. $P_r=40+15+0-108.4=\mathbf{-53.4}$ dBm [[زود الكسب واخصم الفقد.]]
4. $10^{-5.34}$ mW $=\mathbf{4.6}$ nW [[حوّل من dBm لـ W.]]
:::
!do fspl
!do horn
::: mcq
Q: Free space: the distance becomes ten times larger. The received power falls by... [[فراغ حر والمسافة زادت 10 مرات. القدرة المستقبَلة تقل...]]
- 10 dB
* 20 dB
- 40 dB
- 6 dB
> $20\log10$.
Q: Free space, the distance doubles. The power falls by... [[فراغ حر والمسافة بقت الضعف. القدرة تقل...]]
- 2 dB
- 3 dB
* 6 dB
- 20 dB
> $20\log2$.
Q: $P_t=30$ dBm, $G_t=10$, $G_r=0$ dBi, loss 100 dB. $P_r=$ [[احسب $P_r$ لو الفقد 100 dB.]]
* −60 dBm
- −70 dBm
- 140 dBm
- −60 dBW
> $30+10-100$.
:::

## Log-distance model (real environments)
!ar **نموذج لوغاريتم المسافة (للأماكن الحقيقية)**
### 1. The idea [[الفكرة]]
In a city the power falls faster than in free space, because buildings and the ground take their part. We do not calculate each building. We say that the power falls with $d^n$, and we measure $n$. [[في المدينة القدرة بتقل أسرع من الفراغ الحر، لأن المباني والأرض بياخدوا نصيبهم. مش هنحسب كل مبنى. بنقول إن القدرة بتقل مع $d^n$، وبنقيس $n$.]]
### 2. Symbols of this part [[رموز الجزء ده]]
::: sym
$P_r(d)$ | Received power at the distance $d$ | القدرة المستقبَلة على مسافة $d$ | dBm or dBW
$d_0$ | Reference distance: a near point where somebody measured the power | المسافة المرجعية: نقطة قريبة حد قاس القدرة عندها | m or km
$P_r(d_0)$ | The measured power at $d_0$ | القدرة المقاسة عند $d_0$ | dBm or dBW
$n$ | Path loss exponent: how hard the environment is | أُس فقد المسار: البيئة صعبة قد إيه | none
:::
$d_0$ is 1 km in large cells, 100 m in small cells and 1 m inside buildings. It must be in the **far field**, not too near to the antenna. [[$d_0$ بتبقى 1 km في الخلايا الكبيرة، و 100 m في الصغيرة، و 1 m جوه المباني. ولازم تكون في المجال البعيد (**far field**)، يعني مش لازقة في الهوائي.]]
### 3. The law [[القانون]]
1. Start with the measured power $P_r(d_0)$. This one number already holds the transmitted power, the gains and the frequency. [[ابدأ بالقدرة المقاسة $P_r(d_0)$. الرقم ده جواه قدرة الإرسال والكسب والتردد.]]
2. Subtract $10n\log\dfrac d{d_0}$. [[اخصم منها $10n\log\dfrac d{d_0}$.]]

::: rule Log-distance
$$P_r(d)=P_r(d_0)-10n\log\frac d{d_0}$$
In watts the same law is $P_r(d)=P_r(d_0)\left(\dfrac d{d_0}\right)^{-n}$ [[ده نفس القانون بالـ W.]]
:::
::: easy n is the slope
Every time the distance grows ten times, the power falls by $10n$ dB. Free space: 20 dB. A city with $n=3.5$: 35 dB. Measure once near the tower, then slide down the line. [[كل ما المسافة تزيد 10 مرات، القدرة تقل $10n$ dB. الفراغ الحر: 20 dB. ومدينة بـ $n=3.5$: 35 dB. قيس مرة عند البرج وانزل على الخط.]]
:::
### 4. The value of n [[قيمة n]]
| Environment [[البيئة]] | n |
|---|---|
| free space [[فراغ حر]] | 2 |
| urban [[مدينة]] | 2.7 to 3.5 |
| shadowed urban [[مدينة فيها عوائق كتير]] | 3 to 5 |
| in building, line of sight [[جوه مبنى وشايفين بعض]] | 1.6 to 1.8 |
| obstructed in building [[جوه مبنى وفيه حيطان]] | 3 to 6 |
| obstructed in factories [[جوه مصنع وفيه عوائق]] | 4 to 6 |

Along a corridor $n$ can be less than 2, because the walls guide the wave. [[في الطرقات $n$ ممكن تبقى أقل من 2، لأن الحيطان بتوجه الموجة.]]
### 5. The distance is the unknown [[لما المجهول هو المسافة]]
In handoff and coverage questions the power is given and the distance is asked. [[في مسائل الـ handoff والتغطية القدرة معطاة والمطلوب المسافة.]]

1. Turn the law around: $\log\dfrac d{d_0}=\dfrac{P_r(d_0)-P_r(d)}{10n}$ [[اعكس القانون.]]
2. Raise 10 to that number: $d=d_0\,10^{(P_r(d_0)-P_r(d))/10n}$ [[ارفع 10 للرقم ده.]]
!end
::: q Try it: both directions
$P_r(1\text{ km})=-40$ dBm, $n=3.5$. (a) Power at 4 km and 8 km. (b) At which distance is it −75 dBm? [[(أ) القدرة عند 4 km و 8 km. (ب) على أنهي مسافة تبقى −75 dBm؟]]
!hint Part (b) is the same law, but the distance is the unknown.
!ar (ب) هو نفس القانون، بس المجهول هو المسافة.
---
1. (a) $-40-35\log4=\mathbf{-61.1}$ dBm [[القدرة عند 4 km. الـ 35 هي $10n$.]]
2. $-40-35\log8=\mathbf{-71.6}$ dBm [[القدرة عند 8 km.]]
3. (b) $35\log d=-40+75=35$, so $\log d=1$ and $d=\mathbf{10}$ km [[اعكس القانون وهات المسافة.]]
:::
!do logd
!do fitn
::: mcq
Q: Which exponent fits a city? [[أنهي أُس مناسب لمدينة؟]]
- 1.7
- 2
* 3.2
- 10
> Urban is 2.7 to 3.5. [[المدينة من 2.7 لـ 3.5.]]
Q: $n=4$. The distance becomes 10 times larger. The power falls by... [[$n=4$ والمسافة زادت 10 مرات. القدرة تقل...]]
- 4 dB
- 20 dB
* 40 dB
- 400 dB
> $10n$ for each factor of ten. [[$10n$ لكل 10 مرات.]]
Q: In $P_r(d)=P_r(d_0)-10n\log\frac d{d_0}$ you do not need... [[في القانون ده مش محتاج...]]
- the distance [[المسافة]]
- the exponent [[الأُس]]
* the frequency [[التردد]]
- the reference power [[القدرة المرجعية]]
> It is already inside $P_r(d_0)$. [[هو أصلا جوه $P_r(d_0)$.]]
:::

## Hata models (from Sheet 3)
!ar **نماذج Hata للمدن الحقيقية**
### 1. Why another model [[ليه نموذج تاني]]
Free space is too kind, and the log-distance model needs a measurement. Okumura and Hata measured in Tokyo and wrote formulas that need only four things: frequency, distance, height of the tower and height of the phone. [[الفراغ الحر متفائل زيادة، ونموذج لوغاريتم المسافة محتاج قياس. Okumura و Hata قاسوا في طوكيو وكتبوا قوانين محتاجة 4 حاجات بس: التردد، والمسافة، وارتفاع البرج، وارتفاع الموبايل.]]
### 2. Symbols of this part [[رموز الجزء ده]]
::: sym
$L$ | Median path loss: how much the path takes | متوسط فقد المسار: الطريق بيخصم قد إيه | dB
$f$ | Frequency | التردد | MHz
$d$ | Distance | المسافة | km
$h_b$ | Height of the base station antenna | ارتفاع هوائي البرج | m
$h_m$ | Height of the mobile | ارتفاع الموبايل | m
$a(h_m)$ | Correction for the height of the mobile. It is a formula, not a number times $h_m$ | تصحيح ارتفاع الموبايل. ده قانون، مش رقم مضروب في $h_m$ | dB
$C_M$ | Correction for the centre of a big city | تصحيح وسط المدينة الكبيرة | dB
$G$ | All antenna gains together | كسب الهوائيات كله | dBi
:::
### 3. Choose the model [[اختار النموذج]]
1. Look at the frequency. Up to 1500 MHz (GSM 900): **Okumura-Hata**. Above 1500 MHz (1800, 2100): **COST 231**. [[بص على التردد. لحد 1500 MHz (زي GSM 900): **Okumura-Hata**. فوق 1500 MHz (زي 1800 و 2100): **COST 231**.]]
2. Look at the size of the city, and choose $a(h_m)$ for it. [[بص على حجم المدينة واختار $a(h_m)$ المناسب.]]

- **Small or medium city:** $a(h_m)=(1.11\log f-0.7)h_m-(1.56\log f-0.8)$ [[مدينة صغيرة أو متوسطة.]]
- **Large city, up to 1500 MHz:** $a(h_m)=8.29(\log1.54h_m)^2-1.1$ [[مدينة كبيرة، لحد 1500 MHz.]]
- **Large city, above 1500 MHz:** $a(h_m)=3.2(\log11.75h_m)^2-4.97$ [[مدينة كبيرة، فوق 1500 MHz.]]
### 4. The formulas, term by term [[القوانين حد حد]]
::: rule Median path loss, urban
Okumura-Hata, up to 1500 MHz: [[Okumura-Hata لحد 1500 MHz:]]
$$L=69.55+26.16\log f-13.82\log h_b\qquad{}-a(h_m)+(44.9-6.55\log h_b)\log d$$
Hata-COST 231, above 1500 MHz: [[Hata-COST 231 فوق 1500 MHz:]]
$$L=46.3+33.9\log f-13.82\log h_b\qquad{}-a(h_m)+(44.9-6.55\log h_b)\log d\qquad{}+C_M$$
$C_M=0$ dB in a medium city and a suburb, **3 dB** in a metropolitan centre. $f$ in MHz, $d$ in km, heights in m. [[$C_M$ بصفر في المدينة المتوسطة والضواحي، و **3 dB** في وسط المدينة الكبيرة. التردد MHz والمسافة km والارتفاعات بالمتر.]]
:::
| Term [[الحد]] | What it says [[معناه]] |
|---|---|
| $26.16\log f$ | a higher frequency loses more [[التردد الأعلى يخسر أكتر]] |
| $-13.82\log h_b$ | a higher tower loses less [[البرج الأعلى يخسر أقل]] |
| $-a(h_m)$ | the height of the phone. At 1.5 m it is almost 0 [[ارتفاع الموبايل. عند 1.5 m تقريبا صفر]] |
| $(44.9-6.55\log h_b)\log d$ | the slope. Divide it by 10 and you have $n$: for $h_b=30$ m it is 35.2, so $n\approx3.5$ [[الميل. اقسمه على 10 يطلع $n$: مع $h_b=30$ m يبقى 35.2، يعني $n\approx3.5$]] |

::: easy Cut the long formula into five pieces
Never type the whole formula at once. Write five short lines: the constant, the frequency term, the $h_b$ term, $a(h_m)$, and slope × log d. Then add them. If one line is wrong you still get marks for the others. [[متكتبش القانون كله على الآلة مرة واحدة. اكتب 5 سطور: الثابت، وحد التردد، وحد $h_b$، و $a(h_m)$، والميل × log d. وبعدين اجمعهم. لو غلطت في سطر تاخد درجة الباقي.]]
:::
Then the received power is $P_r=P_t+G-L$. [[وبعدين القدرة المستقبَلة $P_r=P_t+G-L$.]]
### 5. Other areas and limits [[مناطق تانية وحدود النموذج]]
- **Suburban:** $L=L_{urban}-2\left(\log\dfrac f{28}\right)^2-5.4$ [[الضواحي.]]
- **Open, rural:** $L=L_{urban}-4.78(\log f)^2+18.33\log f-40.94$ [[مكان مفتوح أو ريف.]]

$L_{urban}$ is the city loss from the formula above. The constant 40.94 is for a desert, 35.94 for countryside. [[$L_{urban}$ هو فقد المدينة من القانون اللي فوق. الثابت 40.94 للصحرا، و 35.94 للريف.]]

::: watch Limits of the models
Okumura-Hata: 150 to 1500 MHz. COST 231: 1500 to 2000 MHz. Both: distance 1 to 20 km, tower 30 to 200 m, mobile 1 to 10 m, large cells only. [[Okumura-Hata من 150 لـ 1500 MHz. و COST 231 من 1500 لـ 2000 MHz. والاتنين: مسافة من 1 لـ 20 km، وبرج من 30 لـ 200 m، وموبايل من 1 لـ 10 m، وللخلايا الكبيرة بس.]]
:::
### 6. Solved example: COST 231 [[مثال محلول: COST 231]]
::: ex Received power with COST 231 {Chapter 2, example 1.5}
1800 MHz, large city, $h_b=40$ m, $h_m=3$ m, $P_t=37.5$ dBW. Find the power at 2, 5, 10 and 20 km. [[مدينة كبيرة على 1800 MHz. هات القدرة عند 2 و 5 و 10 و 20 km.]]
---
1. Phone height: $3.2(\log35.25)^2-4.97=2.69$ dB [[مدينة كبيرة فوق 1500 MHz. الـ 35.25 هي $11.75\times3$.]]
2. Frequency: $33.9\log1800=110.35$. Height: $13.82\log40=22.14$ [[حد التردد وحد ارتفاع البرج.]]
3. Slope: $44.9-6.55\log40=34.41$. At 2 km: $34.41\log2=10.36$ [[الميل، وبعدين اضربه في log المسافة.]]
4. Add, at 2 km: $L=46.3+110.35-22.14$ $-\,2.69+10.36+3=145.2$ dB [[اجمع. الـ 3 هي $C_M$.]]
5. $P_r(2)=37.5-145.2=\mathbf{-107.7}$ dBW [[القدرة عند 2 km.]]
6. Only the last term changes for the others: **−121.4** at 5 km, **−131.7** at 10 km, **−142.1** dBW at 20 km [[باقي المسافات مش بيتغير فيها غير آخر حد.]]

The slide writes −104.69, −118.37, −128.73 and −139.08. It says $C_M=3$ dB but forgets to add it, so every value is 3 dB too good. [[السلايد كاتب أرقام أحسن بـ 3 dB، لأنه قال $C_M=3$ dB ونسي يزودها.]]
:::
### 7. Find n from measurements [[هات n من القياسات]]
You have powers at several distances, and you look for the line that fits best. Best means: the sum of the squared errors is the smallest. This is called **minimum mean square error**. [[معاك قدرات عند كام مسافة، وبتدور على أحسن خط. "أحسن" يعني مجموع مربعات الأخطاء أقل ما يمكن. ده اسمه **أقل متوسط مربع خطأ (minimum mean square error)**.]]

::: sym
$d_i$ | Distance number $i$ | المسافة رقم $i$ | m
$P_i$ | Measured power at $d_i$ | القدرة المقاسة عند $d_i$ | dBm
$x_i$ | Short name for $\log(d_i/d_0)$ | اختصار لـ $\log(d_i/d_0)$ | none
$E(n)$ | Sum of the squared errors | مجموع مربعات الأخطاء | dB²
$\sum$ | Add all the terms. The sign is sigma | اجمع كل الحدود. العلامة اسمها سيجما | 
:::
1. With $P(d_0)=0$ dBm the model says $-10nx_i$, so the error at each point is $P_i+10nx_i$. [[مع $P(d_0)=0$ dBm النموذج بيقول $-10nx_i$، فالخطأ في كل نقطة هو $P_i+10nx_i$.]]
2. Sum of the squares: $E(n)=\sum(P_i+10nx_i)^2$ [[مجموع المربعات.]]
3. Derivative equal to zero: $\sum2(P_i+10nx_i)(10x_i)=0$ [[فاضل وساوي بالصفر.]]
4. Solve for $n$: [[هات $n$:]]

::: rule Finding n from measurements (minimum mean square error)
$$n=-\frac{\sum P_i\log(d_i/d_0)}{10\sum(\log(d_i/d_0))^2}\qquad\text{when }P(d_0)=0\text{ dBm}$$
If $P(d_0)$ is not 0, subtract it from every $P_i$ first. [[لو $P(d_0)$ مش بصفر، اطرحها من كل $P_i$ الأول.]]
:::
::: ex Find n from four measurements {Chapter 2, example 1.6}
100, 200, 1000, 2000 m: 0, −25, −35, −39 dBm. Find $n$, then the power at 4 km. [[معاك 4 قياسات. هات $n$، وبعدين القدرة عند 4 km.]]
---
1. $x=\log\dfrac d{100}$: 0, 0.301, 1, 1.301 [[احسب $x$ لكل مسافة. $d_0$ هي 100 m.]]
2. $\sum Px=0-7.53-35-50.74=\mathbf{-93.27}$ [[اضرب كل قدرة في $x$ بتاعتها واجمع.]]
3. $\sum x^2=0+0.0906+1+1.693=\mathbf{2.783}$ [[ربّع كل $x$ واجمع.]]
4. $n=\dfrac{93.27}{10(2.783)}=\mathbf{3.35}$ [[عوض في القانون.]]
5. 4 km: $\dfrac{4000}{100}=40$, $P=0-33.5\log40=\mathbf{-53.7}$ dBm [[عند 4 km النسبة 40. الـ 33.5 هي $10n$.]]
:::
!end
::: q Try it: Hata at 900 MHz
Large city, 900 MHz, $h_b=50$, $h_m=1.5$ m, 4 km, transmitter and antennas together 60 dBm. Loss and received power? [[مدينة كبيرة، والمرسِل مع الهوائيات 60 dBm. هات الفقد والقدرة المستقبَلة.]]
!hint 900 is below 1500, so Okumura-Hata. Use the large-city correction for frequencies up to 1500 MHz.
!ar 900 أقل من 1500، يبقى Okumura-Hata. ومدينة كبيرة تحت 1500: $a=8.29(\log1.54h_m)^2-1.1$.
---
1. $a=8.29(\log2.31)^2-1.1=\mathbf{-0.004}$ dB, almost zero [[تصحيح ارتفاع الموبايل، تقريبا صفر.]]
2. Frequency: $26.16\log900=77.28$. Height: $13.82\log50=23.48$ [[حد التردد وحد ارتفاع البرج.]]
3. Slope: $44.9-6.55\log50=33.77$, times $\log4$ gives $20.33$ [[الميل × log المسافة.]]
4. $L=69.55+77.28-23.48-(-0.004)+20.33=\mathbf{143.7}$ dB [[اجمع كل الحدود.]]
5. $P_r=60-143.7=\mathbf{-83.7}$ dBm [[اخصم الفقد.]]
:::
!do hata
::: mcq
Q: For 2100 MHz you use... [[مع 2100 MHz تستخدم...]]
- Okumura-Hata
* Hata-COST 231
- only free space [[الفراغ الحر بس]]
- Erlang B
> Above 1500 MHz. [[فوق 1500 MHz.]]
Q: For 900 MHz in a city you use... [[مع 900 MHz في مدينة تستخدم...]]
* Okumura-Hata
- COST 231
- Friis only [[Friis بس]]
- Erlang B
> 150 to 1500 MHz. [[من 150 لـ 1500 MHz.]]
Q: In the Hata formula the distance is in... [[في قانون Hata المسافة بوحدة...]]
- m
* km
- miles [[ميل]]
- wavelengths [[أطوال موجية]]
> And the frequency is in MHz, the heights in m. [[والتردد MHz، والارتفاعات بالمتر.]]
:::

## Multiple access
!ar **الوصول المتعدد: إزاي ناس كتير تستخدم نفس الهوا**
### 1. The idea and the names [[الفكرة والأسماء]]
One tower, many phones, one piece of air. Multiple access is the rule that keeps the users apart. [[برج واحد، وموبايلات كتير، وهوا واحد. الوصول المتعدد (multiple access) هو القاعدة اللي بتفصل المستخدمين عن بعض.]]

::: sym
FDMA | Frequency division multiple access | الوصول المتعدد بتقسيم التردد
TDMA | Time division multiple access | الوصول المتعدد بتقسيم الزمن
CDMA | Code division multiple access | الوصول المتعدد بتقسيم الأكواد
OFDMA | Orthogonal frequency division multiple access | الوصول المتعدد بتقسيم التردد المتعامد
NOMA | Non-orthogonal multiple access | الوصول المتعدد غير المتعامد
FDD | Frequency division duplex: up and down on two frequencies | ازدواج بتقسيم التردد: الطالع والنازل على ترددين
TDD | Time division duplex: up and down in two times | ازدواج بتقسيم الزمن: الطالع والنازل في وقتين
:::
**Orthogonal** means that two signals do not disturb each other. [[**متعامد (orthogonal)** يعني إشارتين مش بيأثروا على بعض.]]
### 2. How each one separates the users [[كل طريقة بتفصلهم إزاي]]
Think of a rectangle: frequency on one side, time on the other. [[تخيل مستطيل: التردد على جنب والزمن على الجنب التاني.]]

1. **FDMA** cuts it into frequency stripes. Each user has his own frequency for the whole call. An empty stripe is wasted. [[**FDMA** بيقطعه شرايط تردد. كل مستخدم له تردد لوحده طول المكالمة. والشريط الفاضي ضايع.]]
2. **TDMA** cuts it into time stripes. All users have the same frequency, but they take turns. [[**TDMA** بيقطعه شرايط زمن. كلهم على نفس التردد، بس بالدور.]]
3. **CDMA** does not cut. Everybody uses everything, and each user has a **code**. All other users look like noise. [[**CDMA** مش بيقطع. كلهم بيستخدموا كل حاجة، وكل واحد له **كود**. والباقي يبان له زي الضوضاء.]]
4. **OFDMA** cuts in both directions into small tiles. The tower gives each user the tiles where his channel is good, and changes them every millisecond. [[**OFDMA** بيقطع في الاتجاهين لمربعات صغيرة. البرج يدي كل واحد المربعات اللي قناته فيها كويسة، ويغيرها كل 1 ms.]]
5. **NOMA** lets two users share one tile with different power. The receiver reads the strong one, subtracts it, then reads the weak one. [[**NOMA** بيخلي اتنين في نفس المربع بقدرتين مختلفتين. المستقبِل يقرا القوي، يطرحه، وبعدين يقرا الضعيف.]]

::: easy A room full of people
FDMA: every pair talks in its own room. TDMA: one room, everyone waits for a turn. CDMA: one room, all talk together, but every pair uses another language. OFDMA: many small rooms and short turns, given out again every millisecond. [[FDMA: كل اتنين في أوضة. TDMA: أوضة واحدة وبالدور. CDMA: أوضة واحدة وكلهم بيتكلموا، بس كل اتنين بلغة. OFDMA: أوض صغيرة كتير وأدوار قصيرة بتتوزع كل 1 ms.]]
:::
### 3. The table to learn [[الجدول اللي تحفظه]]
| | Separated by [[الفاصل بينهم]] | Price [[التمن]] | Used in [[مستخدم في]] |
|---|---|---|---|
| **FDMA** | frequency [[التردد]] | guard band [[مسافة أمان في التردد]] | 1G |
| **TDMA** | time slot [[الوقت]] | guard time [[مسافة أمان في الزمن]] | 2G, with FDMA [[مع FDMA]] |
| **CDMA** | **code** [[الكود]] | power control [[التحكم في القدرة]] | 3G |
| **OFDMA** | subcarriers **and** time [[الحوامل الفرعية والوقت]] | exact frequency and timing [[تردد وتوقيت مظبوطين]] | 4G |
| **NOMA** | **power** [[القدرة]] | a complex receiver [[مستقبِل معقد]] | after 4G [[بعد 4G]] |

GSM uses two together: carriers of 200 kHz (FDMA), each with 8 time slots (TDMA). [[GSM بيستخدم اتنين مع بعض: حوامل 200 kHz (يعني FDMA)، وكل حامل فيه 8 فترات زمنية (يعني TDMA).]]

**Do not mix up** multiple access (who shares the air) with duplex (up and down: FDD, TDD). [[**متلخبطش** بين الوصول المتعدد (مين بيشارك الهوا) والازدواج duplex (الطالع والنازل: FDD و TDD).]]
### 4. Count the users of a network [[عد مستخدمين الشبكة]]
Here $N$ is the cluster size and $R$ is the cell radius, as in Chapter 1a. [[هنا $N$ هي حجم المجموعة و $R$ نصف قطر الخلية، زي Chapter 1a.]]

::: ex Network capacity {Chapter 2, examples 1.1 and 1.2}
(a) GSM 900, 25 MHz, N = 7, 2000 clusters. (b) City of 15 × 10 km, R = 0.8 km, 750 channels, 8 slots, N = 3 or 7. How many users at the same time? [[كام مستخدم في نفس الوقت؟ (أ) شبكة GSM 900 فيها 2000 مجموعة. (ب) مدينة 15 × 10 km و 750 قناة، مرة N = 3 ومرة N = 7.]]
---
**(a)**

1. Carriers: $\dfrac{25}{0.2}-1=124$ (one is the guard) [[عدد الحوامل: 25 MHz على 200 kHz، ناقص واحد للحماية.]]
2. Per cell: $\dfrac{124}7=17.7$, down to $\mathbf{17}$ [[نصيب الخلية، وقرب لتحت.]]
3. Users of a cell: $17(8)=\mathbf{136}$, of a cluster: $136(7)=\mathbf{952}$ [[مستخدمين الخلية، وبعدين المجموعة.]]
4. Network: $952(2000)=\mathbf{1\,904\,000}$ [[الشبكة كلها.]]

**(b)**

1. City: $15(10)=150$ km². Cell: $2.6(0.8)^2=1.663$ km² [[مساحة المدينة ومساحة الخلية.]]
2. N = 3: $\dfrac{150}{3(1.663)}\approx\mathbf{30}$ clusters. Users of a cell: $\dfrac{750}3(8)=\mathbf{2000}$ [[N = 3: عدد المجموعات ومستخدمين الخلية.]]
3. Network: $750(8)(30)=\mathbf{180\,000}$ users [[الشبكة كلها مع N = 3.]]
4. N = 7: $\dfrac{150}{7(1.663)}=12.9$, up to $\mathbf{13}$ clusters. Users of a cell: $\dfrac{750}7(8)=857$ [[N = 7: عدد المجموعات ومستخدمين الخلية.]]
5. Network: $750(8)(13)=\mathbf{78\,000}$ users [[الشبكة كلها مع N = 7.]]
6. The smaller cluster serves more than twice the users. [[المجموعة الأصغر بتخدم أكتر من الضعف.]]

For N = 7 the slide writes 285 users per cell, but $\frac{750}7\times8=857$. [[السلايد كاتب 285 مستخدم للخلية مع N = 7، بس الصح 857.]]
:::
!end
::: mcq
Q: In CDMA the users share... [[في CDMA المستخدمين بيشاركوا...]]
* the same time and the same frequency [[نفس الوقت ونفس التردد]]
- only the time [[الوقت بس]]
- only the frequency [[التردد بس]]
- the same code [[نفس الكود]]
> The code separates them. [[الكود هو اللي بيفصلهم.]]
Q: 2G uses... [[الجيل التاني بيستخدم...]]
- CDMA
* FDMA with TDMA [[FDMA مع TDMA]]
- OFDMA
- NOMA
> 200 kHz carriers with 8 time slots. [[حوامل 200 kHz وكل واحد فيه 8 فترات زمنية.]]
Q: 4G in the downlink uses... [[4G في الوصلة النازلة بيستخدم...]]
- FDMA
- TDMA
- WCDMA
* OFDMA
> Subcarriers and time. [[حوامل فرعية ووقت.]]
:::

## Generations and the industry
!ar **أجيال المحمول وشركات المجال (حفظ خفيف)**
### 1. Each generation solves the last one's problem [[كل جيل بيحل مشكلة اللي قبله]]
1. **1G**: phone calls while moving. Analog voice, no security, few users, and no roaming because every country had another system. [[**1G:** مكالمات وانت ماشي. صوت analog، من غير أمان، ومستخدمين قليلين، ومن غير تجوال (roaming) لأن كل بلد ليها نظام.]]
2. **2G**: digital speech. Better quality, encryption, SMS, and the same GSM everywhere. Data was very slow. [[**2G:** صوت digital. جودة أحسن، وتشفير، و SMS، ونفس GSM في كل مكان. بس البيانات بطيئة جدا.]]
3. **2.5G and 2.75G**: packets. You pay for data, not for time, and the connection stays open. [[**2.5G و 2.75G:** بيانات في packets (حزم). بتدفع على البيانات مش على الوقت، والاتصال مفتوح.]]
4. **3G**: a wide radio channel with codes. Video calls and real Internet. [[**3G:** قناة عريضة بالأكواد. مكالمات فيديو وإنترنت حقيقي.]]
5. **4G**: only IP packets, OFDMA, small delay. Speech is an application (VoLTE). [[**4G:** كله IP، و OFDMA، وتأخير قليل. والصوت بقى تطبيق (VoLTE).]]
6. **5G**: very high speed, very small delay and very many devices, for example cars and machines. [[**5G:** سرعة عالية جدا، وتأخير قليل جدا، وأجهزة كتير جدا زي العربيات والماكينات.]]
### 2. Circuit or packet [[دائرة ولا حزم]]
**Circuit switching** keeps a line for you even when you are silent. **Packet switching** sends pieces only when there is something to send, so many users share the line. [[**تبديل الدوائر (circuit switching):** خط محجوز لك حتى وانت ساكت. **تبديل الحزم (packet switching):** يبعت قطع لما يبقى فيه حاجة تتبعت بس، فناس كتير تشارك الخط.]]
### 3. The table to learn [[الجدول اللي تحفظه]]
| | Year [[السنة]] | What [[إيه هو]] |
|---|---|---|
| 0G | 1960 | car phone, 40 kg, one big tower [[تليفون عربية وزنه 40 كجم وبرج واحد كبير]] |
| 1G | 1979 | analog voice, FM, FDMA, 30 kHz: AMPS, NMT, TACS [[صوت analog]] |
| 2G | 1992 | digital, circuit switched, GSM [[digital ودوائر]] |
| 2.5G, 2.75G | 1994 to 1998 | HSCSD, GPRS, EDGE |
| 3G | 1999 | UMTS, CDMA2000, 2 Mb/s |
| 4G | after 2006 | LTE, all IP [[كله IP]] |
| 5G | 2021 | 1 to 10 Gb/s, everything connected, cars [[كل حاجة متوصلة والعربيات]] |

**AMPS numbers:** uplink 824 to 849 MHz, downlink 869 to 894 MHz. 832 channels: 790 voice and 42 control. [[**أرقام AMPS:** الصاعد من 824 لـ 849 MHz، والنازل من 869 لـ 894 MHz. 832 قناة: 790 صوت و 42 تحكم.]]
### 4. What the letters mean [[الحروف دي معناها إيه]]
::: sym
AMPS | Advanced mobile phone system (1G, America) | نظام الهاتف المحمول المتقدم (أمريكا)
GSM | Global system for mobile communications (2G) | النظام العالمي للاتصالات المحمولة
HSCSD | High-speed circuit-switched data: several time slots for one user | بيانات دوائر عالية السرعة: كذا فترة زمنية لمستخدم واحد
GPRS | General packet radio service (2.5G) | خدمة حزم الراديو العامة
EDGE | Enhanced data rates for GSM evolution (2.75G) | معدلات بيانات محسنة لتطوير GSM
UMTS | Universal mobile telecommunications system (3G) | النظام العالمي للاتصالات المتنقلة
LTE | Long term evolution (4G) | التطور طويل المدى
VoLTE | Voice over LTE | الصوت فوق LTE
IP | Internet protocol | بروتوكول الإنترنت
:::
### 5. Who is who [[مين بيعمل إيه]]
| | What they do [[بيعملوا إيه]] | Examples [[أمثلة]] |
|---|---|---|
| **Operators** [[المشغلين]] | sell the service and give you the SIM [[بيبيعوا الخدمة ويدوك الـ SIM]] | Orange, Vodafone, Etisalat, WE |
| **Vendors** [[المصنعين]] | sell the equipment [[بيبيعوا الأجهزة]] | Huawei, Ericsson, Samsung, Nokia, ZTE |
| **Contractors** [[المقاولين]] | build towers, lay fibre, repair in emergencies [[يبنوا أبراج، ويمدوا ألياف، ويصلحوا الأعطال]] | |

**A cell site** has the base station (BTS), antennas, GPS for exact timing, batteries or a generator, and the **backhaul**, which is the link to the core network. [[**موقع الخلية (cell site)** فيه المحطة (BTS)، والهوائيات، و GPS للتوقيت المظبوط، وبطاريات أو مولد، والـ **backhaul** وهو الوصلة لقلب الشبكة.]]

**The network has three parts:** RSS (phones and base stations), NSS (switching) and OSS (operation). Chapter 3 opens each one. [[**الشبكة 3 أجزاء:** RSS (الموبايلات والمحطات)، و NSS (التحويل)، و OSS (التشغيل). Chapter 3 بيشرح كل واحد.]]
### 6. Extra details of the lecture [[تفاصيل زيادة من المحاضرة]]
- **0G (1960):** MTA in Sweden, with vacuum tubes. Transmitters reached 50 miles, with few channels. [[**0G:** نظام MTA في السويد، بصمامات مفرغة. الإرسال كان بيوصل 50 ميل، والقنوات قليلة.]]
- **1G (1979):** the first network was NTT in Japan. NMT was in the Nordic countries, TACS in the UK, AMPS in America. Martin Cooper of Motorola made the first handheld phone. Voice used FM, control used FSK. [[**1G:** أول شبكة NTT في اليابان. NMT في دول الشمال، و TACS في بريطانيا، و AMPS في أمريكا. Martin Cooper من Motorola عمل أول تليفون يتشال في الإيد. الصوت FM والتحكم FSK.]]
- **2G:** the GSM group started in 1982, and the first commercial network was in Germany in 1992. Other 2G systems: D-AMPS, and CDMA IS-95A with 9.6 or 14.4 kb/s. [[**2G:** مجموعة GSM بدأت 1982، وأول شبكة تجارية في ألمانيا 1992. أنظمة تانية: D-AMPS، و CDMA IS-95A.]]
- **2.5G:** WAP brought web pages to the phone, and location services began. IS-95B reached 115.2 kb/s. [[**2.5G:** WAP جاب صفحات الويب للموبايل، وبدأت خدمات الموقع. IS-95B وصل 115.2 kb/s.]]
- **3G (IMT-2000):** from 144 kb/s to more than 2 Mb/s. GSM became WCDMA (UMTS), and IS-95 became CDMA2000. Always on. [[**3G:** من 144 kb/s لأكتر من 2 Mb/s. GSM بقى WCDMA، و IS-95 بقى CDMA2000. والاتصال دايما شغال.]]
- **4G:** at least 100 Mb/s down and 50 Mb/s up, with voice over IP. [[**4G:** على الأقل 100 Mb/s نازل و 50 Mb/s طالع، والصوت فوق IP.]]
- **5G:** 1 to 10 Gb/s, Internet of Everything, cars that talk to each other, NOMA and millimetre waves. [[**5G:** من 1 لـ 10 Gb/s، وإنترنت كل شيء، وعربيات بتكلم بعض، و NOMA، وموجات مليمترية.]]
!end
::: mcq
Q: 1G was... [[الجيل الأول كان...]]
* analog voice with FDMA [[صوت analog مع FDMA]]
- digital voice with TDMA [[صوت digital مع TDMA]]
- packet data [[بيانات في حزم]]
- WCDMA
> AMPS, NMT, TACS.
Q: Ericsson and Huawei are... [[Ericsson و Huawei هما...]]
- operators [[مشغلين]]
* vendors [[مصنعين]]
- contractors [[مقاولين]]
- regulators [[جهات تنظيم]]
> They sell the equipment. [[بيبيعوا الأجهزة.]]
Q: The first generation with only packets (all IP) is... [[أول جيل كله حزم (IP بس) هو...]]
- 2G
- 2.5G
- 3G
* 4G
> LTE has no circuit-switched core. [[LTE مفيهوش قلب شبكة بالدوائر.]]
:::

=== lec3 | lectures | Chapter 3 | GSM (2G) | Chapter 3, 73 slides, and lectures 5 and 6 of the lectures folder
## Numbers to memorise
!ar **أرقام GSM اللي لازم تتحفظ**
### 1. How GSM shares the air [[GSM بيقسم الهوا إزاي]]
GSM joins FDMA and TDMA. [[GSM بيجمع بين FDMA و TDMA.]]

1. The band is cut into **carriers** of 200 kHz. This is FDMA. [[النطاق بيتقسم لـ **حوامل (carriers)** كل واحد 200 kHz. ده FDMA.]]
2. Each carrier is cut in time into **8 time slots**. This is TDMA. [[كل حامل بيتقسم في الزمن لـ **8 فترات زمنية (time slots)**. ده TDMA.]]
3. One user has one slot on one carrier, again and again. So one carrier serves **8 users**. [[المستخدم له فترة واحدة على حامل واحد، وبتتكرر. يعني الحامل الواحد بيخدم **8 مستخدمين**.]]

**Duplex is FDD.** Each carrier has a partner: uplink in the lower band and downlink in the higher band. The distance between the two is the **duplex distance**. It keeps the strong transmitted signal out of the phone's own receiver. [[**الازدواج FDD:** كل حامل له شريك: الصاعد في النطاق الأقل والنازل في النطاق الأعلى. الفرق بينهم اسمه **مسافة الازدواج (duplex distance)**. ده بيمنع إشارة الإرسال القوية تدخل على مستقبِل الموبايل نفسه.]]
### 2. The table to learn [[الجدول اللي تحفظه]]
Learn the column of P-GSM 900 first. [[احفظ عمود P-GSM 900 الأول.]]

| | P-GSM 900 | E-GSM 900 | DCS 1800 | PCS 1900 |
|---|---|---|---|---|
| Uplink (MHz) [[الصاعد]] | 890 to 915 | 880 to 915 | 1710 to 1785 | 1850 to 1910 |
| Downlink (MHz) [[النازل]] | 935 to 960 | 925 to 960 | 1805 to 1880 | 1930 to 1990 |
| Bandwidth [[عرض النطاق]] | 25 MHz | 35 | 75 | 60 |
| Duplex distance [[مسافة الازدواج]] | 45 MHz | 45 | 95 | 80 |
| Carriers [[عدد الحوامل]] | **124** | 174 | 374 | 299 |

| The same for all [[واحد للكل]] | Value [[القيمة]] |
|---|---|
| Carrier width [[عرض الحامل]] | 200 kHz |
| Users per carrier [[مستخدمين الحامل]] | 8 |
| Modulation [[التضمين]] | **GMSK** |
| Rate of a carrier [[سرعة الحامل]] | 270.833 kb/s |
| Speech [[الصوت]] | 13 kb/s |
| Data [[البيانات]] | 9.6 kb/s |
### 3. Where 124 comes from [[الـ 124 جاية منين]]
::: sym
$n$ | Number of the carrier, from 1 to 124 | رقم الحامل، من 1 لـ 124 | none
$f_{up}$ | Uplink frequency of this carrier | تردد الوصلة الصاعدة للحامل ده | MHz
$f_{down}$ | Downlink frequency of this carrier | تردد الوصلة النازلة للحامل ده | MHz
:::
1. $\dfrac{25\text{ MHz}}{200\text{ kHz}}=125$ carriers [[اقسم عرض النطاق على عرض الحامل.]]
2. One is left empty as a guard between GSM and its neighbours, so **124**. [[واحد بنسيبه فاضي حماية بين GSM وجيرانه، يبقى **124**.]]
3. $124\times8=992$ calls at the same time [[124 حامل × 8 فترات = 992 مكالمة في نفس الوقت.]]
4. Frequency of a carrier: $f_{up}=890+0.2n$ and $f_{down}=f_{up}+45$ [[تردد الحامل رقم $n$، والنازل أعلى بـ 45 MHz.]]
### 4. Why these choices [[ليه الاختيارات دي]]
- **900 or 1800?** 900 MHz reaches further and goes better through walls, so it covers the countryside. 1800 MHz has more carriers and smaller cells, so it serves the city. [[**900 ولا 1800؟** 900 MHz بيوصل أبعد وبيعدي من الحيطان أحسن، فبيغطي الريف. 1800 MHz حوامله أكتر وخلاياه أصغر، فبيخدم المدينة.]]
- **Why GMSK?** It sends 1 bit per symbol and the wave has a constant amplitude. So the amplifier works at full efficiency and saves the battery. GMSK means Gaussian minimum shift keying. [[**ليه GMSK؟** بيبعت bit واحد في الرمز، والموجة سعتها ثابتة. فالمكبر يشتغل بأعلى كفاءة ويوفر البطارية. GMSK يعني إزاحة دنيا بمرشح جاوسي.]]
- **Three kinds of security:** the SIM proves who you are (authentication), the algorithm A5 encrypts the air, and the TMSI hides your real number. [[**3 أنواع أمان:** الـ SIM بتثبت انت مين (authentication)، وخوارزمية A5 بتشفر الهوا، والـ TMSI بيخبي رقمك الحقيقي.]]

**Good:** secure and reliable voice, and roaming in the whole world. **Weak:** slow data, not good for multimedia. [[**الميزة:** صوت مؤمن ومضمون، وتجوال في العالم كله. **العيب:** بيانات بطيئة ومش مناسبة للوسائط.]]

The wavelength is about 33 cm for GSM 900 and 17 cm for GSM 1800. [[الطول الموجي حوالي 33 سم في GSM 900، و 17 سم في GSM 1800.]]
!end
::: mcq
Q: The width of one GSM carrier is... [[عرض حامل GSM الواحد...]]
- 25 kHz
- 45 MHz
* 200 kHz
- 5 MHz
> And it carries 8 users. [[وبيشيل 8 مستخدمين.]]
Q: P-GSM has how many carriers? [[P-GSM فيه كام حامل؟]]
- 8
* 124
- 174
- 1000
> 125 minus one guard carrier. [[125 ناقص حامل واحد للحماية.]]
Q: The uplink of GSM 900 is... [[الوصلة الصاعدة في GSM 900...]]
* 890 to 915 MHz [[من 890 لـ 915 MHz]]
- 935 to 960 MHz [[من 935 لـ 960 MHz]]
- 1710 to 1785 MHz [[من 1710 لـ 1785 MHz]]
- 1920 to 1980 MHz [[من 1920 لـ 1980 MHz]]
> The phone uses the lower band. [[الموبايل بيستخدم النطاق الأقل.]]
:::

## Time structure
!ar **تقسيم الزمن في GSM**
### 1. The words [[الكلمات]]
::: sym
Slot | Time slot: the short time in which one phone sends | الفترة الزمنية: الوقت القصير اللي موبايل واحد بيبعت فيه | 0.577 ms
Burst | The piece of signal that fills one slot | الدفقة: قطعة الإشارة اللي بتملا الفترة | 156.25 bits
Frame | 8 slots, one turn for everybody | الإطار: 8 فترات، دور لكل واحد | 4.615 ms
Multiframe | 26 frames | الإطار المتعدد: 26 إطار | 120 ms
$R$ | Bit rate of one carrier | سرعة الحامل الواحد | kb/s
:::
### 2. Inside one burst [[جوه الـ burst الواحد]]
!fig burst | The normal burst: 156.25 bits in 577 µs.
!ar الـ burst العادي: 156.25 bit في 577 µs.

| Part [[الجزء]] | Bits [[عدد الـ bits]] | Job [[الشغل]] |
|---|---|---|
| **Data** [[بيانات]] | 2 × 57 | encrypted speech or data [[صوت أو بيانات مشفرة]] |
| **Training sequence** [[تسلسل التدريب]] | 26 | known bits: the receiver learns the channel and removes **multipath** [[bits معروفة: المستقبِل يتعلم القناة ويشيل تعدد المسارات]] |
| **Stealing flag** [[علامة السرقة]] | 2 × 1 | says if this half was taken for an urgent message (**FACCH**) [[بتقول هل النص ده اتاخد لرسالة مستعجلة]] |
| **Tail** [[الذيل]] | 2 × 3 | always zeros, mark the start and the end [[أصفار دايما، علامة البداية والنهاية]] |
| **Guard period** [[فترة الحماية]] | 8.25 | about 30 µs of silence, so that bursts of two phones do not overlap [[حوالي 30 µs سكوت، عشان موبايلين ميدخلوش على بعض]] |

Add them: $2(57)+26+2(1)+2(3)+8.25=156.25$ bits. Without the guard, 148 bits are sent in 546 µs. [[اجمعهم: 156.25 bit. ومن غير الحماية، 148 bit بيتبعتوا في 546 µs.]]

The training bits are in the middle, so that no data bit is far from them. [[الـ training في النص عشان مفيش bit بيانات يبقى بعيد عنه.]]

**Timing advance.** A far phone hears the tower later, and its answer comes back later again. So the tower tells it to send earlier. With this, the guard period can stay small. [[**تقديم التوقيت (timing advance):** الموبايل البعيد بيسمع البرج متأخر، ورده بيوصل متأخر كمان. فالبرج يقوله ابعت بدري شوية. وكده فترة الحماية تفضل صغيرة.]]
### 3. The speed [[السرعة]]
::: rule Speed
$$R=\frac{156.25}{0.5769\text{ ms}}=270.833\text{ kb/s}\qquad\text{per user}=\frac{270.833}8=33.854\text{ kb/s}$$
Frame = 8 slots = 1250 bits = **4.615 ms**. Multiframe = 26 frames = **120 ms** (51 frames for the broadcast channels). [[الإطار = 8 فترات = 1250 bit. والإطار المتعدد = 26 إطار (و 51 إطار لقنوات الإذاعة).]]
:::
In the 26 frames, 24 carry speech, one carries the slow control channel (SACCH), and one is empty so that the phone can listen to neighbour cells. [[في الـ 26 إطار: 24 للصوت، وواحد لقناة التحكم البطيئة (SACCH)، وواحد فاضي عشان الموبايل يسمع الخلايا اللي جنبه.]]

::: easy The numbers are one chain
You only need two numbers: 156.25 bits and 0.577 ms. Divide them: the rate. Times 8: the frame. Times 26 frames: the multiframe of 120 ms. Everything else follows. [[محتاج رقمين بس: 156.25 bit و 0.577 ms. اقسمهم: السرعة. اضرب الزمن × 8: الإطار. والإطار × 26: الـ 120 ms.]]
:::
### 4. From your voice to the air [[من صوتك لحد الهوا]]
| Step [[الخطوة]] | What it does [[بيعمل إيه]] | Rate after it [[السرعة بعده]] |
|---|---|---|
| 1. Speech encoder [[مشفر الصوت]] | turns the voice into few bits [[يحول الصوت لـ bits قليلة]] | **13** kb/s |
| 2. Channel encoder [[مشفر القناة]] | adds protection bits [[يزود bits حماية]] | **22.8** kb/s |
| 3. Interleaver [[المبدّل]] | spreads neighbour bits over many bursts [[يفرق الـ bits اللي جنب بعض على bursts كتير]] | 22.8 kb/s |
| 4. Ciphering [[التشفير السري]] | hides the bits from others [[يخبي الـ bits عن الناس]] | 22.8 kb/s |
| 5. Burst assembly [[تجميع الـ burst]] | adds training, flags, tail and guard [[يزود training و flags و tail و guard]] | **33.85** kb/s |
| 6. Modulator [[المضمّن]] | puts 8 users on the carrier [[يحط 8 مستخدمين على الحامل]] | **270.83** kb/s |

The receiver does the same steps in reverse order. [[المستقبِل بيعمل نفس الخطوات بالعكس.]]

**Why interleaving?** If one burst is lost, each word loses only a few bits, and the channel code can repair them. [[**ليه التبديل (interleaving)؟** لو burst ضاع، كل كلمة تخسر bits قليلة بس، وكود القناة يقدر يصلحها.]]
### 5. Power classes [[فئات القدرة]]
| Class of the phone [[فئة الموبايل]] | GSM 900 | GSM 1800, 1900 |
|---|---|---|
| 1 | 2 W (33 dBm) | 1 W (30 dBm) |
| 2 | 0.8 W (29 dBm) | 0.25 W (24 dBm) |
| 3 | 0.25 W (24 dBm) | |
| 4 | 0.13 W (21 dBm) | |

More power gives more range, but it empties the battery and disturbs other cells. [[قدرة أكتر يعني مدى أبعد، بس بتخلص البطارية وبتشوش على الخلايا التانية.]]

The base station has 8 classes for GSM 900, from 2.5 to 320 W. It changes its power in steps of **2 dB**: at least 6 steps for the coverage, and up to 15 steps for downlink power control. [[البرج له 8 فئات في GSM 900، من 2.5 لـ 320 W. وبيغير قدرته بخطوات **2 dB**: على الأقل 6 خطوات للتغطية، ولحد 15 خطوة للتحكم في القدرة.]]
!end
!app slots
!do burst
::: mcq
Q: The training sequence is used to... [[الـ training sequence بيستخدم عشان...]]
- encrypt [[يشفر]]
* estimate the channel and equalise multipath [[يقدّر القناة ويشيل تعدد المسارات]]
- mark the end [[يعلّم على النهاية]]
- carry speech [[يشيل الصوت]]
> 26 known bits. [[26 bit معروفين.]]
Q: One GSM frame lasts... [[إطار GSM الواحد مدته...]]
- 577 µs
* 4.615 ms
- 10 ms
- 120 ms
> 8 slots of 0.577 ms. [[8 فترات كل واحدة 0.577 ms.]]
Q: The guard period is there so that... [[فترة الحماية موجودة عشان...]]
* bursts of different phones do not overlap [[bursts الموبايلات المختلفة متدخلش على بعض]]
- the speech is encrypted [[الصوت يتشفر]]
- the battery charges [[البطارية تشحن]]
- the phone can roam [[الموبايل يعمل تجوال]]
> The phones are at different distances. [[الموبايلات على مسافات مختلفة.]]
:::

## Architecture (learn this drawing)
!ar **بناء الشبكة (الرسمة دي بتيجي)**
### 1. Learn the path first [[احفظ الطريق الأول]]
!fig gsm | Three subsystems. The blocks talk through the Um, Abis and A interfaces.
!ar 3 أنظمة فرعية. والمربعات بتكلم بعض عن طريق Um و Abis و A.

1. The phone (**MS**) talks to the tower (**BTS**). This link is **Um**, the air. [[الموبايل (**MS**) بيكلم البرج (**BTS**). الوصلة دي اسمها **Um**، وهي الهوا.]]
2. The BTS talks to its manager, the **BSC**. This link is **Abis**. [[الـ BTS بيكلم مديره **BSC**. الوصلة دي اسمها **Abis**.]]
3. The BSC talks to the exchange, the **MSC**. This link is **A**. [[الـ BSC بيكلم السنترال **MSC**. الوصلة دي اسمها **A**.]]
4. The MSC goes out through the gate, the **GMSC**, to the landline network **PSTN**. [[الـ MSC بيخرج من البوابة **GMSC** للشبكة الأرضية **PSTN**.]]
5. Hang the databases on the MSC: **HLR, VLR, AuC, EIR**. [[علّق قواعد البيانات على الـ MSC: **HLR و VLR و AuC و EIR**.]]
### 2. The three subsystems [[الأنظمة التلاتة]]
::: sym
RSS | Radio subsystem: the phones and the BSS | نظام الراديو: الموبايلات والـ BSS
BSS | Base station subsystem: BTS, BSC and TRAU | نظام المحطات: BTS و BSC و TRAU
NSS | Network and switching subsystem: MSC, GMSC, HLR, VLR, AuC, EIR | نظام الشبكة والتحويل: السنترالات وقواعد البيانات
OSS | Operation subsystem: the OMC | نظام التشغيل: فيه الـ OMC
:::
**NSS + OSS = core network.** [[**NSS + OSS = قلب الشبكة (core network).**]]
### 3. Every block: name and job [[كل مربع: اسمه وشغلته]]
::: sym
MS | Mobile station: the phone. It is ME + SIM | المحطة المتنقلة: الموبايل. وهو ME + SIM
ME | Mobile equipment: the device. It has the IMEI | الجهاز نفسه. جواه الـ IMEI
SIM | Subscriber identity module: the card. It has the IMSI | وحدة هوية المشترك: الشريحة. جواها الـ IMSI
BTS | Base transceiver station: the radio of one cell | محطة الإرسال والاستقبال: راديو الخلية
BSC | Base station controller: manages many BTSs, channels, power and handover | متحكم المحطات: بيدير كذا BTS والقنوات والقدرة والنقل
TRAU | Transcoder and rate adaptation unit: changes speech between 64 and 13 kb/s | وحدة تحويل الترميز: بتحول الصوت بين 64 و 13 kb/s
MSC | Mobile switching centre: switching, routing, paging, handover, billing | مركز تحويل المحمول: تحويل وتوجيه ونداء ونقل وفواتير
GMSC | Gateway MSC: the gate to other networks | البوابة للشبكات التانية
PSTN | Public switched telephone network: the landlines | شبكة التليفونات الأرضية
HLR | Home location register: the permanent file of every subscriber | سجل الموقع الأصلي: الملف الدايم لكل مشترك
VLR | Visitor location register: a temporary copy for the phones in this area | سجل الزوار: نسخة مؤقتة للموبايلات اللي في المنطقة
AuC | Authentication centre: the secret key Ki and the algorithms A3 and A8 | مركز التحقق: المفتاح السري Ki وخوارزميات A3 و A8
EIR | Equipment identity register: lists of IMEI numbers | سجل هوية الأجهزة: كشوف أرقام الـ IMEI
OMC | Operation and maintenance centre: faults, settings, software, statistics | مركز التشغيل والصيانة: أعطال وإعدادات وبرامج وإحصائيات
:::
::: easy A company with reception desks
BTS = the microphone at the door. BSC = the shift manager of many doors. MSC = the switchboard. HLR = the head office file about you. VLR = the visitor book of this branch. EIR = the list of stolen phones. GMSC = the main gate to other companies. [[الـ BTS هو المايك على الباب. الـ BSC مدير كذا باب. الـ MSC هو السنترال. الـ HLR ملفك الأصلي في الإدارة. الـ VLR دفتر زوار الفرع. الـ EIR كشف الموبايلات المسروقة. الـ GMSC البوابة للشركات التانية.]]
:::
### 4. HLR against VLR, the favourite question [[الفرق بين HLR و VLR، السؤال المفضل]]
| | HLR | VLR |
|---|---|---|
| **How many** [[كام واحد]] | one for the network [[واحد للشبكة كلها]] | one for each MSC area [[واحد لكل منطقة MSC]] |
| **Data** [[البيانات]] | **permanent** [[دايمة]] | **temporary** copy [[نسخة مؤقتة]] |
| **Holds** [[جواه]] | IMSI, MSISDN, services, current VLR and MSC, authentication data [[IMSI و MSISDN وخدماتك، وانت فين دلوقتي، وبيانات التحقق]] | TMSI, LAI, services, idle or busy [[TMSI و LAI وخدماتك، وفاضي ولا مشغول]] |
| **Why** [[ليه]] | the master file: it routes calls and SMS to you [[الملف الأصلي: بيوصل لك المكالمات والرسايل]] | quick answers near the user [[رد سريع قريب من المستخدم]] |

1. You enter a new MSC area. [[تدخل منطقة MSC جديدة.]]
2. The VLR of this area copies your file from the HLR. [[الـ VLR بتاع المنطقة ينسخ ملفك من الـ HLR.]]
3. Each call then asks the near VLR, not the far HLR. [[كل مكالمة بعد كده تسأل الـ VLR القريب، مش الـ HLR البعيد.]]
4. You leave, and the copy is deleted. [[تمشي، والنسخة تتمسح.]]
### 5. How authentication works [[التحقق بيحصل إزاي]]
::: sym
Ki | Secret key, in the SIM and in the AuC. It never goes over the air | المفتاح السري، في الـ SIM وفي الـ AuC. عمره ما بيتبعت في الهوا
RAND | Random number from the network | رقم عشوائي من الشبكة
SRES | Signed response: the answer to the RAND | الرد الموقّع: الإجابة على RAND
Kc | Key for encrypting the call | مفتاح تشفير المكالمة
A3, A8, A5 | Algorithms: A3 makes SRES, A8 makes Kc, A5 encrypts | خوارزميات: A3 بيعمل SRES، و A8 بيعمل Kc، و A5 بيشفر
:::
1. The network sends RAND to the phone. [[الشبكة تبعت RAND للموبايل.]]
2. Both sides calculate SRES from RAND and Ki with A3. [[الطرفين يحسبوا SRES من RAND و Ki بـ A3.]]
3. The phone sends its SRES. If the two are equal, you are real. [[الموبايل يبعت SRES بتاعه. لو الاتنين زي بعض يبقى انت حقيقي.]]
4. Both sides make Kc with A8, and A5 encrypts the call with it. [[الطرفين يعملوا Kc بـ A8، و A5 يشفر المكالمة بيه.]]

The three values RAND, SRES and Kc are the **triplet**. The AuC makes it when the VLR asks. [[التلات قيم RAND و SRES و Kc اسمهم **triplet (الثلاثية)**. الـ AuC بيعملهم لما الـ VLR يطلب.]]

**EIR** checks the device, not the person. **White list**: valid. **Black list**: stolen and barred. **Grey list**: watched. [[الـ **EIR** بيتأكد من الجهاز مش من الشخص. **القائمة البيضا:** سليم. **السودا:** مسروق وممنوع. **الرمادي:** تحت المراقبة.]]
### 6. The jobs in full [[الشغل بالتفصيل]]
- **BTS, eight jobs:** channel coding with interleaving, ciphering, building the burst, modulation, power control, timing advance, frequency hopping, synchronisation. [[**BTS، 8 شغلانات:** تشفير القناة والتبديل، والتشفير السري، وبناء الـ burst، والتضمين، والتحكم في القدرة، وتقديم التوقيت، والقفز الترددي، والتزامن.]]
- **BSC:** gives and takes radio channels, handover between its BTSs, power and timing advance, switches traffic between BTS and MSC, watches the links, measures the traffic. [[**BSC:** يدي القنوات وياخدها، والنقل بين أبراجه، والقدرة والتوقيت، وتحويل الحركة بين BTS و MSC، ومراقبة الوصلات، وقياس الحركة.]]
- **Why is there a BSC?** Handovers between two cells of the same BSC are done there, so the MSC is not disturbed. [[**ليه فيه BSC؟** النقل بين خليتين على نفس الـ BSC بيخلص عنده، فمش بيشغل الـ MSC.]]
- **TRAU:** the MSC is a normal telephone exchange with 64 kb/s, but the radio has 13 or 6.5 kb/s. Signalling passes without change. [[**TRAU:** الـ MSC سنترال عادي بـ 64 kb/s، لكن الراديو 13 أو 6.5 kb/s. والإشارات التحكمية بتعدي زي ما هي.]]
- **MSC:** switching and routing, signalling with other MSCs, paging, call forwarding, handover between BSCs, charging, traffic measurement. [[**MSC:** تحويل وتوجيه، وإشارات مع MSC تاني، والنداء، وتحويل المكالمات، والنقل بين الـ BSCs، والحساب، وقياس الحركة.]]
- **OMC:** fault, configuration, software, security and performance management. OMC-B looks after the BSS, OMC-S after the switching part. [[**OMC:** إدارة الأعطال والإعدادات والبرامج والأمان والأداء. الـ OMC-B للـ BSS، والـ OMC-S لجزء التحويل.]]
!end
!app build gsm
::: mcq
Q: Which database is there only once per network? [[أنهي قاعدة بيانات موجودة مرة واحدة في الشبكة؟]]
- VLR
* HLR
- BSC
- BTS
> The VLR is one per MSC area. [[الـ VLR واحد لكل منطقة MSC.]]
Q: A stolen phone is blocked by its... [[الموبايل المسروق بيتقفل عن طريق...]]
- IMSI in the HLR [[IMSI في الـ HLR]]
* IMEI in the EIR [[IMEI في الـ EIR]]
- TMSI in the VLR [[TMSI في الـ VLR]]
- MSISDN in the MSC [[MSISDN في الـ MSC]]
> Black list. [[القائمة السودا.]]
Q: The interface between BTS and BSC is... [[الوصلة بين BTS و BSC اسمها...]]
- Um
* Abis
- A
- Iub
> Um is the air, A goes to the MSC. [[الـ Um هو الهوا، والـ A رايح للـ MSC.]]
Q: Which block changes speech between 64 and 13 kb/s? [[أنهي مربع بيحول الصوت بين 64 و 13 kb/s؟]]
- BTS
* TRAU
- HLR
- EIR
> The MSC works like a telephone exchange with 64 kb/s. [[الـ MSC شغال زي سنترال التليفونات بـ 64 kb/s.]]
:::

## Identities
!ar **أرقام الهوية: الشخص والجهاز والمكان**
### 1. What needs a number [[إيه اللي محتاج رقم]]
Three different things need a number: the **person** (the SIM), the **device**, and the **place**. [[3 حاجات مختلفة محتاجة رقم: **الشخص** (الشريحة)، و**الجهاز**، و**المكان**.]]
### 2. The numbers and their names [[الأرقام وأساميها]]
::: sym
IMSI | International mobile subscriber identity: the name of the SIM inside the network. You never dial it | هوية المشترك الدولية: اسم الشريحة جوه الشبكة. عمرك ما بتطلبه
MSISDN | Mobile subscriber ISDN number: the number people dial | رقم المشترك: الرقم اللي الناس بتطلبه
TMSI | Temporary mobile subscriber identity: sent over the air in place of the IMSI, so nobody can follow you | هوية مؤقتة: بتتبعت في الهوا بدل الـ IMSI عشان محدش يتتبعك
IMEI | International mobile equipment identity: the serial number of the device. `*#06#` shows it | هوية الجهاز الدولية: الرقم المسلسل للجهاز. بيظهر بـ `*#06#`
MSRN | Mobile station roaming number: a temporary number to route one call to the MSC where you are | رقم التجوال: رقم مؤقت يوصل مكالمة واحدة للـ MSC اللي انت عنده
LAI | Location area identity: names a group of cells | هوية منطقة الموقع: اسم مجموعة خلايا
CGI | Cell global identity: names one cell | هوية الخلية العالمية: اسم خلية واحدة
:::
### 3. The small parts [[الأجزاء الصغيرة]]
::: sym
MCC | Mobile country code: 3 digits | كود الدولة للمحمول: 3 أرقام
MNC | Mobile network code: 2 digits, the operator | كود الشبكة: رقمين، الشركة
MSIN | Mobile subscriber identification number: 10 digits | رقم تعريف المشترك: 10 أرقام
CC | Country code for telephone calls | كود الدولة للمكالمات
NDC | National destination code: the operator in the phone number | كود الشركة في رقم التليفون
SN | Subscriber number. In the IMEI it means serial number | رقم المشترك. وفي الـ IMEI يعني الرقم المسلسل
LAC | Location area code | كود منطقة الموقع
CI | Cell identity | رقم الخلية
TAC | Type allocation code: 8 digits, type and maker of the phone | كود النوع: 8 أرقام، نوع الموبايل والمصنع
CD | Check digit: 1 digit | رقم التأكد: رقم واحد
:::
### 4. Build the numbers [[كوّن الأرقام]]
::: rule Build the numbers
$$\text{IMSI}=\text{MCC}+\text{MNC}+\text{MSIN}\qquad\text{digits: }3+2+10$$
$$\text{MSISDN}=\text{CC}+\text{NDC}+\text{SN}$$
$$\text{LAI}=\text{MCC}+\text{MNC}+\text{LAC}\qquad\text{CGI}=\text{LAI}+\text{CI}$$
$$\text{IMEI}=\text{TAC}+\text{SN}+\text{CD}\qquad\text{digits: }8+6+1=15$$
Here + means: write the parts one after the other. It is not addition. [[علامة + هنا يعني رص الأجزاء ورا بعض، مش جمع.]]
:::
| Egypt [[مصر]] | MCC | MNC | CC | NDC |
|---|---|---|---|---|
| Orange | 602 | 01 | 20 | 12 |
| Vodafone | 602 | 02 | 20 | 10 |
| Etisalat | 602 | 03 | 20 | 11 |

Other MCC: Germany 262, Canada 302, UAE 424. Other CC: Germany 49, USA 1, UK 44. [[أكواد MCC تانية: ألمانيا 262، كندا 302، الإمارات 424. وأكواد CC: ألمانيا 49، أمريكا 1، بريطانيا 44.]]

::: watch MCC or CC?
Both mean the country. MCC is for mobile networks (Egypt 602). CC is for telephone calls (Egypt 20). [[الاتنين معناهم الدولة. الـ MCC لشبكات المحمول (مصر 602)، والـ CC للمكالمات (مصر 20).]]
:::
**Why two numbers, IMSI and MSISDN?** You can change your SIM and keep your phone number. Only the link between the two in the HLR changes. [[**ليه رقمين، IMSI و MSISDN؟** عشان تقدر تغير الشريحة وتفضل بنفس رقمك. اللي بيتغير هو الربط بينهم في الـ HLR.]]
### 5. The areas, large to small [[المناطق من الكبير للصغير]]
!fig areas | Each box is inside the next one.
!ar كل مربع جوه المربع الأكبر منه.

| Area [[المنطقة]] | Named by [[اسمها بـ]] | Note [[ملاحظة]] |
|---|---|---|
| **National** [[الدولة]] | MCC, CC | one country [[دولة واحدة]] |
| **PLMN** [[شبكة شركة واحدة]] | MNC, NDC | one operator [[شركة واحدة]] |
| **MSC/VLR area** [[منطقة MSC]] | its address in the HLR [[عنوانها في الـ HLR]] | a base station belongs to one MSC only [[البرج تابع لـ MSC واحد بس]] |
| **Location area** [[منطقة الموقع]] | LAC, LAI | about 30 cells. From one cell up to the whole MSC area [[حوالي 30 خلية. من خلية واحدة لحد منطقة الـ MSC كلها]] |
| **Cell** [[الخلية]] | CI, CGI | one BTS [[برج واحد]] |

PLMN means public land mobile network. [[PLMN يعني شبكة المحمول الأرضية العامة.]]

1. While you do nothing, the network knows your location area, not your cell. [[وانت مش بتعمل حاجة، الشبكة عارفة منطقة الموقع بتاعتك، مش الخلية.]]
2. You enter a new location area: the phone reports it. This is a **location update**, and the VLR is updated. [[تدخل منطقة جديدة: الموبايل يبلغ. ده اسمه **تحديث الموقع (location update)**، والـ VLR بيتحدث.]]
3. You enter a new VLR area: the HLR is updated too. [[تدخل منطقة VLR جديدة: الـ HLR بيتحدث كمان.]]
4. A call comes: the network calls you in all cells of the area. This is **paging**. [[تيجي مكالمة: الشبكة تنادي عليك في كل خلايا المنطقة. ده اسمه **النداء (paging)**.]]

Large areas mean more paging. Small areas mean more updates. [[منطقة كبيرة يعني نداء أكتر. منطقة صغيرة يعني تحديثات أكتر.]]
### 6. What is inside the SIM [[إيه اللي جوه الـ SIM]]
| Kind [[النوع]] | Data [[البيانات]] |
|---|---|
| **Permanent** [[دايم]] | IMSI, Ki, MSISDN |
| **Temporary** [[مؤقت]] | TMSI, LAI, CGI |
| **Services** [[خدمات]] | language, phone book, service numbers [[اللغة ودليل الأسماء وأرقام الخدمة]] |

A phone with two SIMs has two IMEIs. [[الموبايل اللي بشريحتين له رقمين IMEI.]]
!end
::: q Try it: build the numbers
Vodafone Egypt: MCC 602, MNC 02, CC 20, NDC 10. MSIN 1234567890, subscriber number 12345678, location area code 25. Write IMSI, MSISDN, LAI, and the CGI for cell 7. [[اكتب IMSI و MSISDN و LAI، والـ CGI للخلية رقم 7.]]
!hint Write the parts one after the other in the right order.
!ar رص الأجزاء ورا بعض بالترتيب الصح.
---
1. IMSI = 602 02 1234567890 → **602021234567890** (15 digits) [[MCC وبعدين MNC وبعدين MSIN. 15 رقم.]]
2. MSISDN = 20 10 12345678 → **201012345678** [[CC وبعدين NDC وبعدين رقم المشترك.]]
3. LAI = 602 02 25 → **6020225** [[MCC وبعدين MNC وبعدين LAC.]]
4. CGI = LAI + CI → **6020225 7** [[الـ LAI وبعده رقم الخلية.]]
:::
!do ids
::: mcq
Q: LAI is made of... [[الـ LAI بيتكون من...]]
- CC + NDC + SN
* MCC + MNC + LAC
- MCC + MNC + MSIN
- TAC + SN + CD
> Add CI and you get the CGI. [[زود CI يبقى CGI.]]
Q: The number you dial is the... [[الرقم اللي بتطلبه اسمه...]]
- IMSI
* MSISDN
- IMEI
- TMSI
> CC + NDC + SN.
Q: TMSI is used to... [[الـ TMSI بيستخدم عشان...]]
* hide the real identity on the air [[يخبي الهوية الحقيقية في الهوا]]
- find a stolen phone [[يلاقي موبايل مسروق]]
- count the bill [[يحسب الفاتورة]]
- choose the frequency [[يختار التردد]]
> It is temporary and changes. [[مؤقت وبيتغير.]]
:::

## Call sequences
!ar **خطوات المكالمة بالترتيب**
### 1. Two questions decide everything [[سؤالين بيحددوا كل حاجة]]
Every call to a mobile answers two questions. [[أي مكالمة لموبايل بتجاوب على سؤالين.]]

1. **Where is he?** Ask the HLR. The answer is an MSC area. [[**هو فين؟** اسأل الـ HLR. الإجابة منطقة MSC.]]
2. **Is he there now?** Page the whole location area. [[**هو هناك دلوقتي؟** نادي في منطقة الموقع كلها.]]

Learn these two and you can write the sequence in any direction. [[احفظ السؤالين دول وتكتب الخطوات في أي اتجاه.]]
### 2. Landline to mobile [[من أرضي لموبايل]]
1. The landline network (PSTN) sees the number and sends the call to the **GMSC**. [[الشبكة الأرضية (PSTN) تشوف الرقم وتبعت المكالمة للـ **GMSC**.]]
2. The GMSC asks the **HLR**: where is this MSISDN? The message is called "send routing information". [[الـ GMSC يسأل الـ **HLR**: الرقم ده فين؟ الرسالة اسمها "send routing information".]]
3. The HLR asks the **VLR** of that area. It gives a temporary number, the **MSRN**. [[الـ HLR يسأل الـ **VLR** بتاع المنطقة، فيدي رقم مؤقت اسمه **MSRN**.]]
4. With the MSRN the GMSC connects the call to the right **MSC**. [[بالـ MSRN، الـ GMSC يوصل المكالمة للـ **MSC** الصح.]]
5. The MSC asks its VLR for the location area and the TMSI. [[الـ MSC يسأل الـ VLR عن منطقة الموقع والـ TMSI.]]
6. All towers of the area send a **paging** message on the PCH. [[كل أبراج المنطقة تبعت رسالة **نداء** على PCH.]]
7. The phone answers on the **RACH** and gets a channel on the **AGCH**. [[الموبايل يرد على **RACH** وياخد قناة على **AGCH**.]]
8. Authentication and ciphering on the **SDCCH**. [[التحقق والتشفير على **SDCCH**.]]
9. The phone rings, a traffic channel **TCH** is given, and you talk. [[الموبايل يرن، وتتاخد قناة كلام **TCH**، وتتكلموا.]]

The next part explains the channels PCH, RACH, AGCH, SDCCH and TCH. [[الجزء اللي بعد ده بيشرح القنوات PCH و RACH و AGCH و SDCCH و TCH.]]
### 3. Mobile to mobile [[من موبايل لموبايل]]
A is the caller. B is the one he calls. [[A هو اللي بيتصل، و B هو اللي بيتصلوا بيه.]]

1. A dials. The request goes to the BTS. [[A يطلب الرقم، والطلب يروح للـ BTS.]]
2. BTS → BSC → MSC-A. [[من BTS لـ BSC لـ MSC-A.]]
3. MSC-A looks at the number. B is not here, so it asks the **HLR**. [[الـ MSC-A يبص على الرقم. B مش عنده، فيسأل الـ **HLR**.]]
4. The HLR answers which VLR knows B. [[الـ HLR يقول مين الـ VLR اللي عارف B.]]
5. That VLR gives the roaming number, the **MSRN**. [[الـ VLR ده يدي رقم التجوال **MSRN**.]]
6. The call goes to MSC-B, which asks its VLR for the state of B. [[المكالمة تروح لـ MSC-B، ويسأل الـ VLR عن حالة B.]]
7. **Paging** of B through the BSCs and BTSs. [[**نداء** على B عن طريق الـ BSCs والـ BTSs.]]
8. B answers, and MSC-B sets up a traffic channel. [[B يرد على النداء، و MSC-B يجهز قناة كلام.]]
9. B rings, and A hears the tone. [[B يرن، و A يسمع النغمة.]]
10. B picks up: they talk. [[B يفتح ويتكلموا.]]
11. One hangs up. The MSC releases the channels and writes the bill. [[واحد يقفل. الـ MSC يفضي القنوات ويكتب الفاتورة.]]
### 4. Mobile to landline [[من موبايل لأرضي]]
No search is needed, because a landline does not move. [[مش محتاجين بحث، لأن الأرضي مش بيتحرك.]]

1. MS → BTS. [[من الموبايل للبرج.]]
2. BTS → BSC. [[من البرج للـ BSC.]]
3. The MSC checks authentication, balance and free resources. [[الـ MSC يتأكد من الهوية والرصيد والقنوات الفاضية.]]
4. MSC → GMSC. [[من الـ MSC للبوابة.]]
5. GMSC → PSTN → local exchange. [[من البوابة للشبكة الأرضية للسنترال المحلي.]]
6. The landline rings. [[الأرضي يرن.]]
7. They talk, then everything is released. [[يتكلموا، وبعدين كل حاجة تتفضى.]]
!end
!app call
::: mcq
Q: A landline calls a mobile. Which block asks the HLR? [[تليفون أرضي بيتصل بموبايل. مين بيسأل الـ HLR؟]]
- BSC
- VLR
* GMSC
- BTS
> The gate asks where the subscriber is. [[البوابة بتسأل المشترك فين.]]
Q: Paging is sent in... [[النداء (paging) بيتبعت في...]]
- one cell [[خلية واحدة]]
* the whole location area [[منطقة الموقع كلها]]
- the whole network [[الشبكة كلها]]
- the next country [[الدولة اللي جنبنا]]
> The network knows the area, not the cell. [[الشبكة عارفة المنطقة مش الخلية.]]
Q: The MSRN is... [[الـ MSRN هو...]]
* a temporary number to route the call to the visited MSC [[رقم مؤقت يوصل المكالمة للـ MSC اللي انت عنده]]
- the serial number of the phone [[الرقم المسلسل للموبايل]]
- the number of the SIM [[رقم الشريحة]]
- a frequency [[تردد]]
> The VLR gives it. [[الـ VLR هو اللي بيديه.]]
:::

## Channels
!ar **القنوات: الطريق والبضاعة**
### 1. Physical and logical [[قناة مادية وقناة منطقية]]
**Physical channel:** one time slot on one carrier. It is a lorry that leaves every 4.615 ms. [[**القناة المادية (physical):** فترة زمنية على حامل. زي عربية نقل بتطلع كل 4.615 ms.]]

**Logical channel:** what is inside the slot today. It is the load of the lorry. [[**القناة المنطقية (logical):** اللي جوه الفترة النهارده. زي بضاعة العربية.]]
### 2. The four groups [[الأربع مجموعات]]
!fig gsmch | The logical channel tree.
!ar شجرة القنوات المنطقية.

1. **TCH**, traffic channels: your speech. [[**TCH** قنوات الحركة: كلامك.]]
2. **BCH**, broadcast channels: from the tower to every phone in the cell. [[**BCH** قنوات الإذاعة: من البرج لكل موبايلات الخلية.]]
3. **CCCH**, common control channels: to start a contact. [[**CCCH** قنوات التحكم المشتركة: لبداية الاتصال.]]
4. **DCCH**, dedicated control channels: for one phone only. [[**DCCH** قنوات التحكم المخصصة: لموبايل واحد بس.]]
### 3. Every channel: name and job [[كل قناة: اسمها وشغلتها]]
| Channel [[القناة]] | Direction [[الاتجاه]] | Job [[الشغل]] |
|---|---|---|
| **TCH** traffic channel [[قناة الحركة]] | both [[الاتجاهين]] | speech [[الصوت]] |
| **FCCH** frequency correction channel [[قناة تصحيح التردد]] | down [[نازل]] | tune the frequency [[يظبط التردد]] |
| **SCH** synchronisation channel [[قناة التزامن]] | down [[نازل]] | time, frame number, BSIC [[الوقت ورقم الإطار و BSIC]] |
| **BCCH** broadcast control channel [[قناة إذاعة التحكم]] | down [[نازل]] | cell information [[معلومات الخلية]] |
| **PCH** paging channel [[قناة النداء]] | down [[نازل]] | the network looks for a phone [[الشبكة بتدور على موبايل]] |
| **RACH** random access channel [[قناة الوصول العشوائي]] | **up** [[طالع]] | the phone asks for a channel [[الموبايل بيطلب قناة]] |
| **AGCH** access grant channel [[قناة منح الوصول]] | down [[نازل]] | the answer: take this channel [[الرد: خد القناة دي]] |
| **SDCCH** stand-alone dedicated control channel [[قناة تحكم مخصصة مستقلة]] | both [[الاتجاهين]] | before the call: authentication, SMS, location update [[قبل المكالمة: تحقق ورسايل وتحديث الموقع]] |
| **SACCH** slow associated control channel [[قناة تحكم مصاحبة بطيئة]] | both [[الاتجاهين]] | during the call: reports, power, timing advance [[أثناء المكالمة: تقارير وقدرة وتوقيت]] |
| **FACCH** fast associated control channel [[قناة تحكم مصاحبة سريعة]] | both [[الاتجاهين]] | urgent: **handover**. It steals slots from the TCH [[مستعجل: النقل. بتسرق فترات من TCH]] |

**BSIC** (base station identity code) is the short name of the tower on the radio. **RACH** is the only common channel that goes up, and two phones can collide on it. [[**BSIC** هو الاسم القصير للبرج على الراديو. و **RACH** هي القناة المشتركة الوحيدة اللي طالعة، وممكن موبايلين يخبطوا في بعض عليها.]]
### 4. The story of one call [[قصة مكالمة واحدة]]
1. You switch the phone on. **FCCH**: this is the frequency. **SCH**: this is the time. **BCCH**: this is the cell. [[تفتح الموبايل. **FCCH:** ده التردد. **SCH:** ده الوقت. **BCCH:** دي الخلية.]]
2. You call. **RACH**: the phone raises its hand. **AGCH**: take this channel. [[تتصل. **RACH:** الموبايل بيرفع إيده. **AGCH:** خد القناة دي.]]
3. **SDCCH**: who are you, and who do you call? [[**SDCCH:** انت مين وعايز مين؟]]
4. **TCH**: talk. [[**TCH:** اتكلم.]]
5. While you talk, **SACCH** sends slow reports. [[وانت بتتكلم، **SACCH** بتبعت تقارير بطيئة.]]
6. You move to another cell. **FACCH**: quick, change the cell! [[تروح لخلية تانية. **FACCH:** بسرعة غير الخلية!]]
### 5. Full rate and half rate [[سرعة كاملة ونص سرعة]]
**Net** is the speech alone. **Gross** is the speech plus the protection of channel coding. [[**الصافي (net)** هو الصوت لوحده. و**الإجمالي (gross)** هو الصوت مع bits الحماية.]]

| Speech [[الصوت]] | Net [[الصافي]] | Protection [[الحماية]] | Gross [[الإجمالي]] |
|---|---|---|---|
| **Full rate, TCH/F** [[سرعة كاملة]] | 13 | 9.8 | **22.8** kb/s |
| **Half rate, TCH/H** [[نص سرعة]] | 6.5 | 4.9 | **11.4** kb/s |

Half rate uses the slot in every second frame, so two users share it. [[نص السرعة بياخد الفترة إطار آه وإطار لأ، فاتنين بيشاركوا فيها.]]
### 6. Count the customers of an operator [[عد عملاء شركة]]
::: ex Customers of an operator {Chapter 3, example 3.3}
Two operators share 25 MHz. 200 kHz carriers, N = 7, 3 sectors, 7 traffic channels per carrier, 1000 sites. How many users at the same time for one operator? [[شركتين بيقسموا 25 MHz. كل موقع 3 قطاعات، وكل حامل فيه 7 قنوات كلام، و 1000 موقع. كام مستخدم في نفس الوقت للشركة الواحدة؟]]
---
1. Each operator has half of the band: 12.5 MHz [[كل شركة ليها نص النطاق.]]
2. Carriers: $\dfrac{12.5}{0.2}=62.5$, the slide takes **63** [[عدد الحوامل. السلايد خد 63.]]
3. Per site, N = 7: $\dfrac{63}7=\mathbf9$ carriers [[نصيب الموقع الواحد.]]
4. Per sector: $\dfrac93=\mathbf3$ carriers [[نصيب القطاع.]]
5. Users of a sector: $3(7)=\mathbf{21}$, of a site: $21(3)=\mathbf{63}$ [[مستخدمين القطاع، وبعدين الموقع.]]
6. 1000 sites: $\mathbf{63\,000}$ users at the same time [[1000 موقع.]]
:::
!end
::: mcq
Q: The mobile asks for a channel on... [[الموبايل بيطلب قناة على...]]
- AGCH
- PCH
* RACH
- BCCH
> The only common control channel in the uplink. [[قناة التحكم المشتركة الوحيدة في الصاعد.]]
Q: Which channel carries the handover command? [[أنهي قناة بتشيل أمر النقل (handover)؟]]
- SACCH
* FACCH
- BCCH
- PCH
> F for fast: it steals slots of the TCH. [[الـ F يعني سريعة: بتسرق فترات من TCH.]]
Q: Authentication and SMS use... [[التحقق والرسايل بيستخدموا...]]
* SDCCH
- TCH
- FCCH
- AGCH
> Before the traffic channel is given. [[قبل ما تتاخد قناة الكلام.]]
:::

## Evolution
!ar **تطور GSM: البيانات بقت أسرع إزاي**
### 1. The problem [[المشكلة]]
GSM gives only 9.6 kb/s for data. Three steps made it faster without a new radio network. [[GSM بيدي 9.6 kb/s بس للبيانات. 3 خطوات سرّعوه من غير شبكة راديو جديدة.]]
### 2. The three steps [[الخطوات التلاتة]]
1. **HSCSD**: give one user several slots. It is still circuit switched, so you keep the slots even when you load nothing. Expensive. [[**HSCSD:** ندي المستخدم كذا فترة زمنية. لسه دوائر (circuit)، فالفترات محجوزة لك حتى لو مش بتحمل حاجة. غالي.]]
2. **GPRS**: use packets. Slots are given only when there is data, and up to 8 users can share them. [[**GPRS:** نستخدم packets (حزم). الفترات تتاخد لما يبقى فيه بيانات بس، ولحد 8 مستخدمين يشاركوا فيها.]]
3. **EDGE**: change the modulation to 8-PSK. It sends 3 bits per symbol in place of 1, but it needs a good signal. [[**EDGE:** نغير التضمين لـ 8-PSK. بيبعت 3 bits في الرمز بدل 1، بس محتاج إشارة كويسة.]]

**Link adaptation** means choosing the scheme after the channel. When the signal is weak, EDGE goes back to GMSK. [[**التكيف مع الوصلة (link adaptation)** يعني نختار الطريقة حسب القناة. لو الإشارة ضعفت، EDGE يرجع لـ GMSK.]]
### 3. Names [[الأسماء]]
::: sym
HSCSD | High-speed circuit-switched data | بيانات دوائر عالية السرعة
GPRS | General packet radio service | خدمة حزم الراديو العامة
EDGE | Enhanced data rates for GSM evolution | معدلات بيانات محسنة لتطوير GSM
SGSN | Serving GPRS support node: finds and serves the phone, like the MSC | عقدة خدمة GPRS: بتلاقي الموبايل وتخدمه، زي الـ MSC
GGSN | Gateway GPRS support node: the door to the Internet, like the GMSC | عقدة بوابة GPRS: باب الإنترنت، زي الـ GMSC
CS-1 to CS-4 | Coding schemes of GPRS | طرق تشفير القناة في GPRS
MCS-1 to MCS-9 | Modulation and coding schemes of EDGE | طرق التضمين والتشفير في EDGE
8-PSK | Phase shift keying with 8 phases: 3 bits per symbol | إزاحة الطور بـ 8 أطوار: 3 bits في الرمز
:::
### 4. Calculate the rate [[احسب السرعة]]
::: rule Data rate of 2.5G
$$\text{rate}=\text{number of slots}\times\text{rate of one slot}$$
The largest number of slots is 8. [[أكبر عدد فترات هو 8.]]
:::
| | How [[إزاي]] | Top speed [[أقصى سرعة]] |
|---|---|---|
| **HSCSD**, 2.5G | circuit switched, 14.4 per slot [[دوائر، 14.4 للفترة]] | $8(14.4)=115.2$ kb/s |
| **GPRS**, 2.5G | **packet** switched [[حزم]] | $8(21.4)=171.2$ kb/s |
| **EDGE**, 2.75G | **8-PSK** | $8(59.2)=473.6$ kb/s. In practice 384 [[عمليا 384]] |

| GPRS | Code rate [[نسبة التشفير]] | kb/s per slot [[kb/s للفترة]] |
|---|---|---|
| CS-1 | 1/2 | 9.05 |
| CS-2 | 2/3 | 13.4 |
| CS-3 | 3/4 | 15.6 |
| CS-4 | 1 | 21.4 |

**Code rate** is the part of the bits that is real data. CS-1 has the most protection, for a bad channel. CS-4 has none, for a good channel. [[**نسبة التشفير (code rate)** هي جزء الـ bits اللي بيانات حقيقية. CS-1 أكتر حماية، لقناة وحشة. و CS-4 من غير حماية، لقناة كويسة.]]

| EDGE | Modulation [[التضمين]] | kb/s per slot [[kb/s للفترة]] |
|---|---|---|
| MCS-1, 2, 3, 4 | GMSK | 8.4, 11.2, 14.8, 17.6 |
| MCS-5, 6, 7, 8, 9 | 8-PSK | 22.4, 29.6, 44.8, 54.4, 59.2 |
### 5. What the operator must add [[الشركة لازم تزود إيه]]
| | Added to the network [[اللي بيتزود على الشبكة]] |
|---|---|
| **HSCSD** | only software [[برامج بس]] |
| **GPRS** | two routers, **SGSN** and **GGSN**, and software. The interface Gb joins the BSC and the SGSN [[اتنين راوتر SGSN و GGSN وبرامج. والوصلة Gb بين BSC و SGSN]] |
| **EDGE** | new radio hardware and software [[أجهزة راديو جديدة وبرامج]] |
!end
::: q Try it: slots and rates
(a) GPRS with 4 slots of CS-3 (b) EDGE with 5 slots of MCS-9 (c) HSCSD with 3 slots. [[احسب السرعة في كل حالة.]]
!hint Number of slots times the rate of one slot.
!ar عدد الفترات × سرعة الفترة الواحدة.
---
1. (a) $4(15.6)=\mathbf{62.4}$ kb/s [[CS-3 سرعته 15.6.]]
2. (b) $5(59.2)=\mathbf{296}$ kb/s [[MCS-9 سرعته 59.2.]]
3. (c) $3(14.4)=\mathbf{43.2}$ kb/s [[HSCSD سرعة الفترة 14.4.]]
:::
!do gsm
::: mcq
Q: GPRS with 4 slots of CS-2 gives... [[GPRS بـ 4 فترات من CS-2 يدي...]]
* 53.6 kb/s
- 85.6 kb/s
- 13.4 kb/s
- 57.6 kb/s
> $4(13.4)$.
Q: GPRS adds which two nodes? [[GPRS بيزود أنهي عقدتين؟]]
- MSC and HLR
* SGSN and GGSN
- RNC and Node B
- MME and S-GW
> Packet switching needs its own routers. [[تبديل الحزم محتاج راوترات خاصة بيه.]]
Q: EDGE is faster because... [[EDGE أسرع لأن...]]
- it uses more carriers [[بيستخدم حوامل أكتر]]
* 8-PSK carries 3 bits per symbol [[8-PSK بيشيل 3 bits في الرمز]]
- it has a wider channel [[قناته أعرض]]
- it has no coding [[من غير تشفير]]
> GMSK carries one. [[GMSK بيشيل واحد بس.]]
:::

=== lec4 | lectures | Chapter 4 | UMTS (3G) and WCDMA | Chapter 4, 75 slides
## Specifications
!ar **مواصفات الجيل التالت (UMTS)**
### 1. Why 3G [[ليه الجيل التالت]]
GSM could not give fast Internet, because its channel of 200 kHz is too narrow. 3G starts again with a wide channel of **5 MHz** that all users share at the same time. [[GSM مقدرش يدي إنترنت سريع لأن قناته 200 kHz ضيقة. الـ 3G بدأ من جديد بقناة عريضة **5 MHz** كل الناس بتشارك فيها في نفس الوقت.]]

**Problems of 2G:** coverage, low speed, quality, latency (delay). [[**مشاكل 2G:** التغطية، والسرعة القليلة، والجودة، والتأخير (latency).]]

**Goals of 3G:** high capacity, better use of the spectrum, quality of service, security, multimedia, several services at once, roaming, and work together with 2G. [[**أهداف 3G:** سعة عالية، واستخدام أحسن للطيف، وجودة خدمة، وأمان، ووسائط، وكذا خدمة مع بعض، وتجوال، ويشتغل مع 2G.]]

**Speed:** **2 Mb/s** indoors or below 10 km/h, **384 kb/s** in a car up to 120 km/h. A fast user has a bad, quickly changing channel. [[**السرعة:** **2 Mb/s** جوه المباني أو تحت 10 km/h، و **384 kb/s** في العربية لحد 120 km/h. المستخدم السريع قناته وحشة وبتتغير بسرعة.]]
### 2. The words [[الكلمات]]
::: sym
UMTS | Universal mobile telecommunications system: the European 3G | النظام العالمي للاتصالات المتنقلة: الـ 3G الأوروبي
WCDMA | Wideband code division multiple access: the radio of UMTS | وصول متعدد بتقسيم الأكواد عريض النطاق: راديو UMTS
3GPP | Third generation partnership project: the group that writes the standard | مشروع شراكة الجيل التالت: المجموعة اللي بتكتب المواصفات
Chip | One small piece of the code. It is much shorter than a bit | شريحة: قطعة صغيرة من الكود، أقصر بكتير من الـ bit
Mcps | Million chips per second | مليون chip في الثانية
USIM | Universal subscriber identity module: the 3G SIM | شريحة الجيل التالت
QPSK | Quadrature phase shift keying: 2 bits per symbol | إزاحة طور رباعية: 2 bits في الرمز
BPSK | Binary phase shift keying: 1 bit per symbol | إزاحة طور ثنائية: bit واحد في الرمز
:::
### 3. The table to learn [[الجدول اللي تحفظه]]
| | UMTS |
|---|---|
| Uplink / downlink [[الصاعد / النازل]] | 1920 to 1980 / 2110 to 2170 MHz |
| Duplex distance [[مسافة الازدواج]] | 190 MHz |
| Channel [[عرض القناة]] | **5 MHz** |
| Access [[الوصول]] | **WCDMA**: same time, same frequency, different **code** [[نفس الوقت ونفس التردد، والكود مختلف]] |
| Chip rate [[سرعة الـ chips]] | **3.84 Mcps** |
| Frame [[الإطار]] | 10 ms = 15 slots [[10 ms = 15 فترة]] |
| Spreading factor [[معامل النشر]] | 4 to 256 up, 4 to 512 down [[من 4 لـ 256 صاعد، ومن 4 لـ 512 نازل]] |
| Modulation [[التضمين]] | QPSK down, BPSK up [[QPSK نازل و BPSK صاعد]] |
| Security [[الأمان]] | 128-bit, **mutual** authentication [[128 bit، وتحقق متبادل]] |
### 4. Numbers that belong together [[أرقام مربوطة ببعض]]
1. A frame lasts 10 ms, so it has $3.84\times10^6\times0.01=38400$ chips. [[الإطار 10 ms، يبقى فيه 38400 chip.]]
2. It has 15 slots, so each slot has $\dfrac{38400}{15}=2560$ chips. [[فيه 15 فترة، يبقى الفترة 2560 chip.]]
3. 15 slots in 10 ms are **1500 slots per second**. That is why power control works 1500 times per second. [[15 فترة في 10 ms يعني **1500 فترة في الثانية**. عشان كده التحكم في القدرة بيشتغل 1500 مرة في الثانية.]]

**Why is 3.84 Mcps less than 5 MHz?** The filter needs some space at both sides, so that it does not disturb the next carrier. [[**ليه 3.84 Mcps أقل من 5 MHz؟** الفلتر محتاج مسافة على الجنبين عشان ميأثرش على الحامل اللي جنبه.]]

**Mutual authentication:** the network checks you, and your USIM also checks the network. So a false base station is found. [[**التحقق المتبادل:** الشبكة بتتأكد منك، والـ USIM بتاعتك كمان بتتأكد من الشبكة. فالبرج المزيف بيتكشف.]]
### 5. Extra details of the slides [[تفاصيل زيادة من السلايدات]]
- **3GPP members:** ARIB and TTC (Japan), ATIS (USA), CCSA (China), ETSI (Europe), TTA (Korea). [[**أعضاء 3GPP:** من اليابان وأمريكا والصين وأوروبا وكوريا.]]
- **Other bands:** TDD 1900 to 1920 and 2010 to 2025 MHz. Satellite 1980 to 2010 and 2170 to 2200 MHz. [[**نطاقات تانية:** TDD من 1900 لـ 1920 ومن 2010 لـ 2025 MHz. والأقمار من 1980 لـ 2010 ومن 2170 لـ 2200 MHz.]]
- **Channel number:** the carrier moves in steps of 200 kHz, and $UARFCN=5f_{MHz}$. So 1922.6 MHz is number 9613. [[**رقم القناة:** الحامل بيتحرك بخطوات 200 kHz، و UARFCN = 5 × التردد بالـ MHz. يعني 1922.6 MHz رقمها 9613.]]
- **Error protection:** convolutional code for voice, **turbo code** for data. [[**الحماية من الأخطاء:** convolutional code للصوت، و **turbo code** للبيانات.]]

| Modulation [[التضمين]] | Bits [[عدد الـ bits]] | Used for [[مستخدم في]] |
|---|---|---|
| BPSK | 1 | pilot and synchronisation, very robust [[الإشارة الدليلية والتزامن، متين جدا]] |
| QPSK | 2 | voice, data and control [[صوت وبيانات وتحكم]] |
| 16-QAM | 4 | HSDPA, needs a good signal [[محتاج إشارة كويسة]] |
| 64-QAM | 6 | HSPA+, very sensitive [[حساس جدا]] |
!end
::: mcq
Q: The WCDMA channel is... [[قناة WCDMA عرضها...]]
- 200 kHz
- 1.25 MHz
* 5 MHz
- 20 MHz
> 25 times wider than GSM. [[أعرض من GSM بـ 25 مرة.]]
Q: One UMTS frame has... [[إطار UMTS الواحد فيه...]]
- 8 slots [[8 فترات]]
* 15 slots [[15 فترة]]
- 20 slots [[20 فترة]]
- 26 slots [[26 فترة]]
> 10 ms, so 1500 slots per second. [[10 ms، يعني 1500 فترة في الثانية.]]
Q: In UMTS the users are separated by... [[في UMTS المستخدمين بيتفصلوا بـ...]]
- time [[الوقت]]
- frequency [[التردد]]
* code [[الكود]]
- power [[القدرة]]
> WCDMA.
:::

## Spreading
!ar **نشر الإشارة بالكود (spreading)**
### 1. The trick [[الفكرة]]
Each bit is multiplied by a fast sequence of +1 and −1. This sequence is the **code**, and each small piece of it is a **chip**. [[كل bit بيتضرب في تسلسل سريع من +1 و −1. التسلسل ده هو **الكود**، وكل قطعة صغيرة منه اسمها **chip**.]]

If one bit has 8 chips, the **spreading factor** is 8. The signal becomes 8 times faster, so it is 8 times wider in frequency and 8 times lower in power density. It can even hide under the noise. [[لو الـ bit فيه 8 chips يبقى **معامل النشر** 8. الإشارة تبقى أسرع 8 مرات، يعني أعرض في التردد 8 مرات وأوطى 8 مرات. ممكن كمان تستخبى تحت الضوضاء.]]

!fig dsss | Multiply by the code: narrow and tall becomes wide and low. Multiply again: back to narrow.
!ar اضرب في الكود: الضيق العالي يبقى عريض وواطي. اضرب تاني: يرجع ضيق.

**Why does it come back?** $(+1)(+1)=1$ and $(-1)(-1)=1$. So when the receiver multiplies by the same code again, the code disappears and the bit is left. [[**ليه بيرجع؟** لأن $(+1)(+1)=1$ و $(-1)(-1)=1$. فلما المستقبِل يضرب في نفس الكود تاني، الكود يختفي والـ bit يفضل.]]

Noise and other users do not fit your code, so they stay spread out, and a narrow filter removes most of them. [[الضوضاء والمستخدمين التانيين مش ماشيين مع كودك، فيفضلوا منشورين، وفلتر ضيق يشيل معظمهم.]]
### 2. Symbols of this part [[رموز الجزء ده]]
::: sym
$R_{chip}$ | Chip rate, always 3.84 Mcps = 3840 kcps | سرعة الـ chips، دايما 3.84 Mcps | Mcps
$R_{bit}$ | Bit rate of the user | سرعة بيانات المستخدم | kb/s
$T_{chip}$ | Time of one chip | زمن الـ chip الواحدة | s
$T_{bit}$ | Time of one bit | زمن الـ bit الواحد | s
$SF$ | Spreading factor: how many chips are in one bit | معامل النشر: كام chip في الـ bit | none
$G_p$ | Processing gain: how much the receiver wins by despreading. It equals SF | كسب المعالجة: المستقبِل بيكسب قد إيه لما يفك النشر. وهو نفسه SF | none or dB
$S/N$ | Signal to noise ratio | نسبة الإشارة إلى الضوضاء | ratio or dB
$C_j(i)$ | Chip number $i$ of the code number $j$: +1 or −1 | الـ chip رقم $i$ في الكود رقم $j$: +1 أو −1 | none
:::
### 3. The spreading factor [[معامل النشر]]
::: rule Spreading factor
$$SF=\frac{T_{bit}}{T_{chip}}=\frac{R_{chip}}{R_{bit}}=G_p\qquad R_{chip}=3.84\text{ Mcps}$$
$$\left(\frac SN\right)_{out}=\left(\frac SN\right)_{in}G_p\qquad\text{in dB: add }10\log G_p$$
With $R_{bit}$ in kb/s: $SF=\dfrac{3840}{R_{bit}}$ [[لو السرعة بالـ kb/s: اقسم 3840 عليها.]]

High bit rate = **small** SF. Low bit rate = large SF. [[سرعة عالية = SF **صغير**. سرعة قليلة = SF كبير.]]
:::
### 4. Many users: orthogonal codes [[مستخدمين كتير: أكواد متعامدة]]
Two codes are **orthogonal** when you multiply them chip by chip, add, and get 0. [[الكودين **متعامدين (orthogonal)** لما تضربهم chip في chip وتجمع ويطلع 0.]]

::: rule Orthogonal codes
$$\sum_iC_j(i)C_k(i)=0$$
Here $j$ and $k$ are two different codes, and $i$ counts the chips. [[$j$ و $k$ كودين مختلفين، و $i$ بيعد الـ chips.]]
:::
::: easy Why the others disappear
You multiply the mixed signal by your code. Your own bit adds up to a big number, and every other user adds up to nothing. [[بتضرب الإشارة المخلوطة في كودك. الـ bit بتاعك يتجمع لرقم كبير، وكل مستخدم تاني يتجمع لصفر.]]
:::
**Codes must start together.** Move one of two orthogonal codes by one chip and the sum is no longer 0. In the downlink one tower sends them all, so it is easy. [[**الأكواد لازم تبدأ مع بعض.** لو كود اتأخر chip واحدة، الجمع مش هيبقى صفر. في النازل برج واحد بيبعتهم كلهم فالموضوع سهل.]]
### 5. By hand: send and receive [[بإيدك: ابعت واستقبل]]
1. Write the bits as +1 and −1. [[اكتب الـ bits كـ +1 و −1.]]
2. Row of each user = bit × code. [[سطر كل مستخدم = الـ bit × الكود.]]
3. Signal in the air = add the columns. [[الإشارة في الهوا = اجمع عمود عمود.]]
4. Receiver = air × code, add, and divide by the code length. [[المستقبِل = الهوا × الكود، اجمع، واقسم على طول الكود.]]

**Read the result.** Positive: bit +1. Negative: bit −1. **Zero: nobody used this code.** [[**اقرا الناتج:** موجب يعني +1. سالب يعني −1. **صفر يعني محدش استخدم الكود ده.**]]

::: ex Two users, by hand {Method of figures 4.7 to 4.9}
$C_1=(1,-1,1,-1)$ sends +1. $C_2=(1,1,-1,-1)$ sends −1. Find the signal in the air and recover both. [[الكود الأول بيبعت +1 والتاني بيبعت −1. هات الإشارة في الهوا وارجع بالاتنين.]]
---
1. User 1: $(1,-1,1,-1)$. User 2: $(-1,-1,1,1)$. Sum: $\mathbf{(0,-2,2,0)}$ [[سطر كل مستخدم، وبعدين اجمع الأعمدة.]]
2. Receiver 1, × $C_1$: $(0,2,2,0)$, sum $+4$, $4/4=\mathbf{+1}$ [[اضرب في الكود الأول واجمع واقسم على 4.]]
3. Receiver 2, × $C_2$: $(0,-2,-2,0)$, sum $-4$, $-4/4=\mathbf{-1}$ [[اضرب في الكود التاني واجمع واقسم على 4.]]
:::
**Two users with different SF:** SF 8 and SF 4 can send together. In the time of one SF 8 bit the other user sends two bits. Each receiver adds over its **own** code length. [[**مستخدمين بـ SF مختلف:** SF 8 و SF 4 ينفع يبعتوا مع بعض. في زمن bit واحد من SF 8 التاني يبعت اتنين. وكل مستقبِل يجمع على طول كوده **هو**.]]
### 6. The code tree OVSF [[شجرة الأكواد OVSF]]
**OVSF** means orthogonal variable spreading factor. From a code $C$ you make two children: $(C,\ C)$ and $(C,\ -C)$. [[**OVSF** يعني معامل نشر متغير متعامد. من أي كود $C$ بتعمل اتنين: $(C,\ C)$ و $(C,\ -C)$.]]

!fig ovsf | The code tree. If a code is used, nothing below it can be used.
!ar شجرة الأكواد. لو كود اتستخدم، كل اللي تحته ممنوع.

- The four codes of SF 4: $(1,1,1,1)$, $(1,1,-1,-1)$, $(1,-1,1,-1)$, $(1,-1,-1,1)$ [[أكواد SF 4 الأربعة.]]
- Codes of different lengths can work together only if none is the parent or child of another. A parent is repeated inside its children, so they are not orthogonal. [[أكواد بأطوال مختلفة ينفع تشتغل مع بعض لو مفيش واحد أب أو ابن للتاني. الأب متكرر جوه أولاده، فمش متعامدين.]]
- A fast user needs a short code, and a short code blocks a large part of the tree. [[المستخدم السريع محتاج كود قصير، والكود القصير بيقفل جزء كبير من الشجرة.]]
!end
!app cdma
::: q Try it: three users
$C_1=(1,1,1,1)$ sends −1, $C_2=(1,-1,1,-1)$ sends +1, $C_3=(1,1,-1,-1)$ sends +1. Signal in the air? Recover user 3. Is $C_4=(1,-1,-1,1)$ in use? [[هات الإشارة في الهوا، وارجع بالمستخدم 3. وهل الكود $C_4$ مستخدم؟]]
!hint Make a table: one row for each user, then add the columns.
!ar اعمل جدول: سطر لكل مستخدم، وبعدين اجمع عمود عمود.
---
1. User 1: $(-1,-1,-1,-1)$. User 2: $(1,-1,1,-1)$. User 3: $(1,1,-1,-1)$ [[سطر كل مستخدم = الـ bit × الكود.]]
2. Add the columns: $\mathbf{(1,-1,-1,-3)}$ [[اجمع الأعمدة.]]
3. × $C_3$: $1-1+1+3=4$, $4/4=\mathbf{+1}$ ✓ [[اضرب في الكود 3 واجمع واقسم على 4.]]
4. × $C_4$: $1+1+1-3=\mathbf0$: nobody uses this code [[اضرب في الكود 4: طلع صفر، يبقى محدش بيستخدمه.]]
:::
!do spread
!do snr
!app tree
!do ovsf
::: mcq
Q: $R_{bit}=30$ kb/s. SF = [[السرعة 30 kb/s. معامل النشر كام؟]]
- 256
* 128
- 64
- 512
> $3840/30$.
Q: Code (1,1,−1,−1) and which code are orthogonal? [[الكود (1,1,−1,−1) متعامد مع أنهي كود؟]]
- (1,1,−1,−1)
- (−1,−1,1,1)
* (1,−1,1,−1)
- (1,1,−1,1)
> $1-1-1+1=0$.
Q: You multiply by a code, add, and get 0. This means... [[ضربت في كود وجمعت وطلع 0. ده معناه...]]
- the bit is 0 [[الـ bit بصفر]]
- the bit is −1 [[الـ bit بـ −1]]
* nobody sends with this code [[محدش بيبعت بالكود ده]]
- the noise is high [[الضوضاء عالية]]
> A bit is always +1 or −1. [[الـ bit دايما +1 أو −1.]]
:::

## Capacity
!ar **السعة: كام مستخدم في الخلية**
### 1. Why there is no fixed number [[ليه مفيش عدد ثابت]]
In FDMA and TDMA the cell is full when the last channel is taken. In CDMA there is no last channel. Each new user is noise for all the others. [[في FDMA و TDMA الخلية بتتملي لما آخر قناة تتاخد. في CDMA مفيش آخر قناة. كل مستخدم جديد هو ضوضاء على الباقيين.]]

The cell is full when the noise is so high that the needed quality is no longer reached. This is called **soft capacity**. [[الخلية تتملي لما الضوضاء تعلى لدرجة إن الجودة المطلوبة متتحققش. ده اسمه **سعة مرنة (soft capacity)**.]]

::: easy A party with loud music
Everybody talks at the same time. Each new guest makes the room a little louder. When it is too loud to understand your friend, the room is full. There is no fixed number of chairs. [[حفلة كله بيتكلم فيها في نفس الوقت. كل ضيف جديد بيزود الدوشة شوية. لما متعرفش تسمع صاحبك يبقى المكان اتملى. مفيش عدد كراسي ثابت.]]

If people speak more quietly (power control) or are silent half of the time (voice activity), more guests fit. [[لو الناس وطت صوتها (التحكم في القدرة) أو سكتت نص الوقت (voice activity)، يدخل ناس أكتر.]]
:::
### 2. Symbols of this part [[رموز الجزء ده]]
::: sym
$N$ | Number of users in the cell | عدد المستخدمين في الخلية | users
$G_p$ | Processing gain, $R_{chip}/R_{bit}$ | كسب المعالجة | ratio
$E_b$ | Energy of one bit | طاقة الـ bit الواحد | J
$I_0$ | Interference density: interference in each Hz | كثافة التداخل: التداخل في كل Hz | W/Hz
$E_b/I_0$ | Quality that the service needs | الجودة اللي الخدمة محتاجاها | ratio or dB
$rif$ | Interference from the other cells as a part of your own. 0 for a single cell | تداخل الخلايا التانية كنسبة من تداخل خليتك. 0 لو خلية واحدة | none
$P_s$ | Power of one user at the tower | قدرة المستخدم الواحد عند البرج | W
$I$ | Interference from all other users | التداخل من كل المستخدمين التانيين | W
$R_{code}$ | Channel rate of one code, also called Walsh rate | سرعة قناة الكود الواحد، واسمها كمان Walsh rate | kb/s
$N_{Walsh}$ | Number of codes | عدد الأكواد | codes
:::
::: watch N again
In Chapter 1 $N$ was the cluster size. Here $N$ is the number of **users**. In some questions $N$ is also the **noise power** in watts, so look at the unit. [[في Chapter 1 كان $N$ حجم المجموعة. هنا $N$ هو عدد **المستخدمين**. وفي شوية مسائل $N$ هي **قدرة الضوضاء** بالـ W، فبص على الوحدة.]]
:::
### 3. Where the formula comes from [[القانون جاي منين]]
Assume one cell, perfect power control, and every user arrives with the same power $P_s$. [[افرض خلية واحدة وتحكم مثالي في القدرة، وكل المستخدمين بيوصلوا بنفس القدرة $P_s$.]]

1. Interference from the others: $I=(N-1)P_s$ [[التداخل من الباقيين.]]
2. Its density: $I_0=\dfrac I{R_{chip}}$ [[كثافته: اقسم على عرض النطاق.]]
3. Energy of one bit: $E_b=\dfrac{P_s}{R_{bit}}$ [[طاقة الـ bit: القدرة على السرعة.]]
4. Divide: $\dfrac{E_b}{I_0}=\dfrac{R_{chip}/R_{bit}}{N-1}=\dfrac{G_p}{N-1}$ [[اقسم الاتنين على بعض.]]
5. Solve for $N$: $N=\dfrac{G_p}{E_b/I_0}+1$ [[هات $N$.]]
6. Other cells add interference too, so divide by $(1+rif)$. [[الخلايا التانية كمان بتزود تداخل، فاقسم على $(1+rif)$.]]
### 4. Two limits, take the smaller [[حدين، خد الأصغر]]
::: rule Users per cell
$$N=\frac{G_p}{(E_b/I_0)(1+rif)}+1\qquad N_{Walsh}=\frac{R_{chip}}{R_{code}}\qquad N_{max}=\min(N,\ N_{Walsh})$$
$E_b/I_0$ must be a **ratio**, not dB. Round $N$ **down**. [[$E_b/I_0$ لازم **نسبة عادية** مش dB. وقرب $N$ **لتحت**.]]
:::
1. **Interference limit:** calculate $N$ from the formula. [[**حد التداخل:** احسب $N$ من القانون.]]
2. **Code limit:** in the downlink each user needs a code, so count the codes: $3840/R_{code}$. [[**حد الأكواد:** في النازل كل مستخدم محتاج كود، فعد الأكواد.]]
3. The answer is the **smaller** number. [[الإجابة هي الرقم **الأصغر**.]]
### 5. Solved examples [[أمثلة محلولة]]
::: ex Users {Chapter 4, example 4.1}
$R_{bit}=15$ kb/s, $E_b/I_0=9$ dB. How many users in a single cell? [[كام مستخدم في خلية واحدة؟]]
---
1. $G_p=\dfrac{R_{chip}}{R_{bit}}=\dfrac{3840}{15}=\mathbf{256}$ [[كسب المعالجة.]]
2. $E_b/I_0=10^{0.9}=\mathbf{7.94}$ [[حوّل الـ dB لنسبة.]]
3. $N=\dfrac{256}{7.94}+1=33.2$, down to $\mathbf{33}$ users [[عوض وقرب لتحت.]]
:::
::: ex Signal to noise {Chapter 4, examples 4.2 and 4.3}
(a) 4.8 kb/s, $P_s=25$ mW, noise $N=2$ W. (b) 9.6 kb/s, $G_p=26.02$ dB, $P_s=15$ mW, $N=1.5$ W. Find S/N before and after despreading. [[هات S/N قبل فك النشر وبعده. هنا $N$ هي قدرة الضوضاء.]]
---
**(a)**

1. $G_p=\dfrac{3840}{4.8}=\mathbf{800}=29.03$ dB [[كسب المعالجة.]]
2. In: $\dfrac{0.025}2=0.0125=\mathbf{-19.03}$ dB [[قبل فك النشر: الإشارة على الضوضاء.]]
3. Out: $-19.03+29.03=\mathbf{10}$ dB [[بعد فك النشر: زود كسب المعالجة.]]

**(b)**

1. $G_p=10^{2.602}=\mathbf{400}$, $R_{chip}=400(9.6)=\mathbf{3.84}$ Mcps [[حوّل الكسب لنسبة، وهات سرعة الـ chips.]]
2. In: $\dfrac{0.015}{1.5}=0.01=\mathbf{-20}$ dB [[قبل فك النشر.]]
3. Out: $0.01(400)=4=\mathbf6$ dB [[بعد فك النشر: اضرب في الكسب.]]
:::
::: ex Chip rate from the users {Chapter 4, example 4.4}
$E_b/I_0=10$ dB, 3.84 kb/s, 101 users. Find the chip rate. [[عندك 101 مستخدم. هات سرعة الـ chips.]]
---
1. Turn the formula: $N-1=\dfrac{G_p}{E_b/I_0}$, so $G_p=(N-1)\dfrac{E_b}{I_0}$ [[اعكس القانون.]]
2. $G_p=(101-1)(10)=\mathbf{1000}$ [[عوض. 10 dB يعني 10.]]
3. $R_{chip}=G_pR_{bit}=1000(3.84\text{ kb/s})=\mathbf{3.84}$ Mcps [[اضرب في سرعة البيانات.]]
:::
::: ex Interference or codes? {Chapter 4, example 4.5}
7.5 kb/s, Walsh rate 30 kb/s. (a) 10 dB, rif 0.6 (b) 5 dB, rif 0.6 (c) 5 dB, rif 0.2. How many users in each case? [[كام مستخدم في كل حالة؟]]
---
1. $G_p=\dfrac{3840}{7.5}=\mathbf{512}$ [[كسب المعالجة، واحد في التلات حالات.]]
2. Codes: $\dfrac{3840}{30}=\mathbf{128}$ [[حد الأكواد.]]
3. (a) $\dfrac{512}{10(1.6)}+1=\mathbf{33}$ users (the slide writes 32) [[(أ) أقل من 128، يبقى 33. السلايد كاتب 32.]]
4. (b) $\dfrac{512}{3.16(1.6)}+1=102.2$, so $\mathbf{102}$ users (the slide writes 89) [[(ب) 5 dB تساوي 3.16. الناتج 102. السلايد كاتب 89.]]
5. (c) $\dfrac{512}{3.16(1.2)}+1=135.9$, more than the codes, so $\mathbf{128}$ users [[(ج) الناتج أكبر من عدد الأكواد، فخد 128.]]
:::
### 6. What makes room for more users [[إيه اللي بيدخل ناس أكتر]]
- A lower $E_b/I_0$, from better coding. [[$E_b/I_0$ أقل، من تشفير أحسن.]]
- A slower service, which has a larger $G_p$. [[خدمة أبطأ، فكسب المعالجة أكبر.]]
- Silence in the speech (voice activity), sectors, and good power control. [[السكوت في الكلام، والقطاعات، وتحكم كويس في القدرة.]]

**Cell breathing.** When many users come, the noise rises and far users cannot reach the tower any more. The cell becomes smaller. When they leave, it grows again. [[**تنفس الخلية (cell breathing):** لما ناس كتير تدخل الضوضاء تعلى، والبعيد ميقدرش يوصل للبرج. فالخلية تصغر. ولما يمشوا تكبر تاني.]]
!end
::: q Try it: users of one cell
12.2 kb/s voice, $E_b/I_0=6$ dB, rif = 0.4, code rate 60 kb/s. How many users? [[كام مستخدم؟]]
!hint Calculate both limits and take the smaller one.
!ar احسب الحدين وخد الأصغر.
---
1. $G_p=3840/12.2=\mathbf{314.8}$ [[كسب المعالجة.]]
2. $6\text{ dB}=10^{0.6}=\mathbf{3.98}$ [[حوّل الـ dB لنسبة.]]
3. $N=\dfrac{314.8}{3.98(1.4)}+1=57.5$, so **57** (round down) [[حد التداخل، وقرب لتحت.]]
4. Codes: $3840/60=\mathbf{64}$ [[حد الأكواد.]]
5. The smaller one: **57** users. Interference is the limit. [[الأصغر 57. يبقى التداخل هو اللي بيحدد.]]
:::
!do wusers
::: mcq
Q: 10 dB in the user formula must be written as... [[10 dB في قانون المستخدمين تتكتب...]]
* 10
- 1
- 100
- 0.1
> $10^{1}$. For 5 dB it is 3.16. [[و 5 dB تبقى 3.16.]]
Q: The formula gives 140, but there are 128 codes. Users? [[القانون طلع 140، بس عندنا 128 كود. كام مستخدم؟]]
- 140
* 128
- 268
- 12
> Take the smaller limit. [[خد الحد الأصغر.]]
Q: A user who is silent half of the time... [[المستخدم اللي ساكت نص الوقت...]]
* makes room for more users [[بيسيب مكان لناس أكتر]]
- uses more codes [[بيستخدم أكواد أكتر]]
- lowers the chip rate [[بيقلل سرعة الـ chips]]
- changes the frequency [[بيغير التردد]]
> Less interference. [[تداخل أقل.]]
:::

## Codes in WCDMA
!ar **نوعين الأكواد في WCDMA**
### 1. Two codes, one after the other [[كودين ورا بعض]]
A WCDMA signal is multiplied by **two** codes. [[إشارة WCDMA بتتضرب في كودين.]]

1. **Channelization code** (OVSF). It is short and orthogonal. It does the spreading, so it changes the bandwidth. Its length is the SF. [[**كود القناة (channelization):** قصير ومتعامد. هو اللي بينشر، فبيغير عرض النطاق. وطوله هو الـ SF.]]
2. **Scrambling code.** It is long and looks like noise. It has the same speed as the chips, so the bandwidth does **not** change. It is a signature: it says who sent the signal. [[**كود الخلط (scrambling):** طويل وشكله زي الضوضاء. سرعته نفس سرعة الـ chips، فعرض النطاق **مش** بيتغير. هو زي التوقيع: بيقول مين اللي بعت.]]
### 2. Why we need both [[ليه محتاجين الاتنين]]
There are only a few OVSF codes, and they are orthogonal only when they start together. Two towers, or two phones, do not start together. [[أكواد OVSF قليلة، ومتعامدة بس لو بدأت مع بعض. وبرجين أو موبايلين مش بيبدأوا مع بعض.]]

So each source gets its own scrambling code. Then it can use the whole OVSF tree again. [[فكل مصدر ياخد كود خلط خاص بيه، وبعدها يستخدم شجرة OVSF كلها من جديد.]]

::: easy Family name and first name
The scrambling code is the family name, the channelization code is the first name. Two families can use the same first names without confusion. [[كود الخلط هو اسم العيلة، وكود القناة هو الاسم الأول. وعيلتين ممكن يستخدموا نفس الأسماء الأولى عادي.]]
:::
### 3. Downlink and uplink [[النازل والصاعد]]
| | Channelization (OVSF) [[كود القناة]] | Scrambling (PN, Gold) [[كود الخلط]] |
|---|---|---|
| **Changes the bandwidth?** [[بيغير عرض النطاق؟]] | **yes**, it spreads [[أيوه، بينشر]] | **no** [[لأ]] |
| **Downlink** [[النازل]] | separates **users in one cell** [[بيفصل مستخدمين الخلية]] | separates **cells** [[بيفصل الخلايا]] |
| **Uplink** [[الصاعد]] | separates **services of one user** [[بيفصل خدمات المستخدم الواحد]] | separates **users** [[بيفصل المستخدمين]] |
| **Length** [[الطول]] | 4 to 512 chips down, 4 to 256 up [[من 4 لـ 512 نازل، ومن 4 لـ 256 صاعد]] | 38400 chips, one frame of 10 ms [[38400 chip، إطار كامل]] |
| **How many** [[العدد]] | as many as the SF [[بعدد الـ SF]] | down: **512** primary codes for cells. Up: $2^{24}$ [[نازل: 512 أساسي للخلايا. صاعد: $2^{24}$]] |

**PN** means pseudo noise: a sequence that looks random. **Gold** codes are one family of PN codes. [[**PN** يعني شبه ضوضاء: تسلسل شكله عشوائي. وأكواد **Gold** عيلة منها.]]

In the downlink $2^{18}-1$ scrambling codes exist, 8192 are used, and 512 of them are primary. [[في النازل فيه $2^{18}-1$ كود خلط، بيتستخدم منهم 8192، و 512 منهم أساسي.]]
### 4. What changes in a handoff [[إيه اللي بيتغير في الـ handoff]]
1. **Downlink:** the phone moves to another tower. The source is new, so the **scrambling code changes**, and the phone gets free channelization codes there. [[**النازل:** الموبايل راح لبرج تاني. المصدر اتغير، فـ**كود الخلط يتغير**، والموبايل ياخد أكواد قناة فاضية هناك.]]
2. **Uplink:** the phone is still the same source, so **nothing changes**. [[**الصاعد:** الموبايل هو نفس المصدر، فـ**مفيش حاجة تتغير**.]]

Problem 4.11 in [Sheet 5](#sheet5) asks exactly this. Solve it after this part. [[مسألة 4.11 في [Sheet 5](#sheet5) بتسأل عن ده بالظبط. حلها بعد الجزء ده.]]
### 5. Why the reuse factor is 1 [[ليه معامل إعادة الاستخدام 1]]
Cells are separated by codes, so every cell can use the same 5 MHz. The cluster size is 1, and no frequency planning is needed. [[الخلايا بتتفصل بالأكواد، فكل خلية تستخدم نفس الـ 5 MHz. حجم المجموعة 1، ومش محتاجين تخطيط ترددات.]]

**Name of a code:** $C_{ch,SF,k}$, where $SF$ is the length and $k$ is the number of the code, from 0 to $SF-1$. [[**اسم الكود:** $C_{ch,SF,k}$، و $SF$ هو الطول، و $k$ رقم الكود من 0 لـ $SF-1$.]]
!end
::: mcq
Q: In the downlink, different cells are separated by... [[في النازل الخلايا المختلفة بتتفصل بـ...]]
- channelization codes [[أكواد القناة]]
* scrambling codes [[أكواد الخلط]]
- time slots [[فترات زمنية]]
- frequencies [[ترددات]]
> Channelization codes separate the users inside the cell. [[أكواد القناة بتفصل المستخدمين جوه الخلية.]]
Q: In the uplink, two phones are separated by... [[في الصاعد موبايلين بيتفصلوا بـ...]]
- channelization codes [[أكواد القناة]]
* scrambling codes [[أكواد الخلط]]
- time slots [[فترات زمنية]]
- carriers [[حوامل]]
> Each phone has its own scrambling code. [[كل موبايل له كود خلط لوحده.]]
Q: Which code changes the bandwidth? [[أنهي كود بيغير عرض النطاق؟]]
* channelization [[كود القناة]]
- scrambling [[كود الخلط]]
- both [[الاتنين]]
- neither [[ولا واحد]]
> It spreads the signal. [[هو اللي بينشر الإشارة.]]
:::

## Architecture (learn this drawing)
!ar **بناء شبكة UMTS (احفظ الرسمة)**
### 1. Learn the path first [[احفظ الطريق الأول]]
!fig umts | UE, UTRAN and core network, with the interface names.
!ar الموبايل (UE)، وشبكة الراديو (UTRAN)، وقلب الشبكة، مع أسامي الوصلات.

1. The phone (**UE**) talks to the tower (**Node B**). This link is **Uu**. [[الموبايل (**UE**) بيكلم البرج (**Node B**). الوصلة **Uu**.]]
2. The Node B talks to its controller, the **RNC**. This link is **Iub**. [[الـ Node B بيكلم المتحكم **RNC**. الوصلة **Iub**.]]
3. Two RNCs talk to each other. This link is **Iur**, and it is new in 3G. [[اتنين RNC بيكلموا بعض. الوصلة **Iur**، ودي جديدة في 3G.]]
4. The RNC talks to the core network. This link is **Iu**. [[الـ RNC بيكلم قلب الشبكة. الوصلة **Iu**.]]
5. The core has two halves: calls through **MSC** and **GMSC**, data through **SGSN** and **GGSN**. [[القلب نصين: المكالمات عن طريق **MSC** و **GMSC**، والبيانات عن طريق **SGSN** و **GGSN**.]]
### 2. Every block: name and job [[كل مربع: اسمه وشغلته]]
::: sym
UE | User equipment: the phone. It is ME + USIM | جهاز المستخدم: الموبايل. وهو ME + USIM
Node B | The base station of 3G, like the BTS | محطة الـ 3G، زي الـ BTS
RNC | Radio network controller, like the BSC | متحكم شبكة الراديو، زي الـ BSC
RNS | Radio network subsystem: one RNC with its Node Bs | نظام الراديو: RNC واحد مع الـ Node Bs بتاعته
UTRAN | UMTS terrestrial radio access network: all RNCs and Node Bs | شبكة الوصول الراديوي: كل الـ RNCs والـ Node Bs
CN | Core network | قلب الشبكة
SGSN | Serving GPRS support node: serves the phone for data | عقدة الخدمة: بتخدم الموبايل في البيانات
GGSN | Gateway GPRS support node: the door to the Internet | عقدة البوابة: باب الإنترنت
:::
The HLR, AuC and EIR are shared by both halves, as in GSM. [[الـ HLR والـ AuC والـ EIR مشتركين بين النصين، زي GSM.]]
### 3. The interfaces [[الوصلات]]
| Interface [[الوصلة]] | Between [[بين]] |
|---|---|
| **Cu** | USIM and ME [[الشريحة والجهاز]] |
| **Uu** | UE and Node B, the radio [[الموبايل والبرج، الراديو]] |
| **Iub** | Node B and RNC [[البرج والمتحكم]] |
| **Iur** | RNC and RNC, for **soft handover** [[متحكم ومتحكم، للنقل الناعم]] |
| **Iu** | RNC and core network. IuCS for calls, IuPS for data [[المتحكم والقلب. IuCS للمكالمات و IuPS للبيانات]] |
### 4. Who does what [[مين بيعمل إيه]]
The Node B is simple: it sends, receives and does the fast power control. The RNC is the brain. [[الـ Node B بسيط: يبعت ويستقبل ويعمل التحكم السريع في القدرة. والـ RNC هو المخ.]]

| Node B | RNC |
|---|---|
| sends and receives, modulation [[إرسال واستقبال وتضمين]] | admission control: who may enter [[التحكم في القبول: مين يدخل]] |
| spreading and channel coding [[النشر وتشفير القناة]] | channel allocation and packet scheduling [[توزيع القنوات وجدولة الحزم]] |
| error handling [[التعامل مع الأخطاء]] | handover control [[التحكم في النقل]] |
| **inner loop** power control [[الحلقة الداخلية للقدرة]] | **open loop** and **outer loop** power control [[الحلقة المفتوحة والخارجية للقدرة]] |
| | ciphering, broadcast, cutting and joining packets [[التشفير والإذاعة وتقطيع الحزم وتجميعها]] |
### 5. What is new against GSM [[إيه الجديد عن GSM]]
- **Iur.** In GSM two BSCs never talk. In 3G a phone in soft handover can be connected to two Node Bs under different RNCs. The two RNCs must join the signals, so they need a link. [[**Iur:** في GSM مفيش BSC بيكلم BSC. في 3G الموبايل في النقل الناعم ممكن يبقى متوصل باتنين Node B تحت اتنين RNC مختلفين. لازم يجمعوا الإشارتين، فمحتاجين وصلة.]]
- **Soft and softer.** Soft handover: two Node Bs at the same time. Softer handover: two sectors of the same Node B. [[**ناعم وأنعم:** soft يعني اتنين Node B في نفس الوقت. softer يعني قطاعين في نفس الـ Node B.]]
- **Working with GSM.** The BSC reaches the MSC over A and the SGSN over Gb. The RNC reaches the MSC over Iu-CS and the SGSN over Iu-PS. Both share one core. [[**الشغل مع GSM:** الـ BSC بيوصل للـ MSC بـ A وللـ SGSN بـ Gb. والـ RNC بيوصل للـ MSC بـ Iu-CS وللـ SGSN بـ Iu-PS. والاتنين على نفس القلب.]]
- Inside the core **ATM** (asynchronous transfer mode) is used: AAL2 for calls, AAL5 for packets. [[جوه القلب بيتستخدم **ATM** (نمط النقل غير المتزامن): AAL2 للمكالمات و AAL5 للحزم.]]
!end
!app build umts
::: mcq
Q: The interface used for soft handover between RNCs? [[أنهي وصلة للنقل الناعم بين الـ RNCs؟]]
- Iub
- Uu
* Iur
- Iu
> r between two RNCs. [[الـ r بين اتنين RNC.]]
Q: Node B and RNC are connected with... [[الـ Node B والـ RNC متوصلين بـ...]]
- Uu
* Iub
- Iur
- Iu
> b for the base station. [[الـ b يعني base station.]]
Q: Data packets go through... [[حزم البيانات بتعدي من...]]
- MSC and GMSC [[MSC و GMSC]]
* SGSN and GGSN [[SGSN و GGSN]]
- TRAU
- EIR
> The packet part of the core. [[جزء الحزم في القلب.]]
:::

## Channels
!ar **قنوات UMTS: تلات طبقات**
### 1. Three layers, three questions [[تلات طبقات وتلات أسئلة]]
Three layers describe the same data from three sides. [[3 طبقات بتوصف نفس البيانات من 3 نواحي.]]

1. **Logical channel: what is it?** User traffic or control. [[**القناة المنطقية: دي إيه؟** بيانات مستخدم ولا تحكم.]]
2. **Transport channel: how is it sent?** Alone or shared, and with which protection. [[**قناة النقل: بتتبعت إزاي؟** لوحدها ولا مشتركة، وبأنهي حماية.]]
3. **Physical channel: where is it really?** A carrier frequency and a code. [[**القناة المادية: فين بالظبط؟** تردد حامل وكود.]]

::: easy A letter
Logical = what you write. Transport = the envelope and the service (normal, express, shared). Physical = the actual van and road. [[المنطقية هي الكلام المكتوب. والنقل هو الظرف ونوع البريد. والمادية هي العربية والطريق.]]
:::
**Example.** You open a web page. Logical: DTCH, because it is traffic. Transport: DCH, because you have a dedicated channel. Physical: a carrier with the code $C_{16,3}$. [[**مثال:** بتفتح صفحة ويب. منطقية: DTCH لأنها بيانات. نقل: DCH لأن ليك قناة مخصصة. مادية: حامل معاه الكود $C_{16,3}$.]]
### 2. Logical channels [[القنوات المنطقية]]
| Logical channel [[القناة المنطقية]] | Direction [[الاتجاه]] | Carries [[بتشيل]] |
|---|---|---|
| **DTCH** dedicated traffic channel [[قناة حركة مخصصة]] | both [[الاتجاهين]] | data of one user [[بيانات مستخدم واحد]] |
| **CTCH** common traffic channel [[قناة حركة مشتركة]] | down [[نازل]] | data for many users [[بيانات لناس كتير]] |
| **BCCH** broadcast control channel [[قناة إذاعة التحكم]] | down [[نازل]] | cell information [[معلومات الخلية]] |
| **PCCH** paging control channel [[قناة تحكم النداء]] | down [[نازل]] | paging [[النداء]] |
| **DCCH** dedicated control channel [[قناة تحكم مخصصة]] | both [[الاتجاهين]] | control of one user [[تحكم لمستخدم واحد]] |
| **CCCH** common control channel [[قناة تحكم مشتركة]] | both [[الاتجاهين]] | control before a connection [[تحكم قبل الاتصال]] |
### 3. Transport channels [[قنوات النقل]]
| Transport channel [[قناة النقل]] | Direction [[الاتجاه]] | For [[لـ]] |
|---|---|---|
| **DCH** dedicated channel [[قناة مخصصة]] | both [[الاتجاهين]] | one user [[مستخدم واحد]] |
| **DSCH** downlink shared channel [[قناة نازلة مشتركة]] | down [[نازل]] | shared data, together with a DCH [[بيانات مشتركة، مع DCH]] |
| **BCH** broadcast channel [[قناة الإذاعة]] | down [[نازل]] | cell and system information [[معلومات الخلية والنظام]] |
| **PCH** paging channel [[قناة النداء]] | down [[نازل]] | paging [[النداء]] |
| **FACH** forward access channel [[قناة الوصول الأمامية]] | down [[نازل]] | the answer of the RNC to a phone [[رد الـ RNC على الموبايل]] |
| **RACH** random access channel [[قناة الوصول العشوائي]] | **up** [[طالع]] | the phone asks for access [[الموبايل بيطلب دخول]] |
| **CPCH** common packet channel [[قناة حزم مشتركة]] | **up** [[طالع]] | small packets, with fast power control [[حزم صغيرة، مع تحكم سريع في القدرة]] |

**Remember the direction:** only **RACH** and **CPCH** go up alone. Broadcast and paging always go down. [[**احفظ الاتجاه:** **RACH** و **CPCH** بس هما اللي طالعين لوحدهم. والإذاعة والنداء دايما نازلين.]]

Data is sent in **transport blocks**. One block takes 10 ms or a multiple of it. [[البيانات بتتبعت في **كتل نقل (transport blocks)**. الكتلة 10 ms أو مضاعفاتها.]]
!end
::: mcq
Q: "How the data is sent" describes... [["البيانات بتتبعت إزاي" ده وصف...]]
- logical channels [[القنوات المنطقية]]
* transport channels [[قنوات النقل]]
- physical channels [[القنوات المادية]]
- scrambling [[الخلط]]
> Logical is what, physical is the real code. [[المنطقية يعني إيه هي، والمادية هي الكود الفعلي.]]
Q: Which transport channel goes up? [[أنهي قناة نقل طالعة؟]]
- PCH
- BCH
- FACH
* RACH
> The phone asks for access. [[الموبايل بيطلب دخول.]]
Q: A physical channel in WCDMA is defined by... [[القناة المادية في WCDMA بتتحدد بـ...]]
- a time slot only [[فترة زمنية بس]]
* a frequency and codes [[تردد وأكواد]]
- a phone number [[رقم تليفون]]
- the RNC [[الـ RNC]]
> In GSM it is a carrier and a slot. [[في GSM هي حامل وفترة زمنية.]]
:::

## Power control
!ar **التحكم في القدرة**
### 1. Why [[ليه]]
All users share one frequency. A phone that is too loud destroys the cell for everybody. Power control keeps each phone at the **lowest power that still works**. [[كل المستخدمين على تردد واحد. موبايل صوته عالي يبوظ الخلية على الكل. التحكم في القدرة بيخلي كل موبايل على **أقل قدرة تكفي**.]]

| Direction [[الاتجاه]] | Why control the power [[ليه نتحكم في القدرة]] |
|---|---|
| **Uplink** [[الصاعد]] | near-far effect, more capacity, battery [[تأثير القريب والبعيد، وسعة أكتر، والبطارية]] |
| **Downlink** [[النازل]] | less interference to other cells, save base station power [[تداخل أقل على الخلايا التانية، وتوفير قدرة البرج]] |
### 2. The words [[الكلمات]]
::: sym
SIR | Signal to interference ratio, measured at the receiver | نسبة الإشارة إلى التداخل، بتتقاس عند المستقبِل
SIR target | The SIR that the loop tries to keep | الـ SIR المطلوب اللي الحلقة بتحاول تحافظ عليه
BLER | Block error rate: the part of the blocks that arrive wrong | معدل خطأ الكتل: نسبة الكتل اللي بتوصل غلط
TPC | Transmit power control bits: "up" or "down" | bits التحكم في القدرة: "زود" أو "قلل"
Pilot | A known signal that the tower always sends | إشارة دليلية: إشارة معروفة البرج بيبعتها دايما
:::
### 3. Three loops in order [[تلات حلقات بالترتيب]]
!fig pc | Inner loop between Node B and UE, outer loop between RNC and Node B.
!ar الحلقة الداخلية بين Node B والموبايل، والخارجية بين RNC و Node B.

1. **Open loop, before the connection.** The phone has no instructions yet. It measures the pilot, guesses the loss and starts with low power. If there is no answer, it tries again a little louder. [[**الحلقة المفتوحة، قبل الاتصال:** الموبايل لسه معندوش تعليمات. يقيس الـ pilot، ويخمن الفقد، ويبدأ بقدرة قليلة. لو محدش رد، يحاول تاني أعلى شوية.]]
2. **Inner loop, during the connection.** In every slot the Node B compares the SIR with the target. Too low: "up". Too high: "down". That is **1500 times per second**, faster than fast fading. [[**الحلقة الداخلية، أثناء الاتصال:** في كل فترة الـ Node B يقارن الـ SIR بالمطلوب. قليل: "زود". كتير: "قلل". ده **1500 مرة في الثانية**، أسرع من الخفوت السريع.]]
3. **Outer loop, slowly.** The RNC counts the wrong blocks (BLER). Too many errors: raise the SIR target. No errors at all: lower it, because power is wasted. [[**الحلقة الخارجية، ببطء:** الـ RNC يعد الكتل الغلط (BLER). أخطاء كتير: يعلّي الـ SIR المطلوب. مفيش أخطاء خالص: يقلله، لأن القدرة بتضيع.]]

The open loop guess is not exact, because uplink and downlink have different frequencies and fade differently. [[تخمين الحلقة المفتوحة مش دقيق، لأن الصاعد والنازل على ترددين مختلفين وخفوتهم مختلف.]]
### 4. The table to learn [[الجدول اللي تحفظه]]
| Loop [[الحلقة]] | Who [[مين]] | How often [[كل قد إيه]] |
|---|---|---|
| **Open** [[المفتوحة]] | the phone alone [[الموبايل لوحده]] | only at the start [[في البداية بس]] |
| **Inner (closed)** [[الداخلية (مقفولة)]] | Node B sends TPC bits to the phone [[الـ Node B يبعت TPC للموبايل]] | **1500 times per second** [[1500 مرة في الثانية]] |
| **Outer (closed)** [[الخارجية (مقفولة)]] | RNC changes the SIR target in the Node B [[الـ RNC يغير المطلوب في الـ Node B]] | every 10 ms or more [[كل 10 ms أو أكتر]] |

**One sentence for the exam:** the outer loop sets the target, the inner loop follows it, the open loop starts it. [[**جملة للامتحان:** الخارجية بتحدد المطلوب، والداخلية بتمشي وراه، والمفتوحة بتبدأ.]]

::: easy Driving a car
Open loop: you guess the first pressure on the pedal. Inner loop: your foot makes tiny corrections all the time to keep 60. Outer loop: you decide that the target should be 50 because the road is wet. [[المفتوحة: بتخمن أول دوسة بنزين. الداخلية: رجلك بتظبط كل لحظة عشان تفضل على 60. الخارجية: قررت إن المطلوب يبقى 50 عشان الأرض مبلولة.]]
:::
!end
::: mcq
Q: The inner loop power control runs at... [[الحلقة الداخلية بتشتغل على...]]
- 100 Hz
* 1500 Hz
- 15 Hz
- 3.84 MHz
> Once in each slot: 15 slots per 10 ms. [[مرة في كل فترة: 15 فترة كل 10 ms.]]
Q: Which loop changes the SIR target? [[أنهي حلقة بتغير الـ SIR المطلوب؟]]
- open [[المفتوحة]]
- inner [[الداخلية]]
* outer [[الخارجية]]
- none [[ولا واحدة]]
> The RNC looks at the block errors. [[الـ RNC بيبص على أخطاء الكتل.]]
Q: The TPC bits are sent by... [[الـ TPC bits بيبعتها...]]
* Node B
- RNC
- MSC
- HLR
> Up or down, 1500 times each second. [[زود أو قلل، 1500 مرة في الثانية.]]
:::

## Evolution
!ar **تطور 3G: HSDPA و HSUPA و HSPA+**
### 1. The big change [[التغيير الكبير]]
The first 3G (Release 99) gives each user a fixed rate and changes the **power** to follow the channel. HSDPA does the opposite: the power is constant and the **speed** changes. [[أول 3G (Release 99) بيدي كل مستخدم سرعة ثابتة ويغير **القدرة** حسب القناة. HSDPA بيعمل العكس: القدرة ثابتة و**السرعة** بتتغير.]]

| | Release 99 | HSDPA |
|---|---|---|
| **Near user** [[مستخدم قريب]] | less power, QPSK, rate 1/3 [[قدرة أقل]] | same power, **16-QAM, rate 3/4** [[نفس القدرة وسرعة أعلى]] |
| **Far user** [[مستخدم بعيد]] | more power, QPSK, rate 1/3 [[قدرة أكتر]] | same power, **QPSK, rate 1/3** [[نفس القدرة وسرعة أقل]] |

The phone reports the quality of the channel with the **CQI**. [[الموبايل بيبلغ عن جودة القناة بالـ **CQI**.]]
### 2. The words [[الكلمات]]
::: sym
HSDPA | High-speed downlink packet access | وصول الحزم النازل عالي السرعة
HSUPA | High-speed uplink packet access | وصول الحزم الصاعد عالي السرعة
HSPA+ | Evolved high-speed packet access | وصول الحزم عالي السرعة المطور
AMC | Adaptive modulation and coding | تضمين وتشفير متكيف
CQI | Channel quality indicator | مؤشر جودة القناة
H-ARQ | Hybrid automatic repeat request: ask again, but keep the bad copy | طلب إعادة تلقائي هجين: اطلب تاني بس احتفظ بالنسخة البايظة
TTI | Transmission time interval: time of one packet | زمن الإرسال: وقت الحزمة الواحدة
MIMO | Multiple input multiple output: several antennas at both sides | مداخل ومخارج متعددة: كذا هوائي في الناحيتين
MAC-hs | The new layer in the Node B that controls HSDPA | الطبقة الجديدة في الـ Node B اللي بتتحكم في HSDPA
:::
### 3. The six ideas of HSDPA [[الست أفكار بتاعة HSDPA]]
1. **Adaptive modulation and coding.** Good channel: 16-QAM and little protection. Bad channel: QPSK and much protection. [[**تضمين وتشفير متكيف:** قناة كويسة: 16-QAM وحماية قليلة. قناة وحشة: QPSK وحماية كتير.]]
2. **Fast scheduling in the Node B.** The RNC is far away. The Node B knows the channel now, and gives the next 2 ms to a user with a good channel. [[**جدولة سريعة في الـ Node B:** الـ RNC بعيد. الـ Node B عارف القناة دلوقتي، فيدي الـ 2 ms الجاية لواحد قناته كويسة.]]
3. **H-ARQ with soft combining.** A wrong packet is not thrown away. It is joined with the second copy. Two bad copies can make one good packet. [[**H-ARQ مع الدمج:** الحزمة الغلط مش بتترمي. بتتجمع مع النسخة التانية. نسختين وحشين ممكن يعملوا واحدة سليمة.]]
4. **Short TTI of 2 ms** (before: 10 ms). Faster reaction and smaller delay. [[**TTI قصير 2 ms** (كان 10 ms): رد فعل أسرع وتأخير أقل.]]
5. **New shared channels.** Up to 15 codes with **SF 16** are shared by all users. [[**قنوات مشتركة جديدة:** لحد 15 كود بـ **SF 16** كل المستخدمين بيشاركوا فيها.]]
6. **New MAC-hs layer** in the Node B. It does points 1 to 3. [[**طبقة MAC-hs جديدة** في الـ Node B، بتعمل النقط من 1 لـ 3.]]

| HSDPA channel [[قناة HSDPA]] | Direction and job [[الاتجاه والشغل]] | SF |
|---|---|---|
| **HS-PDSCH** | down, the data. It carries the transport channel HS-DSCH [[نازل، البيانات]] | **16** |
| **HS-SCCH** | down, says who gets what [[نازل، مين ياخد إيه]] | 128 |
| **HS-DPCCH** | up, ACK and CQI [[صاعد، التأكيد وجودة القناة]] | 256 |

**ACK** means acknowledgement: "the packet arrived". [[**ACK** يعني تأكيد: "الحزمة وصلت".]]
### 4. Three schedulers [[تلات طرق جدولة]]
The scheduler decides who gets the next 2 ms. [[المجدول (scheduler) بيقرر مين ياخد الـ 2 ms الجاية.]]

| Scheduler [[المجدول]] | Gives the channel to [[بيدي القناة لـ]] | Result [[النتيجة]] |
|---|---|---|
| **Round Robin** [[بالدور]] | each in turn [[كل واحد بدوره]] | fair time, poor speed [[عادل في الوقت وسرعته ضعيفة]] |
| **Max SIR** [[أقوى إشارة]] | the best channel [[صاحب أحسن قناة]] | fastest, not fair [[الأسرع ومش عادل]] |
| **Proportional Fair** [[عادل بالتناسب]] | the channel that is best against its own average [[اللي قناته أحسن من متوسطه هو]] | good and fair, the usual choice [[كويس وعادل، الاختيار المعتاد]] |
### 5. Calculate the speed [[احسب السرعة]]
::: rule HSDPA throughput
$$R=\frac{3.84\text{ Mcps}\times b\times r\times n_c}{16}$$
The 16 is the SF. It is always 16 in HSDPA. [[الـ 16 هي الـ SF، ودايما 16 في HSDPA.]]
:::
::: sym
$R$ | Speed of the user (throughput) | سرعة المستخدم | Mb/s
$b$ | Bits per symbol: QPSK 2, 16-QAM 4 | عدد الـ bits في الرمز: QPSK اتنين، 16-QAM أربعة | bits
$r$ | Code rate: the part of the bits that is real data | نسبة التشفير: جزء الـ bits اللي بيانات حقيقية | none
$n_c$ | Number of codes, 1 to 15 | عدد الأكواد، من 1 لـ 15 | codes
:::
1. 16-QAM, rate ¾, 5 codes: $\dfrac{3.84(4)(0.75)(5)}{16}=\mathbf{3.6}$ Mb/s [[مثال السلايد.]]
2. The maximum is 16-QAM, rate 1, 15 codes: $\dfrac{3.84(4)(1)(15)}{16}=\mathbf{14.4}$ Mb/s [[أقصى سرعة.]]

**Why 15 codes?** SF 16 gives 16 codes. One is kept for control, so 15 are for data. [[**ليه 15 كود؟** SF 16 بيدي 16 كود. واحد للتحكم، يبقى 15 للبيانات.]]
### 6. The releases [[الإصدارات]]
| | Release [[الإصدار]] | Speed [[السرعة]] |
|---|---|---|
| **UMTS**, 3G | R99, R4 | 2 Mb/s |
| **HSDPA**, 3.5G | R5 | 14.4 Mb/s down [[نازل]] |
| **HSUPA**, 3.75G | R6 | 5.76 Mb/s up [[صاعد]] |
| **HSPA+**, 3.9G | R7 | 21 down, 12 up, with 64-QAM and MIMO [[21 نازل و 12 صاعد]] |
| **Dual cell HSPA+**, 3.9G | R8 | 42 Mb/s, two carriers [[حاملين مع بعض]] |

One slide says 15.76 for HSUPA. It is a slip: the right number is 5.76. [[سلايد كاتب 15.76 لـ HSUPA. دي غلطة، والصح 5.76.]]

**HSUPA** (enhanced uplink) does the same ideas for the uplink: fast H-ARQ, scheduling in the Node B, and a TTI of 10 ms or 2 ms. New control channels: E-AGCH and E-RGCH give the permission, E-HICH sends the ACK. [[**HSUPA** بيعمل نفس الأفكار للصاعد: H-ARQ سريع، وجدولة في الـ Node B، و TTI إما 10 ms أو 2 ms. وقنوات تحكم جديدة: E-AGCH و E-RGCH بيدوا الإذن، و E-HICH بيبعت الـ ACK.]]

Problem 4.14 in [Sheet 5](#sheet5) calculates the HSUPA channel rates. Solve it after this part. [[مسألة 4.14 في [Sheet 5](#sheet5) بتحسب سرعات قنوات HSUPA. حلها بعد الجزء ده.]]

**HSPA+ speeds:** 64-QAM gives 21 Mb/s, MIMO with 16-QAM gives 28, and both together or two carriers give 42. Release 9 reaches 84 Mb/s. [[**سرعات HSPA+:** 64-QAM بيدي 21 Mb/s، و MIMO مع 16-QAM بيدي 28، والاتنين مع بعض أو حاملين بيدوا 42. و Release 9 بيوصل 84 Mb/s.]]
!end
::: q Try it: HSDPA
QPSK, rate ½, 10 codes. And if the channel gets better: 16-QAM, rate ¾, 10 codes? [[احسب السرعة في الحالتين.]]
!hint Use the formula twice. The power stays the same, only the speed changes.
!ar عوض مرتين. القدرة ثابتة والسرعة هي اللي بتتغير.
---
1. One QPSK ½ code: $\dfrac{3.84(2)(0.5)}{16}=0.24$ Mb/s [[سرعة كود واحد بـ QPSK.]]
2. 10 codes: $\mathbf{2.4}$ Mb/s [[اضرب في 10 أكواد.]]
3. One 16-QAM ¾ code: $\dfrac{3.84(4)(0.75)}{16}=0.72$ Mb/s, 10 codes: $\mathbf{7.2}$ Mb/s [[كود واحد بـ 16-QAM، وبعدين 10 أكواد.]]
:::
!do hsdpa
::: mcq
Q: Which HSDPA scheduler is the fairest in time but ignores the channel? [[أنهي مجدول الأعدل في الوقت بس مش بيبص على القناة؟]]
* Round Robin
- Max SIR
- Proportional Fair
- H-ARQ
> Each in turn. [[كل واحد بدوره.]]
Q: The TTI of HSDPA is... [[الـ TTI في HSDPA...]]
* 2 ms
- 10 ms
- 20 ms
- 0.5 ms
> Shorter, so it follows the channel faster. [[أقصر، فبيلحق القناة أسرع.]]
Q: H-ARQ with soft combining means... [[H-ARQ مع الدمج معناه...]]
- the phone deletes a wrong packet [[الموبايل يمسح الحزمة الغلط]]
* the phone keeps the wrong packet and adds the new copy to it [[الموبايل يحتفظ بالحزمة الغلط ويجمع عليها النسخة الجديدة]]
- the RNC sends everything twice [[الـ RNC يبعت كل حاجة مرتين]]
- there is no error correction [[مفيش تصحيح أخطاء]]
> Two bad copies together can make one good packet. [[نسختين وحشين مع بعض ممكن يعملوا واحدة سليمة.]]
Q: HSDPA follows a bad channel by... [[HSDPA بيتعامل مع القناة الوحشة بـ...]]
- raising the power [[زيادة القدرة]]
* lowering the rate (QPSK, more protection) [[تقليل السرعة (QPSK وحماية أكتر)]]
- using a longer TTI [[TTI أطول]]
- changing the scrambling code [[تغيير كود الخلط]]
> The power stays the same. The phone reports the channel with the CQI. [[القدرة ثابتة. والموبايل بيبلغ عن القناة بالـ CQI.]]
:::

=== lec5 | lectures | Chapter 5 | LTE (4G) and LTE-Advanced | Chapter 5, 61 slides, and the older version of 67 slides
## The road to 4G
!ar **الطريق للجيل الرابع (LTE)**
### 1. Why a new system [[ليه نظام جديد]]
People wanted Internet, not only calls. LTE throws away the circuit part: everything is an **IP packet**, even speech. That makes the network simple and fast. [[الناس عايزة إنترنت مش مكالمات بس. الـ LTE شال جزء الدوائر: كل حاجة **حزمة IP**، حتى الصوت. فالشبكة بقت بسيطة وسريعة.]]

LTE is **3GPP Release 8**. LTE-Advanced is **Release 10**. [[الـ LTE هو **Release 8**، والـ LTE-Advanced هو **Release 10**.]]
### 2. The words [[الكلمات]]
::: sym
LTE | Long term evolution: the 4G of 3GPP | التطور طويل المدى: الـ 4G
LTE-A | LTE-Advanced | الـ LTE المتقدم
OFDMA | Orthogonal frequency division multiple access: the LTE downlink | وصول متعدد بتقسيم التردد المتعامد: النازل في LTE
SC-FDMA | Single-carrier frequency division multiple access: the LTE uplink | وصول متعدد بتقسيم التردد بحامل واحد: الصاعد في LTE
PAPR | Peak to average power ratio: how high the peaks are | نسبة القمة إلى المتوسط في القدرة: القمم عالية قد إيه
MIMO | Multiple input multiple output: several antennas at both sides | مداخل ومخارج متعددة: كذا هوائي في الناحيتين
Latency | Delay: time until the packet arrives | التأخير: الوقت لحد ما الحزمة توصل
CoMP | Coordinated multipoint: several towers serve one user together | نقاط متعددة منسقة: كذا برج يخدموا مستخدم واحد
ICIC | Inter-cell interference coordination | تنسيق التداخل بين الخلايا
GUTI | Globally unique temporary identity: it hides the IMSI | هوية مؤقتة فريدة: بتخبي الـ IMSI
:::
### 3. The targets of LTE [[أهداف LTE]]
| Target [[الهدف]] | Value [[القيمة]] |
|---|---|
| **Peak speed in 20 MHz** [[أقصى سرعة في 20 MHz]] | 300 Mb/s down, 75 Mb/s up [[300 نازل و 75 صاعد]] |
| **Latency** [[التأخير]] | below 5 ms [[أقل من 5 ms]] |
| **Bandwidth** [[عرض النطاق]] | **1.4, 3, 5, 10, 15, 20 MHz** |
| **Antennas** [[الهوائيات]] | MIMO up to 4×4 [[لحد 4×4]] |
| **Movement** [[الحركة]] | best at 0 to 15 km/h, works up to 350 or 500 km/h [[الأحسن من 0 لـ 15 km/h، وشغال لحد 350 أو 500]] |
| **Duplex** [[الازدواج]] | FDD (25 bands) and TDD (11 bands) [[FDD بـ 25 نطاق و TDD بـ 11 نطاق]] |
| **Access** [[الوصول]] | **OFDMA** down, **SC-FDMA** up [[OFDMA نازل و SC-FDMA صاعد]] |

One slide says 150 Mb/s up, and another table says latency below 10 ms. [[سلايد كاتب 150 Mb/s صاعد، وجدول تاني كاتب تأخير أقل من 10 ms.]]
### 4. Why the uplink is different [[ليه الصاعد مختلف]]
1. OFDMA adds many carriers, so sometimes they all peak together. The **PAPR** is high. [[الـ OFDMA بيجمع حوامل كتير، فساعات قممهم تيجي مع بعض. يعني الـ **PAPR** عالي.]]
2. A high PAPR needs a large amplifier that wastes energy. That is fine in a tower, not in a phone. [[PAPR عالي محتاج مكبر كبير بيضيع طاقة. ده عادي في البرج، مش في الموبايل.]]
3. **SC-FDMA** has a lower PAPR, so the battery of the phone lives longer. [[**SC-FDMA** الـ PAPR بتاعه أقل، فبطارية الموبايل تعيش أكتر.]]
### 5. LTE-Advanced: more of everything [[LTE-Advanced: أكتر من كل حاجة]]
- **Carrier aggregation**: up to five carriers of 20 MHz work as one of **100 MHz**. [[**تجميع الحوامل (carrier aggregation):** لحد 5 حوامل كل واحد 20 MHz يشتغلوا كأنهم واحد **100 MHz**.]]
- **More antennas**: MIMO 8×8 down and 4×4 up. [[**هوائيات أكتر:** MIMO لحد 8×8 نازل و 4×4 صاعد.]]
- **Relay nodes**: small stations that bring the signal to the edge of the cell. [[**محطات ترحيل (relay):** محطات صغيرة بتوصل الإشارة لحافة الخلية.]]
- **CoMP**: several base stations serve one user together, so an interferer becomes a helper. [[**CoMP:** كذا برج يخدموا مستخدم واحد، فاللي كان بيعمل تداخل يبقى بيساعد.]]
- **HetNet with ICIC**: small cells inside big ones, with rules that keep them from disturbing each other. HetNet means heterogeneous network. [[**HetNet مع ICIC:** خلايا صغيرة جوه الكبيرة، مع قواعد تمنعهم يشوشوا على بعض. HetNet يعني شبكة غير متجانسة.]]

**Speed of LTE-Advanced:** 1 Gb/s down and 500 Mb/s up. Spectral efficiency: 3 bit/s/Hz down and 1.5 up. [[**سرعة LTE-Advanced:** 1 Gb/s نازل و 500 Mb/s صاعد. وكفاءة الطيف 3 bit/s/Hz نازل و 1.5 صاعد.]]
### 6. All speeds in one table [[كل السرعات في جدول واحد]]
| System [[النظام]] | Generation [[الجيل]] | Peak [[أقصى سرعة]] |
|---|---|---|
| GSM | 2 | 9.6 kb/s |
| GPRS | 2.5 | 171.2 kb/s |
| EDGE | 2.75 | 384 kb/s |
| UMTS | 3 | 2 Mb/s |
| HSDPA | 3.5 | 14.4 Mb/s |
| HSPA+ | 3.9 | 42 to 84 Mb/s [[من 42 لـ 84]] |
| **LTE** | 4 | **300 Mb/s** |
| **LTE-A** | 4 | **1 Gb/s** |
### 7. Security and the other family [[الأمان والعيلة التانية]]
| Security [[الأمان]] | With [[بـ]] |
|---|---|
| mutual authentication [[تحقق متبادل]] | EPS-AKA |
| encryption [[تشفير]] | AES, SNOW 3G |
| integrity: nobody changed the message [[سلامة الرسالة: محدش غيرها]] | EIA1, EIA2 |
| hide the IMSI [[إخفاء الـ IMSI]] | **GUTI** |
| links inside the network [[الوصلات جوه الشبكة]] | IPsec |

**The other family is IEEE:** WiFi (802.11) and WiMAX (802.16). LTE was 3GPP's answer to WiMAX. [[**العيلة التانية IEEE:** الـ WiFi (802.11) والـ WiMAX (802.16). الـ LTE كان رد 3GPP على WiMAX.]]

| WiFi | 802.11 | b | a | g |
|---|---|---|---|---|
| GHz | 2.4 | 2.4 | 5 | 2.4 |
| Mb/s | 2 | 11 | 54 | 54 |

WiMAX started with 30 to 40 Mb/s and later reached 1 Gb/s for fixed stations. [[الـ WiMAX بدأ بـ 30 لـ 40 Mb/s، وبعدين وصل 1 Gb/s للمحطات الثابتة.]]
!end
::: mcq
Q: LTE uplink uses... [[الصاعد في LTE بيستخدم...]]
- OFDMA
* SC-FDMA
- WCDMA
- TDMA
> A single carrier keeps the peak power low for the phone. [[الحامل الواحد بيخلي قمة القدرة قليلة على الموبايل.]]
Q: Carrier aggregation in LTE-A gives at most... [[تجميع الحوامل في LTE-A بيدي لحد...]]
- 20 MHz
- 40 MHz
* 100 MHz
- 1 GHz
> Five carriers of 20 MHz. [[5 حوامل كل واحد 20 MHz.]]
Q: LTE is 3GPP Release... [[الـ LTE هو Release رقم...]]
- 5
* 8
- 10
- 15
> LTE-Advanced is Release 10. [[الـ LTE-Advanced هو Release 10.]]
:::

## Architecture (learn this drawing)
!ar **بناء شبكة LTE (احفظ الرسمة)**
### 1. Learn the path first [[احفظ الطريق الأول]]
!fig lte | Two parts only: E-UTRAN (just eNBs) and the EPC. There is no RNC: its work moved to the eNB.
!ar جزئين بس: E-UTRAN (كله eNBs) والـ EPC. مفيش RNC، شغله راح للـ eNB.

There are two roads. This is the key to the drawing. [[فيه طريقين، وده مفتاح الرسمة.]]

1. **User data** (solid line): phone → **eNB** → **S-GW** → **P-GW** → Internet. [[**البيانات** (خط متصل): الموبايل ← **eNB** ← **S-GW** ← **P-GW** ← الإنترنت.]]
2. **Control** (dashed line): eNB → **MME** → **HSS**. [[**التحكم** (خط متقطع): eNB ← **MME** ← **HSS**.]]

The MME checks who you are and knows where you are, but it never touches your data. [[الـ MME بيتأكد انت مين وعارف انت فين، بس عمره ما بيلمس بياناتك.]]
### 2. Every block: name and job [[كل مربع: اسمه وشغلته]]
::: sym
UE | User equipment: the phone | جهاز المستخدم: الموبايل
eNB | Evolved Node B: the tower. It does all the radio work | الـ Node B المطور: البرج. بيعمل شغل الراديو كله
E-UTRAN | Evolved UMTS terrestrial radio access network: all the eNBs | شبكة الوصول الراديوي المطورة: كل الـ eNBs
EPC | Evolved packet core: the core network | قلب الحزم المطور: قلب الشبكة
MME | Mobility management entity: authentication, connections, and where the phone is | وحدة إدارة الحركة: التحقق والاتصالات ومكان الموبايل
HSS | Home subscriber server: the data of all subscribers, like the HLR | خادم المشتركين: بيانات كل المشتركين، زي الـ HLR
S-GW | Serving gateway: routes your data. It is the fixed point when you move between eNBs | بوابة الخدمة: بتوجه بياناتك. وهي النقطة الثابتة لما تتنقل بين الـ eNBs
P-GW | Packet data network gateway: the door to the Internet. It gives you the **IP address** | بوابة شبكة الحزم: باب الإنترنت. بتديك **عنوان IP**
PDN | Packet data network, for example the Internet | شبكة حزم البيانات، زي الإنترنت
QoS | Quality of service | جودة الخدمة
:::
**Jobs of the eNB:** admission control, giving resources, handover, ciphering, broadcast, header compression, sending lost packets again. [[**شغل الـ eNB:** التحكم في القبول، وتوزيع الموارد، والنقل، والتشفير، والإذاعة، وضغط العناوين، وإعادة إرسال الحزم الضايعة.]]

**Jobs of the gateways:** the S-GW also connects 2G and 3G and collects data for charging. The P-GW also controls the QoS and is the fixed point for WiFi. [[**شغل البوابات:** الـ S-GW كمان بتوصل 2G و 3G وبتجمع بيانات الحساب. والـ P-GW كمان بتتحكم في جودة الخدمة وهي النقطة الثابتة للـ WiFi.]]
### 3. The interfaces [[الوصلات]]
| Interface [[الوصلة]] | Between [[بين]] |
|---|---|
| **LTE-Uu** | phone and eNB, the radio [[الموبايل والبرج، الراديو]] |
| **X2** | eNB and eNB [[برج وبرج]] |
| **S1** | eNB and EPC. S1-MME for control, S1-U for data [[البرج والقلب. S1-MME للتحكم و S1-U للبيانات]] |
| **S6a** | MME and HSS |
| **S11** | MME and S-GW |
| **S5** | S-GW and P-GW |
| **SGi** | P-GW and Internet [[P-GW والإنترنت]] |

Learn **X2** and **S1** first. They are the ones that the questions ask about. [[احفظ **X2** و **S1** الأول. هما اللي عليهم الأسئلة.]]
### 4. What is new against 3G [[إيه الجديد عن 3G]]
- **No RNC.** Its work moved into the eNB. UMTS had four levels (Node B, RNC, SGSN, GGSN). LTE has two (eNB, gateway). That is why it is called **flat**, and it has less delay and less cost. [[**مفيش RNC:** شغله راح للـ eNB. الـ UMTS كان 4 مستويات، والـ LTE اتنين بس. عشان كده اسمها **شبكة مسطحة (flat)**، وتأخيرها وتكلفتها أقل.]]
- **eNBs talk directly** over X2, for example to prepare a handover. [[**الـ eNBs بيكلموا بعض** على X2، مثلا عشان يجهزوا النقل.]]
- **Handover in LTE is hard**: one eNB at a time. But it is prepared over X2, so it is very fast. [[**النقل في LTE صلب:** برج واحد في المرة. بس بيتجهز على X2 فبيبقى سريع جدا.]]
### 5. Three states of the phone [[تلات حالات للموبايل]]
| State of the phone [[حالة الموبايل]] | IP address [[عنوان IP]] | Who knows where it is [[مين عارف مكانه]] |
|---|---|---|
| **Detached**: off or not registered [[منفصل: مقفول أو مش مسجل]] | no [[لأ]] | nobody [[محدش]] |
| **Idle**: registered but quiet [[خامل: مسجل بس ساكت]] | yes [[أيوه]] | the network knows a **tracking area** [[الشبكة عارفة **منطقة التتبع**]] |
| **Active**: sending data [[نشط: بيبعت بيانات]] | yes [[أيوه]] | the **eNB** knows the cell [[الـ **eNB** عارف الخلية]] |

In idle the phone sleeps most of the time and wakes up to listen. This is **DRX**, discontinuous reception. To reach it, the network must page the tracking area. [[في الخمول الموبايل نايم معظم الوقت وبيصحى يسمع. ده اسمه **DRX**، استقبال متقطع. وعشان الشبكة توصله لازم تنادي في منطقة التتبع.]]

An active phone can be **in sync** (sends and receives) or **out of sync** (only receives). [[الموبايل النشط ممكن يبقى **متزامن** (بيبعت ويستقبل) أو **مش متزامن** (بيستقبل بس).]]

::: easy A hotel
eNB = the door of your floor. MME = the reception: it knows who and where you are, but never carries your bags. S-GW = the lift for the bags. P-GW = the street door: it gives you an address. HSS = the guest register. [[الـ eNB باب الدور بتاعك. الـ MME الريسبشن: عارف انت مين وفين بس مش بيشيل شنط. الـ S-GW أسانسير الشنط. الـ P-GW باب الشارع وبيديك العنوان. الـ HSS دفتر النزلاء.]]
:::
!end
!app build lte
::: mcq
Q: Which block gives the UE its IP address? [[أنهي مربع بيدي الموبايل عنوان IP؟]]
- MME
- S-GW
* P-GW
- HSS
> P for the packet data network. [[الـ P يعني شبكة حزم البيانات.]]
Q: eNBs talk to each other through... [[الـ eNBs بيكلموا بعض عن طريق...]]
- S1
* X2
- Iur
- S6a
> S1 goes to the core. [[الـ S1 رايح للقلب.]]
Q: Which block only does control and never carries user data? [[أنهي مربع بيعمل تحكم بس وعمره ما بيشيل بيانات؟]]
- S-GW
- P-GW
* MME
- eNB
> Its line in the drawing is dashed. [[خطه في الرسمة متقطع.]]
:::

## Why OFDM
!ar **ليه OFDM: موجات كتير بطيئة**
### 1. The enemy: delay spread [[العدو: انتشار التأخير]]
1. The signal arrives on many paths, so copies of a symbol come 2 to 3 µs late. This is the **delay spread**. [[الإشارة بتوصل من مسارات كتير، فنسخ الرمز بتتأخر 2 لـ 3 µs. ده اسمه **انتشار التأخير (delay spread)**.]]
2. In a fast system with one carrier a symbol is shorter than that. A 10 MHz carrier has symbols of only 0.1 µs. [[في نظام سريع بحامل واحد، الرمز أقصر من كده. حامل 10 MHz رمزه 0.1 µs بس.]]
3. So the late copies fall into the following symbols. This is **ISI**, inter-symbol interference. [[فالنسخ المتأخرة بتقع على الرموز اللي بعدها. ده **ISI**، تداخل الرموز.]]
### 2. The idea [[الفكرة]]
Divide the fast stream into many slow streams, and send each on its own **subcarrier**. Each symbol is now much longer than the delay. [[قسّم التيار السريع لتيارات بطيئة كتير، وابعت كل واحد على **حامل فرعي (subcarrier)** لوحده. الرمز بقى أطول بكتير من التأخير.]]

| One wide carrier [[حامل واحد عريض]] | Many narrow carriers [[حوامل ضيقة كتير]] |
|---|---|
| short symbols, much ISI [[رموز قصيرة و ISI كتير]] | long symbols, little ISI [[رموز طويلة و ISI قليل]] |
| the channel is **frequency selective**: some parts fade, others do not [[القناة **بتختار ترددات**: أجزاء بتضعف وأجزاء لأ]] | each carrier sees a **flat** channel [[كل حامل شايف قناة **مسطحة**]] |
| a complex equaliser [[معادِل معقد]] | almost no equaliser [[تقريبا من غير معادِل]] |

::: easy Many slow bikes instead of one fast car
A fast car on a road with echoes crashes into its own echo. Many slow bikes carry the same load, and each one is so slow that the echo arrives while the same symbol is still running. [[عربية سريعة بتخبط في صدى صوتها. عجل كتير بطيء بيشيل نفس الحمل، وكل واحد بطيء لدرجة إن الصدى بيوصل وهو لسه في نفس الرمز.]]
:::
### 3. Symbols of this part [[رموز الجزء ده]]
::: sym
$\Delta f$ | Distance between two subcarriers. The sign is delta, it means difference | المسافة بين حاملين فرعيين. العلامة دلتا، يعني فرق | kHz
$T_b$ | Useful length of one OFDM symbol | الطول المفيد لرمز OFDM الواحد | µs
$X(k)$ | Symbol on the subcarrier number $k$ (frequency side) | الرمز على الحامل الفرعي رقم $k$ (ناحية التردد) | none
$x(n)$ | Time sample number $n$ (time side) | العينة الزمنية رقم $n$ (ناحية الزمن) | none
$N$ | Number of subcarriers, the size of the FFT | عدد الحوامل الفرعية، وهو حجم الـ FFT | none
$j$ | Imaginary unit: $j^2=-1$ | الوحدة التخيلية: $j^2=-1$ | none
FFT | Fast Fourier transform: from time to frequency | تحويل فورييه السريع: من الزمن للتردد | 
IFFT | Inverse FFT: from frequency to time | عكس تحويل فورييه السريع: من التردد للزمن | 
CP | Cyclic prefix: a copy of the end of the symbol, put at the start | بادئة دورية: نسخة من آخر الرمز بتتحط في أوله | 
:::
### 4. Orthogonal: they overlap but do not disturb [[متعامد: متداخلين بس مش بيأثروا على بعض]]
::: rule Orthogonality
$$\Delta f=\frac1{T_b}\qquad\Delta f=15\text{ kHz}\ \Rightarrow\ T_b=66.7\ \mu s$$
66.7 µs is much longer than the delay spread of 2 to 3 µs. [[66.7 µs أطول بكتير من التأخير (2 لـ 3 µs).]]
:::
At the peak of one subcarrier all the others are zero. So the spectra may **overlap**, and OFDM saves almost half of the band against FDM. [[عند قمة أي حامل فرعي، كل الباقي بصفر. فالأطياف ينفع **تتداخل**، والـ OFDM بيوفر تقريبا نص النطاق مقارنة بـ FDM.]]
### 5. Cyclic prefix [[البادئة الدورية CP]]
1. Put a **guard time** before every symbol. Late copies fall into it, and the receiver throws it away. So there is no ISI. [[حط **زمن حماية** قبل كل رمز. النسخ المتأخرة بتقع فيه، والمستقبِل يرميه. فمفيش ISI.]]
2. Do not leave it empty. Fill it with a **copy of the end of the symbol**. This is the cyclic prefix. [[متسيبوش فاضي. املاه بـ**نسخة من آخر الرمز**. ده الـ cyclic prefix.]]
3. With a copy, the receiver always sees complete periods of each subcarrier. So they **stay orthogonal**. [[مع النسخة، المستقبِل دايما يشوف دورات كاملة من كل حامل فرعي. فيفضلوا **متعامدين**.]]

Normal CP: **4.68 µs** (5.2 µs for the first symbol of a slot). Extended CP: **16.67 µs**, for very large cells. [[الـ CP العادي **4.68 µs** (و 5.2 لأول رمز في الفترة). والممتد **16.67 µs** للخلايا الكبيرة جدا.]]
### 6. The chain, in order [[السلسلة بالترتيب]]
!fig ofdm | IFFT in the transmitter, FFT in the receiver. Learn the order.
!ar الـ IFFT في المرسِل والـ FFT في المستقبِل. احفظ الترتيب.

1. **Transmitter:** bits → mapping → serial to parallel (S/P) → **IFFT** → parallel to serial (P/S) → add CP → send. [[**المرسِل:** bits، وبعدين تحويل لرموز، وبعدين من توالي لتوازي (S/P)، وبعدين **IFFT**، وبعدين من توازي لتوالي (P/S)، وبعدين زود CP، وابعت.]]
2. **Receiver:** remove CP → S/P → **FFT** → P/S → bits. [[**المستقبِل:** شيل CP، وبعدين S/P، وبعدين **FFT**، وبعدين P/S، وبعدين bits.]]

**Why the IFFT?** Nobody builds 1200 oscillators. The IFFT calculates the sum of all subcarriers in one step. [[**ليه IFFT؟** محدش هيعمل 1200 مذبذب. الـ IFFT بيحسب مجموع كل الحوامل الفرعية في خطوة واحدة.]]

**OFDM or OFDMA?** OFDM gives users different **times** only. OFDMA gives them different times **and frequencies**. [[**OFDM ولا OFDMA؟** الـ OFDM بيدي المستخدمين **أوقات** مختلفة بس. والـ OFDMA أوقات **وترددات** مختلفة.]]

**Weak points:** high PAPR, and it needs exact frequency and timing. A small frequency error destroys the orthogonality. This is **ICI**, inter-carrier interference. [[**العيوب:** PAPR عالي، ومحتاج تردد وتوقيت مظبوطين. غلطة صغيرة في التردد تبوظ التعامد. ده اسمه **ICI**، تداخل بين الحوامل.]]
### 7. The IFFT by hand, 4 subcarriers [[الـ IFFT بإيدك، 4 حوامل فرعية]]
1. Change bits to symbols. BPSK: 1 → +1, 0 → −1. [[حوّل الـ bits لرموز. في BPSK: الـ 1 يبقى +1، والـ 0 يبقى −1.]]
2. Put them in these four formulas: [[عوض بيهم في الأربع قوانين دول:]]

::: rule 4-point IFFT
$$x(0)=\frac{X_0+X_1+X_2+X_3}4\qquad x(1)=\frac{X_0+jX_1-X_2-jX_3}4$$
$$x(2)=\frac{X_0-X_1+X_2-X_3}4\qquad x(3)=\frac{X_0-jX_1-X_2+jX_3}4$$
They come from $x(n)=\dfrac14\sum X(k)\,j^{nk}$. [[القوانين دي جاية من $x(n)=\dfrac14\sum X(k)\,j^{nk}$.]]
:::
::: ex BPSK on 4 subcarriers {Chapter 5, example 5.1}
Bits 1100 1110 1000. Find the time samples of each symbol. [[هات العينات الزمنية لكل رمز.]]
---
1. 1 → +1, 0 → −1. Symbols: $(1,1,-1,-1)$, $(1,1,1,-1)$, $(1,-1,-1,-1)$ [[كل 4 bits رمز OFDM واحد.]]
2. Symbol 1: $x(0)=\dfrac{1+1-1-1}4=0$, $\ x(1)=\dfrac{1+j+1+j}4=0.5+j0.5$ [[أول عينتين من الرمز الأول.]]
3. Symbol 1: $x(2)=\dfrac{1-1-1+1}4=0$, $\ x(3)=\dfrac{1-j+1-j}4=0.5-j0.5$ [[تاني عينتين.]]
4. So symbol 1 is $\mathbf{0,\ 0.5+j0.5,\ 0,\ 0.5-j0.5}$ [[الرمز الأول كامل.]]
5. In the same way, symbol 2 is $\mathbf{0.5,\ j0.5,\ 0.5,\ -j0.5}$ [[الرمز التاني بنفس الطريقة.]]
6. Symbol 3 is $\mathbf{-0.5,\ 0.5,\ 0.5,\ 0.5}$ [[الرمز التالت.]]
7. Receiver: S/P, then the FFT gives $(1,1,-1,-1)$, demodulate: **1100** [[المستقبِل: الـ FFT بيرجع نفس الرموز، وبعدين الـ bits.]]
:::
::: ex QPSK on 4 subcarriers {Chapter 5, example 5.2}
Bits 11 00 11 10, phases: 11 = π/4, 01 = 3π/4, 00 = 5π/4, 10 = 7π/4. The slide puts the **phases** into the IFFT. [[السلايد بيحط **الزوايا** نفسها في الـ IFFT.]]
---
1. Pairs of bits become phases: $11\to\dfrac\pi4$, $00\to\dfrac{5\pi}4$, $11\to\dfrac\pi4$, $10\to\dfrac{7\pi}4$ [[كل 2 bits زاوية.]]
2. $x(0)=\dfrac14\left(\dfrac\pi4+\dfrac{5\pi}4+\dfrac\pi4+\dfrac{7\pi}4\right)$ $=\dfrac14\cdot\dfrac{14\pi}4=\mathbf{\dfrac{7\pi}8}$ [[اجمع الأربعة واقسم على 4.]]
3. $x(1)=\dfrac14\left(X_0-X_2+j(X_1-X_3)\right)$ $=\dfrac14\left(0-j\dfrac\pi2\right)=\mathbf{-j\dfrac\pi8}$ [[$X_0-X_2=0$، و $X_1-X_3=-\dfrac\pi2$.]]
4. $x(2)=\dfrac14\left(X_0+X_2-X_1-X_3\right)$ $=\dfrac14\left(\dfrac\pi2-3\pi\right)=\mathbf{-\dfrac{5\pi}8}$ [[القانون التالت.]]
5. $x(3)=\dfrac14\left(X_0-X_2-j(X_1-X_3)\right)$ $=\mathbf{+j\dfrac\pi8}$ [[القانون الرابع.]]
6. Receiver: the FFT gives the four phases back, and the table gives the bits **11 00 11 10** [[المستقبِل: الـ FFT يرجع الزوايا، والجدول يرجع الـ bits.]]

In a real system the complex points $e^{j\theta}$ go into the IFFT, not the angles. [[في الحقيقة اللي بيدخل الـ IFFT هو النقط المركبة $e^{j\theta}$ مش الزوايا.]]
:::
### 8. The FFT graph, if the question asks to draw [[رسمة الـ FFT لو السؤال طالبها]]
!fig fft4 | For the IFFT: take the conjugate of X, divide by 4, go through this graph, and take the conjugate again.
!ar للـ IFFT: خد مرافق X، واقسم على 4، وعدّي في الرسمة دي، وخد المرافق تاني.

1. Write the inputs in **bit-reversed order**: 0, 2, 1, 3. [[اكتب الدخل بترتيب **معكوس الـ bits**: 0، 2، 1، 3.]]
2. First stage: add and subtract the pairs (0, 2) and (1, 3). [[المرحلة الأولى: اجمع واطرح الأزواج.]]
3. Multiply the last line by $W_4^{-1}=-j$. [[اضرب آخر خط في $-j$.]]
4. Second stage: add and subtract again. [[المرحلة التانية: اجمع واطرح تاني.]]

$W$ is the **twiddle factor**, a fixed rotation. **Conjugate** means: change the sign of $j$. [[$W$ اسمه **معامل الدوران (twiddle factor)**. و**المرافق (conjugate)** يعني اعكس إشارة $j$.]]

::: watch Conjugate at the end
If you make the IFFT from the FFT graph, the output is the **conjugate**. So change the sign of $j$ once more. The transmitter slide forgets it for symbol 1 (it writes $0.5-j0.5$ first), but the receiver slide has the right order. [[لو عملت الـ IFFT من رسمة الـ FFT، الخرج بيبقى **المرافق**. فاعكس إشارة $j$ مرة كمان. سلايد المرسِل ناسيها في الرمز الأول، وسلايد المستقبِل صح.]]
:::
For **8 points** the order is 0, 4, 2, 6, 1, 5, 3, 7, and there are three stages. The factors are $W_8^{-1}=\frac{1-j}{\sqrt2}$, $W_8^{-2}=-j$, $W_8^{-3}=\frac{-1-j}{\sqrt2}$. [[لـ **8 نقط** الترتيب 0، 4، 2، 6، 1، 5، 3، 7، وفيه 3 مراحل، والمعاملات هي دي.]]

**LTE downlink:** the bits of each user are modulated separately. Then **resource element mapping** puts each user on his own subcarriers before the IFFT. The phone uses the FFT, selects its own elements, estimates the channel, equalises and demodulates. [[**النازل في LTE:** الـ bits بتاعة كل مستخدم بتتضمن لوحدها. وبعدين **resource element mapping** بيحط كل مستخدم على حوامله قبل الـ IFFT. والموبايل بالـ FFT ياخد الجزء بتاعه، ويقدّر القناة، ويعادل، ويفك.]]
!end
!app ofdm
::: q Try it: four subcarriers
BPSK, bits 1001. Find the four time samples. [[هات الأربع عينات الزمنية.]]
!hint Bits to +1 and −1, then the four formulas. Check that the FFT gives the symbols back.
!ar حول الـ bits لـ +1 و −1، وبعدين عوض في الأربع قوانين، وراجع إن الـ FFT بيرجع نفس الرموز.
---
1. Symbols: $X=(1,-1,-1,1)$ [[حوّل الـ bits.]]
2. $x(0)=\frac{1-1-1+1}4=\mathbf0$ [[القانون الأول.]]
3. $x(1)=\frac{X_0+jX_1-X_2-jX_3}4$ $=\frac{1-j+1-j}4=\mathbf{0.5-0.5j}$ [[القانون التاني.]]
4. $x(2)=\frac{1+1-1-1}4=\mathbf0$ [[القانون التالت.]]
5. $x(3)$ is the conjugate of $x(1)$: $\mathbf{0.5+0.5j}$ [[الأخير هو مرافق $x(1)$، لأن الرموز حقيقية.]]
:::
!do ifft
::: mcq
Q: The cyclic prefix is... [[الـ cyclic prefix هو...]]
- zeros after the symbol [[أصفار بعد الرمز]]
* a copy of the end of the symbol placed before it [[نسخة من آخر الرمز بتتحط قبله]]
- the training sequence [[تسلسل التدريب]]
- the DC subcarrier [[الحامل الفرعي في النص (DC)]]
> It keeps the carriers orthogonal. [[بيخلي الحوامل متعامدة.]]
Q: Subcarrier spacing 15 kHz gives a useful symbol of... [[مسافة 15 kHz بتدي رمز طوله المفيد...]]
- 15 µs
* 66.7 µs
- 4.68 µs
- 1 ms
> $1/15000$.
Q: OFDM saves bandwidth against FDM because... [[الـ OFDM بيوفر عرض نطاق عن FDM لأن...]]
* the spectra overlap without disturbing each other [[الأطياف متداخلة من غير ما تأثر على بعض]]
- it uses fewer users [[مستخدمينه أقل]]
- it has bigger guard bands [[مسافات الحماية أكبر]]
- it sends less data [[بيبعت بيانات أقل]]
> At the peak of one, all the others are zero. [[عند قمة أي واحد، الباقي كله بصفر.]]
Q: The input order of the 4-point FFT graph is... [[ترتيب الدخل في رسمة FFT الـ 4 نقط...]]
- 0, 1, 2, 3
* 0, 2, 1, 3
- 3, 2, 1, 0
- 0, 3, 1, 2
> Bit reversal: 00, 10, 01, 11. [[عكس الـ bits: 00 ثم 10 ثم 01 ثم 11.]]
:::

## Resource grid and frame
!ar **شبكة الموارد والإطار (هنا مسائل السرعة)**
### 1. The picture [[الصورة]]
Draw time to the right and frequency up. LTE cuts this area into small tiles. [[ارسم الزمن لليمين والتردد لفوق. الـ LTE بيقطع المساحة دي لمربعات صغيرة.]]

!fig grid | Time to the right, frequency up. One small square is one resource element.
!ar الزمن لليمين والتردد لفوق. كل مربع صغير هو resource element واحد.

::: easy A chessboard that costs money
Rows are frequencies, columns are times. The operator buys the height of the board (MHz). Every square carries 2, 4 or 6 bits. Count the squares in one second and multiply by the bits: that is the rate. [[الصفوف ترددات والأعمدة وقت. الشركة بتشتري ارتفاع اللوحة (MHz). كل مربع بيشيل 2 أو 4 أو 6 bits. عد المربعات في الثانية واضرب في الـ bits: دي السرعة.]]
:::
### 2. Names and symbols [[الأسماء والرموز]]
::: sym
RE | Resource element: one subcarrier for one symbol, the smallest tile | عنصر الموارد: حامل فرعي واحد في زمن رمز واحد، أصغر مربع | 
RB | Resource block: 12 subcarriers for one slot | كتلة الموارد: 12 حامل فرعي في فترة واحدة | 
$BW$ | Bandwidth of the carrier | عرض نطاق الحامل | MHz
$BW_{occ}$ | Occupied bandwidth: the part that is really used | العرض المشغول: الجزء المستخدم فعلا | MHz
Guard | Empty space at each edge of the band | مساحة فاضية على كل طرف من النطاق | MHz
Overhead | Part of the tiles that is not data: pilots and control | الجزء اللي مش بيانات: إشارات دليلية وتحكم | %
MIMO layers | Number of streams sent at the same time: 1, 2 or 4 | عدد التيارات اللي بتتبعت مع بعض: 1 أو 2 أو 4 | 
$N_{ref}$ | Helper number for the 1.4 MHz case | رقم مساعد لحالة 1.4 MHz | none
$\lfloor\ \rfloor$ | Round down | قرب لتحت | 
:::
### 3. The time ladder [[سلم الزمن]]
1. **Slot** = 0.5 ms = 7 symbols with normal CP (6 with extended). [[**الفترة (slot)** = 0.5 ms = 7 رموز مع CP العادي، و 6 مع الممتد.]]
2. **Subframe** = 2 slots = **1 ms** = 14 symbols. [[**الإطار الفرعي (subframe)** = فترتين = **1 ms** = 14 رمز.]]
3. **Frame** = 10 subframes = **10 ms** = 140 symbols. [[**الإطار (frame)** = 10 إطارات فرعية = **10 ms** = 140 رمز.]]
4. So in one second there are $14\times1000=\mathbf{14000}$ symbols. With extended CP there are 12000. [[يبقى في الثانية **14000** رمز. ومع CP الممتد 12000.]]
### 4. Count the tiles [[عد المربعات]]
::: rule Count
$$\text{RB}=12\times7=84\text{ RE}\qquad\text{extended CP: }12\times6=72\text{ RE}$$
One RB is $12\times15=180$ kHz wide and 0.5 ms long. [[الـ RB عرضه 180 kHz وطوله 0.5 ms.]]

One RE carries 2 bits (QPSK), 4 bits (16-QAM) or 6 bits (64-QAM). [[الـ RE بيشيل 2 bits مع QPSK، و 4 مع 16-QAM، و 6 مع 64-QAM.]]
:::
The scheduler gives **pairs** of RBs, so at least 1 ms. Each pair can have its own modulation and coding. [[المجدول بيدي **زوج** من الـ RBs، يعني 1 ms على الأقل. وكل زوج ممكن يبقى له تضمين وتشفير لوحده.]]
### 5. From the bandwidth to the blocks [[من عرض النطاق لعدد الكتل]]
::: rule Resource block calculation (all except 1.4 MHz)
$$RB=\frac{BW}{200\text{ kHz}}\qquad\text{subcarriers}=12\times RB$$
$$BW_{occ}=\text{subcarriers}\times15\text{ kHz}\qquad\text{guard}=\frac{BW-BW_{occ}}2$$
The guard is on **each** side. [[الـ guard على **كل** ناحية.]]
:::
**Why 200 kHz and not 180?** The block is 180 kHz. The extra 20 kHz is its share of the guard bands. [[**ليه 200 kHz مش 180؟** الكتلة 180 kHz، والـ 20 الزيادة نصيبها من مسافات الحماية.]]

| MHz | 1.4 | 3 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|---|
| RB | 6 | 15 | 25 | 50 | 75 | 100 |
| Subcarriers [[الحوامل الفرعية]] | 72 | 180 | 300 | 600 | 900 | 1200 |
| Occupied [[المشغول]] | 1.08 | 2.7 | 4.5 | 9 | 13.5 | 18 |
| Guard [[الحماية]] | 0.16 | 0.15 | 0.25 | 0.5 | 0.75 | 1 |
| FFT | 128 | 256 | 512 | 1024 | 1024 | 2048 |

Real LTE uses FFT 1536 for 15 MHz. The slide table says 1024. [[الـ LTE الحقيقي بيستخدم 1536 مع 15 MHz. جدول السلايد كاتب 1024.]]

::: watch 1.4 MHz is special
1. $N_{ref}=\lfloor1400/180\rfloor=7$ [[اقسم وقرب لتحت.]]
2. Guard $=\dfrac{1400-(7-1)180}2=160$ kHz on each side [[مسافة الحماية على كل ناحية.]]
3. Occupied: $1400-2(160)=1080$ kHz, so **6 RB** and 72 subcarriers [[المشغول 1080 kHz، يعني 6 كتل.]]
:::
### 6. From MHz to Mb/s [[من MHz لـ Mb/s]]
1. RB = $BW\div200$ kHz. [[عدد الكتل.]]
2. × 12: subcarriers. [[× 12 = الحوامل الفرعية.]]
3. × bits of one RE: bits in one OFDM symbol. [[× عدد الـ bits = bits الرمز الواحد.]]
4. × 14000: bits in one second. This is the **raw** rate. [[× 14000 = الـ bits في الثانية. دي السرعة **الخام**.]]
5. × (1 − overhead): only the data. [[× (1 − الـ overhead) = البيانات بس.]]
6. × MIMO layers. [[× عدد تيارات MIMO.]]

::: ex Data rate {Older Chapter 5, last slide}
20 MHz, 16-QAM, normal CP, 25% overhead. Rate with 1, 2×2 and 4×4 antennas? And 64-QAM with 4×4? [[السرعة مع هوائي واحد و 2×2 و 4×4؟ و 64-QAM مع 4×4؟]]
---
1. 20 MHz: $\dfrac{20000}{200}=100$ RB, $100(12)=1200$ subcarriers [[عدد الكتل والحوامل.]]
2. $1200(4)=4800$ bits per symbol [[16-QAM يعني 4 bits.]]
3. Raw: $4800(14000)=\mathbf{67.2}$ Mb/s [[السرعة الخام.]]
4. Real: $67.2(0.75)=\mathbf{50.4}$ Mb/s [[اخصم 25%.]]
5. 2×2: $50.4(2)=\mathbf{100.8}$ Mb/s, 4×4: $50.4(4)=\mathbf{201.6}$ Mb/s [[اضرب في عدد التيارات.]]
6. 64-QAM, 4×4: $1200(6)(14000)(0.75)(4)=\mathbf{302.4}$ Mb/s, about 300 [[64-QAM يعني 6 bits. ومن هنا جت الـ 300.]]
:::
### 7. Extra details of the slides [[تفاصيل زيادة من السلايدات]]
| Symbol length [[طول الرمز]] | CP | Whole symbol [[الرمز كله]] |
|---|---|---|
| normal, first in the slot [[عادي، أول رمز]] | 5.2 µs | 71.87 µs |
| normal, the other six [[عادي، الستة الباقيين]] | 4.68 µs | 71.35 µs |
| extended, all six [[ممتد، الستة كلهم]] | 16.67 µs | 83.33 µs |

Check: $71.87+6(71.35)=500$ µs, which is one slot. [[تأكد: المجموع 500 µs، يعني فترة كاملة.]]

- **Pilots** (reference signals) are known symbols spread over the grid. The receiver learns the channel from them. [[**الإشارات الدليلية (pilots):** رموز معروفة متوزعة على الشبكة. المستقبِل بيتعلم منها القناة.]]
- **Sampling rate** = FFT size × 15 kHz. For 5 MHz: $512\times15=7.68$ MHz. Only 300 subcarriers carry data. The one in the centre (DC) is empty. [[**سرعة العينات** = حجم الـ FFT × 15 kHz. مع 5 MHz تبقى 7.68 MHz. و 300 حامل بس فيهم بيانات، واللي في النص (DC) فاضي.]]
- **SFN** (system frame number) counts the frames from 0 to 1023. The slide writes 1103. [[**SFN** (رقم الإطار) بيعد من 0 لـ 1023. السلايد كاتب 1103.]]
- **Error coding:** convolutional 1/3 for control, **turbo 1/3** for data. [[**تشفير الأخطاء:** convolutional 1/3 للتحكم، و **turbo 1/3** للبيانات.]]
- The operator can move the centre frequency in steps of 100 kHz. [[الشركة تقدر تحرك التردد المركزي بخطوات 100 kHz.]]
!end
!app grid
::: q Try it: rate of a 10 MHz carrier
10 MHz, 16-QAM, 2×2 MIMO, 20% overhead. RBs, subcarriers, guard band, rate? [[هات عدد الكتل والحوامل ومسافة الحماية والسرعة.]]
!hint Blocks, subcarriers, bits, 14000, overhead, antennas.
!ar امشي بالترتيب: كتل، حوامل، bits، × 14000، overhead، هوائيات.
---
1. $10000/200=\mathbf{50}$ RB, $50(12)=\mathbf{600}$ subcarriers [[عدد الكتل والحوامل.]]
2. Occupied: $600(15)=9$ MHz. Guard: $\frac{10-9}2=\mathbf{0.5}$ MHz on each side [[العرض المشغول ومسافة الحماية.]]
3. Raw: $600(4)(14000)=33.6$ Mb/s [[السرعة الخام.]]
4. Overhead: $33.6(0.8)=26.9$ Mb/s [[اخصم 20%.]]
5. 2×2: $\mathbf{53.8}$ Mb/s [[اضرب في 2.]]
:::
!do rb
!do rate
::: mcq
Q: How many resource blocks in 10 MHz? [[كام كتلة موارد في 10 MHz؟]]
* 50
- 100
- 25
- 600
> $10000/200$.
Q: One resource element with 64-QAM carries... [[عنصر موارد واحد مع 64-QAM بيشيل...]]
- 2 bits
- 4 bits
* 6 bits
- 64 bits
> $\log_264$.
Q: One resource block (normal CP) has how many resource elements? [[كتلة موارد واحدة (CP عادي) فيها كام عنصر؟]]
- 12
- 72
* 84
- 180
> $12\times7$.
Q: The first symbol of a slot with normal CP is longer because... [[أول رمز في الفترة مع CP العادي أطول لأن...]]
- it carries more bits [[بيشيل bits أكتر]]
* its cyclic prefix is 5.2 µs, not 4.68 [[الـ cyclic prefix بتاعه 5.2 µs مش 4.68]]
- its subcarriers are wider [[حوامله أعرض]]
- it has no CP [[من غير CP]]
> 66.67 + 5.2 = 71.87 µs. Then the slot is exactly 0.5 ms. [[وكده الفترة تبقى 0.5 ms بالظبط.]]
:::

=== method | solve | How to solve any question | The same six moves, then the steps of every question type | Every chapter, sheet, quiz and the midterm
## Six moves for any question
Use the same six moves for every question. Even if you stop in the middle, you get marks for what you wrote.

!ar امشي بنفس الست خطوات في أي مسألة. حتى لو وقفت في النص هتاخد درجات على اللي كتبته.
::: rule The six moves
1. **Circle** every number and write its unit beside it.
2. **Name** what is asked: a distance, a number of users, a power, a rate?
3. **Match** the key words with the table below and write the formula **first**.
4. **Convert** before you calculate: dB to ratio, km/h to m/s, minutes to hours, simplex to duplex.
5. **Calculate** one line at a time, with a unit on every line.
6. **Check**: is the size sensible, did you round the right way, did you answer every part?
:::
!ar **1.** حط دايرة على كل رقم ووحدته. **2.** عايز إيه؟ **3.** اكتب القانون الأول. **4.** حول الوحدات. **5.** سطر سطر. **6.** راجع: الرقم منطقي؟ قربت صح؟ جاوبت كل الأجزاء؟
!do which
## See the word, know the question
The words of the question tell you its type. Cover the middle column and test yourself.

!ar الكلمة اللي في السؤال بتقولك هو أنهي نوع. غطي العمود اليمين واختبر نفسك.
| You read | Question type | Page |
|---|---|---|
| $i$, $j$, reuse distance | cluster geometry | [Q1](#q1) |
| MHz, simplex, duplex, control channels | channels per cell | [Q1](#q1) |
| area, R, "capacity of the system" | city capacity | [Q1](#q1) |
| dB, exponent, "smallest cluster" | smallest N | [Q2](#q2) |
| two exponents, "minimum radius" | minimum radius | [Q2](#q2) |
| threshold, speed, MSC | handoff time or margin | [Q2](#q2) |
| calls per hour, GoS, residents | Erlang B | [Q3](#q3) |
| isotropic, free space, gain | FSPL | [Q4](#q4) |
| "power at 1 km is", exponent | log-distance | [Q4](#q4) |
| antenna heights, urban | Hata | [Q4](#q4) |
| list of measurements | find n | [Q4](#q4) |
| codes and bits | spread and despread | [Q5](#q5) |
| orthogonal codes left | code tree | [Q5](#q5) |
| $E_b/I_0$, rif, Walsh | WCDMA users | [Q5](#q5) |
| QPSK or 16-QAM, code rate, codes | HSDPA | [Q5](#q5) |
| 156.25 bits, slot, frame | GSM timing | [Q6](#q6) |
| sectors, sites, customers | GSM capacity | [Q6](#q6) |
| resource blocks, MIMO, overhead | LTE rate | [Q6](#q6) |
| bits on 4 subcarriers | IFFT | [Q6](#q6) |
## Units and rounding
Most marks are lost here, not in the understanding. Do the conversion before you touch the formula.

!ar أكتر درجات بتضيع هنا، مش في الفهم.
| You have | You need | Do this |
|---|---|---|
| dB | ratio | $10^{dB/10}$ |
| ratio | dB | $10\log$ |
| W | dBm | $10\log(P\times1000)$ |
| dBW | dBm | + 30 |
| km/h | m/s | ÷ 3.6 |
| minutes | hours | ÷ 60 |
| simplex kHz | duplex kHz | × 2 |

| Round up | Round down |
|---|---|
| number of clusters, N, sites | channels per cell, users, codes |
!ar **لفوق:** لازم تغطي المدينة كلها. **لتحت:** مفيش نص قناة ولا نص مستخدم.
## When you are stuck
Never leave a question empty. There are marks for the formula, the units and the method.

!ar متسيبش سؤال فاضي أبدا.
::: tip Marks you can still get
1. Write the formula and what each letter means.
2. Do the conversion you know (dB, m/s, hours).
3. If part (a) fails, take a sensible value, write "assume N = 7", and solve (b) and (c) with it.
4. If the number looks wrong and you have no time, write one line: "expected about ..., check the units".
:::
!ar اكتب القانون، وحول الوحدات، ولو جزء (أ) وقف افرض رقم معقول واكتب assume وكمل باقي الأجزاء.
## Steps of Group 1: cells
!steps q1
## Steps of Group 2: interference and handoff
!steps q2
## Steps of Group 3: trunking
!steps q3
## Steps of Group 4: path loss
!steps q4
## Steps of Group 5: UMTS
!steps q5
## Steps of Group 6: GSM and LTE
!steps q6

=== solve | solve | The six question groups | Every calculation of the course in six groups | Grouped from the lectures, five sheets, two quizzes and the midterm
The final is out of **40**, with **four large questions**, solving only. Here every kind of calculation of the course is in six groups, and one large question can join two or three of them. Practise a type until its box is green, then take the [ten mock finals](#exams).

!ar الفاينال من 40، 4 أسئلة كبيرة وكلها حل. هنا كل أنواع المسايل متقسمة على 6 مجموعات، والسؤال الكبير ممكن يجمع مجموعتين أو تلاتة. حل كل نوع لحد ما الخانة بتاعته تبقى خضرا، وبعدين ادخل على الـ 10 امتحانات.
::: watch This is a grouping, not a leak
No past final of this course is on Moodle. These six groups hold **every kind of calculation** in the course, so whatever the four questions are, you have practised their parts here.
:::
!ar دي مش أسئلة متسربة. دي كل أنواع المسايل في المنهج، فأي سؤال ييجي هتكون اتمرنت عليه.
!app ready
## What came before
Look at the second column: the lecturer likes to use lecture examples with the same numbers.

!ar بص على العمود التاني: الدكتور بيحب يجيب أمثلة المحاضرة بنفس الأرقام.
| Group | Already asked in |
|---|---|
| 1. Cells and capacity | Midterm 1, Sheet 1 |
| 2. Interference and handoff | Midterm 3 and 5, Quiz 1, Sheets 1 and 2 |
| 3. Trunking | Midterm 4, Quiz 2, Sheet 2 |
| 4. Path loss | Midterm 2, Sheets 1 and 3 |
| 5. UMTS | Quiz 2, Sheet 5. **Not in the midterm** |
| 6. GSM and LTE | Sheet 4, lecture examples. **Not in the midterm** |
## A plan for three hours
The exam is from 8:45 to 11:45, so you have 180 minutes for four large questions: 35 to 40 minutes for each, and about 25 minutes for the review.

!ar 180 دقيقة على 4 أسئلة كبيرة: من 35 لـ 40 دقيقة للسؤال، و 25 دقيقة مراجعة في الآخر.
1. Read all four questions first: 5 minutes. Mark each one easy, medium or hard.
2. Start with the easiest. 40 minutes for each question at most.
3. After 40 minutes leave space and go to the next one.
4. Keep the last 25 minutes for units, rounding and missing parts.

=== q1 | solve | Group 1 | Cells, clusters and capacity | Lecture examples 1 to 6, Sheet 1, Midterm 1
## Cluster geometry
**What is happening.** You get the steps $i$ and $j$ between two cells with the same channels. They fix the size of the cluster, and with R they fix the distance D between the two cells.

!ar معاك $i,j,R$ وعايز $N$ والمساحة و $D$. تعويض مباشر.
::: steps Cluster geometry
**Spot it:** $i$, $j$, "reuse distance", "reuse factor".
1. $N=i^2+ij+j^2$
2. $A_{cell}=2.6R^2$, and the cluster is $N\times A_{cell}$
3. $Q=\sqrt{3N}$, then $D=Q\times R$
4. Reuse factor $=1/N$
**Trap:** N must be 1, 3, 4, 7, 9, 12, 13, 16, 19 ...
:::
::: ex N = 19, R = 2 km {Lecture example 3}
Find D and the cluster area.
---
1. $Q=\sqrt{57}=7.55$
2. $D=7.55(2)=\mathbf{15.1}$ km
3. Cluster area $=19(2.6)(2)^2=\mathbf{197.6}$ km²
:::
!do reuse
## Channels per cell from the band
**What is happening.** The band is a long ribbon. Cut it into channels, take away the control channels, and share the rest between the N cells of a cluster. Look for the word **simplex or duplex**, because a call needs two simplex channels.

!ar أهم كلمة: **simplex ولا duplex**. لو simplex اضرب عرض القناة في 2. وبعدها اطرح قنوات التحكم، واقسم على $N$ وقرب لتحت.
::: steps Channels per cell from the band
**Spot it:** total MHz, kHz per channel, control channels.
1. Duplex width: 2 × simplex if the band covers both directions
2. $S=$ band ÷ duplex width
3. Take the control channels away
4. $K=S/N$, round **down**
5. Users at one time $=K\times$ time slots
**Trap:** read if the control channels are "in the system" (before ÷ N) or "per cell" (after ÷ N).
:::
::: q Band of 24 MHz
24 MHz for both directions, simplex channel 30 kHz, 40 control channels in the system, N = 4, 8 users per channel.
---
1. Duplex channel: $2(30)=60$ kHz
2. $S=24000/60=\mathbf{400}$ channels
3. For traffic: $400-40=\mathbf{360}$
4. $K=360/4=\mathbf{90}$ per cell
5. $90(8)=\mathbf{720}$ calls at one time in a cell
:::
!do band
## Capacity of a city
**What is happening.** A cluster uses all channels once. So the capacity is the number of clusters that fit in the city, times the number of channels. A smaller N gives smaller clusters, so more of them fit.

!ar السلسلة: خلية ← cluster ← عدد الـ clusters (لفوق) ← السعة. والمقارنة: $N$ أصغر يعني سعة أكبر وتداخل أكتر.
::: steps Capacity of a city
**Spot it:** city area, R or cell area, total channels, "compare N = 4 and N = 7".
1. $A_{cell}=2.6R^2$ (skip it if the cell area is given)
2. $A_{cluster}=N\times A_{cell}$
3. $M=A_{city}/A_{cluster}$, round **up**
4. $C=M\times S$
5. Compare: smaller N, more capacity, more interference
**Trap:** S is used once in every **cluster**, not in every cell.
:::
::: q One city, two cluster sizes
1200 km², R = 1.8 km, 840 channels. Capacity for N = 4 and N = 7? Compare.
---
1. $A_{cell}=2.6(1.8)^2=\mathbf{8.42}$ km²
2. N = 4: cluster $33.7$ km², $1200/33.7=35.6$, so $M=\mathbf{36}$
3. $C=36(840)=\mathbf{30240}$ channels
4. N = 7: cluster $59$ km², $1200/59=20.3$, so $M=\mathbf{21}$
5. $C=21(840)=\mathbf{17640}$ channels
6. N = 4 gives 1.7 times the capacity, but D/R falls from 4.58 to 3.46, so there is **more interference**
:::
!do city

=== q2 | solve | Group 2 | Interference and handoff | Lecture examples 7 to 10, Sheets 1 and 2, Midterm 3 and 5, Quiz 1
## Smallest cluster from S/I
**What is happening.** The system needs a signal that is so many dB stronger than the interference. A larger N puts the interferers further away. You look for the **smallest N** that is far enough, because small N means capacity.

!ar حول الـ dB لرقم، هات $N$، وبعدين خد أول قيمة **مسموحة أكبر**.
::: steps Smallest cluster from S/I
**Spot it:** "S/I of at least ... dB", exponent n, "first tier".
1. Ratio: $r=10^{dB/10}$
2. $(3N)^{n/2}=6r$
3. $N\ge\frac13(6r)^{2/n}$
4. Take the **next valid** N
5. Check: $10\log\dfrac{(3N)^{n/2}}6$ is above the target
**Trap:** never put dB in the formula. For $n=4$: $N=\sqrt{6r/9}$.
:::
::: ex Midterm question 3 {18 dB, n = 3.5, choose from 3, 4, 7, 12}
Find N.
---
1. $r=10^{1.8}=63.1$
2. $(3N)^{1.75}=6(63.1)=378.6$
3. $3N=378.6^{1/1.75}=29.7$, so $N\ge9.9$
4. From the list: $\mathbf{N=12}$
5. Check: $10\log\dfrac{36^{1.75}}6=\mathbf{19.45}$ dB ✓
:::
!do minN
## S/I of a given cluster
**What is happening.** The same formula forwards. N is known, so calculate how clean the signal is. Sectors let the antenna hear fewer interferers: 2 or 1 in place of 6.

!ar العكس: معاك $N$ وعايز الـ dB. مع sectoring 120° اقسم على 2 بدل 6.
::: steps S/I of a given cluster
**Spot it:** N or $i,j$ is given, "is it enough?", sectors.
1. $N=i^2+ij+j^2$
2. $Q=\sqrt{3N}$
3. $S/I=Q^n/n_0$, with $n_0$ = 6 (omni), 2 (120°), 1 (60°)
4. $10\log$, then compare with the target
**Trap:** answer the question "is it enough?" with yes or no and the two numbers.
:::
::: ex Sheet 1.7 {i = 1, j = 2, n = 2.5, 15 dB needed}
Is the drawing good enough?
---
1. $N=1+2+4=\mathbf7$, $Q=\sqrt{21}=4.58$
2. $S/I=4.58^{2.5}/6=\mathbf{7.49}$
3. $10\log7.49=\mathbf{8.75}$ dB
4. $8.75<15$: **not enough**. Use a larger N or sectors.
:::
!do sir
## Minimum cell radius
**What is happening.** The signal comes from R with a small exponent. The interference comes from D − R with a large exponent, so it dies faster. In a larger cell this difference helps more. You look for the radius where it is just enough.

!ar الإشارة ماشية $R$ بـ $n_1$، والتداخل ماشي $D-R$ بـ $n_2$. اكتب المعادلة بالـ dB وهات $R$.
::: steps Minimum cell radius
**Spot it:** two exponents, one interferer, "minimum radius".
1. $D=\sqrt{3N}R$, so the interferer is at $D-R=kR$
2. $S/I=10n_2\log(kR)-10n_1\log R$
3. $=10n_2\log k+10(n_2-n_1)\log R$
4. Put it equal to the target and solve for $\log R$
5. $R=10^{(\ldots)}$ in km when $d_0=1$ km
**Trap:** power, gains and frequency cancel. Do not lose time on them.
:::
::: q Two exponents
N = 7, own cell $n_1=2.8$, interferer $n_2=4$, S/I at least 28 dB, one interferer, $d_0=1$ km.
---
1. $\sqrt{21}=4.583$, so $k=\mathbf{3.583}$
2. $40\log3.583=\mathbf{22.17}$
3. $22.17+12\log R=28$
4. $\log R=5.83/12=0.486$
5. $R=10^{0.486}=\mathbf{3.06}$ km
:::
!do minR
## Handoff time
**What is happening.** The mobile drives away. At one distance the level is $P_{HO}$ and the MSC starts to work. Further on the level is $P_{min}$ and the call is lost. The time to drive between these two points is the time of the MSC.

!ar مسافة عند $P_{HO}$ ومسافة عند $P_{min}$. الفرق على السرعة بالـ m/s.
::: steps Handoff time
**Spot it:** two power levels, speed, "how long does the MSC have".
1. $d_{HO}=d_0\,10^{(P_0-P_{HO})/10n}$
2. $d_{max}=d_0\,10^{(P_0-P_{min})/10n}$
3. $\Delta d=d_{max}-d_{HO}$
4. $v$ in m/s: km/h ÷ 3.6
5. $\Delta t=\Delta d/v$
**Trap:** $P_0-P_{HO}$ with a negative $P_{HO}$ is a sum: $5-(-85)=90$.
:::
::: ex Midterm question 5 {P0 = 5 dBm at 1 m, n = 3, −85 and −90 dBm, 60 km/h}
Limit distance, time, and what happens at 100 km/h?
---
1. $30\log d_{HO}=90$, $d_{HO}=\mathbf{1000}$ m
2. $30\log d_{max}=95$, $d_{max}=\mathbf{1468}$ m
3. $\Delta d=468$ m, $v=16.67$ m/s
4. $\Delta t=\mathbf{28.1}$ s
5. At 100 km/h the time falls to 16.8 s. The MSC needs a fixed time, so **ΔP must increase**.
:::
!do hand
## Margin for a given time
**What is happening.** The question above, backwards. The time is known, so you know the distance the mobile drives. Go back from the limit by this distance and read the power there.

!ar السؤال بالعكس: معاك الوقت وعايز الـ margin.
::: steps Margin for a given time
**Spot it:** "the handoff needs ... seconds", find ΔP.
1. $d_{max}$ from $P_{min}$
2. $d_{HO}=d_{max}-v\,t$
3. $P_{HO}=P_0-10n\log(d_{HO}/d_0)$
4. $\Delta P=P_{HO}-P_{min}$
**Trap:** the handoff point is **nearer** to the tower, so subtract.
:::
::: q The MSC needs 5 seconds
$P_0=0$ dBm at 1 m, $n=3$, $P_{min}=-90$ dBm, 108 km/h.
---
1. $30\log d_{max}=90$, $d_{max}=\mathbf{1000}$ m
2. $v=30$ m/s, $vt=150$ m, $d_{HO}=\mathbf{850}$ m
3. $P_{HO}=-30\log850=\mathbf{-87.9}$ dBm
4. $\Delta P=-87.9+90=\mathbf{2.1}$ dB
:::
!do margin

=== q3 | solve | Group 3 | Trunking and Erlang B | Lecture examples 11 to 13, Sheet 2, Midterm 4, Quiz 2
::: rule The table you need (Erlang B)
| Channels | 0.01 | 0.005 | 0.002 | 0.001 |
|---|---|---|---|---|
| 5 | 1.36 | 1.13 | 0.900 | 0.762 |
| 10 | 4.46 | 3.96 | 3.43 | 3.09 |
| 20 | 12.0 | 11.1 | 10.1 | 9.41 |
| 24 | 15.3 | 14.2 | 13.0 | 12.2 |
| 40 | 29.0 | 27.3 | 25.7 | 24.5 |
| 70 | 56.1 | 53.7 | 51.0 | 49.2 |
| 100 | 84.1 | 80.9 | 77.4 | 75.2 |
:::
!ar الصف = عدد القنوات في الخلية، والعمود = الـ GoS. والرقم اللي بيتقاطعوا فيه هو $A$ بالـ Erlang.
## Users of one system
**What is happening.** The cell can carry $A$ Erlang, and one user needs $A_u$ Erlang. Divide, and you know how many users fit. Then multiply by the number of cells.

**What is happening.** The table answers: how much traffic can this number of channels carry, if only so many calls may be refused? The row is the number of channels of one **cell**. The column is the GoS. The number is $A$ in Erlang.

!ar $A_u$ بالساعات، هات $A$ من الجدول، اقسم وقرب لتحت، واضرب في عدد الخلايا.
::: steps Users of one system
**Spot it:** calls per hour, minutes per call, GoS, channels per cell.
1. $A_u=\lambda H$, with $H$ in **hours**
2. $A$ from the table: row = channels, column = GoS
3. Users per cell $=A/A_u$, round **down**
4. System: × number of cells
5. Share: ÷ population × 100
**Trap:** 2 minutes = 2/60 hour. 90 seconds = 90/3600 hour.
:::
::: ex Midterm question 4 {800 000 people, X: 200 cells of 24 channels, 3 calls of 2 minutes, GoS 1%}
Users of system X and its share of the market.
---
1. $A_u=3(2/60)=\mathbf{0.1}$ Erlang
2. 24 channels, 1%: $A=\mathbf{15.3}$ Erlang
3. $15.3/0.1=\mathbf{153}$ users per cell
4. $153(200)=\mathbf{30600}$ users
5. $30600/800000=\mathbf{3.8}$%
:::
!do erl
## Two or three operators
**What is happening.** The same four lines for each operator. Write them in a **table**, so the examiner sees everything. The market share is the users divided by the population.

!ar نفس الخطوات لكل شركة، وبعدين اجمع. رتبهم في **جدول** عشان المصحح يشوف كل حاجة.
::: steps Several operators
**Spot it:** systems A, B, C in one city, "market penetration".
1. One $A_u$ for everybody
2. A table: channels, $A$, users per cell, cells, total
3. Share of each: total ÷ population
4. Add the totals for the last part
**Trap:** round the users per cell down **before** you multiply by the cells.
:::
::: q Two operators
500 000 people. X: 150 cells, 20 channels. Y: 60 cells, 40 channels. GoS 1%, 3 calls per hour, 2 minutes.
---
1. $A_u=3(2/60)=0.1$ Erlang
2. X: $12/0.1=120$ per cell, $\times150=\mathbf{18000}$, that is **3.6%**
3. Y: $29/0.1=290$ per cell, $\times60=\mathbf{17400}$, that is **3.48%**
4. Together $\mathbf{35400}$ users, **7.08%**
:::
!do oper
## The whole city
**What is happening.** Group 1 and Erlang B together. The area gives the number of cells, the band gives the channels of a cell, the table gives the traffic, and the traffic gives the users. This was question 1 of Quiz 2.

!ar ده سؤال كويز 2. بيجمع Group 1 مع Erlang: خلية ← cluster ← قنوات الخلية ← $A$ ← الإجمالي ← المستخدمين.
::: steps The whole city
**Spot it:** city area, N, R, MHz, kHz, GoS and traffic per user, all in one question.
1. $A_{cell}=2.6R^2$, clusters $M=A_{city}/(NA_{cell})$, round **up**
2. $S=$ band ÷ duplex channel, $K=S/N$, round **down**
3. $A$ per cell from the table
4. Total traffic $=A\times N\times M$
5. Users $=$ total ÷ $A_u$
6. Users per channel $=$ users ÷ $S$
**Trap:** the last part divides by $S$, all the channels, not by $K$.
:::
::: ex Quiz 2, question 1 {1300 km², N = 7, R = 2 km, 40 MHz, duplex 60 kHz, GoS 1%, 0.03 Erlang}
Clusters, channels per cell, traffic, users, users per channel.
---
1. $A_{cell}=10.4$ km², cluster $72.8$ km², $1300/72.8=17.9$, so $\mathbf{18}$ clusters
2. $S=40000/60=\mathbf{666}$, $K=666/7=\mathbf{95}$
3. The lecture reads the 100 row: $A=\mathbf{84.1}$ Erlang
4. Total $=84.1(7)(18)=\mathbf{10596.6}$ Erlang
5. Users $=10596.6/0.03=\mathbf{353220}$
6. $353220/666=\mathbf{530}$ users per channel
:::
::: q A smaller city
900 km², N = 4, R = 3 km, 14 MHz, duplex 50 kHz, GoS 1%, 0.04 Erlang per user.
---
1. $A_{cell}=23.4$, cluster $93.6$ km², $900/93.6=9.6$, so $\mathbf{10}$ clusters
2. $S=14000/50=\mathbf{280}$, $K=\mathbf{70}$ per cell
3. 70 channels at 1%: $A=\mathbf{56.1}$ Erlang
4. Total $=56.1(4)(10)=\mathbf{2244}$ Erlang
5. Users $=2244/0.04=\mathbf{56100}$
6. $56100/280=\mathbf{200}$ users per channel
:::
!do cityT

=== q4 | solve | Group 4 | Path loss and received power | Lecture 2 examples, Sheets 1 and 3, Midterm 2
## Free space
**What is happening.** In dB a link is a bank account. Start with the transmit power, add the two antenna gains, take away the path loss. What is left arrives.

!ar الـ FSPL بالـ dB، وبعدين اجمع الهوائيات واطرح الـ loss.
::: steps Free space
**Spot it:** "free space", "isotropic", "line of sight".
1. $FSPL=32.4+20\log f_{MHz}+20\log d_{km}$
2. $P_r=P_t+G_t+G_r-FSPL$
3. Other distances: subtract $20\log(d_2/d_1)$
4. Back to watts: $10^{dBm/10}$ mW
**Trap:** 500 m is 0.5 km. $P_t$ in dBm gives $P_r$ in dBm.
:::
::: ex Midterm question 2 {900 MHz, isotropic, 10 µW at 500 m}
Transmit power, and $P_r$ at 1, 5 and 30 km.
---
1. $P_r=10^{-5}$ W $=-50$ dBW
2. $FSPL(0.5)=32.4+59.08-6.02=\mathbf{85.46}$ dB
3. $P_t=-50+85.46=\mathbf{35.46}$ dBW
4. 1 km: $-50-20\log2=\mathbf{-56.02}$ dBW
5. 5 km: $-50-20\log10=\mathbf{-70}$ dBW
6. 30 km: $-50-20\log60=\mathbf{-85.56}$ dBW
:::
!do fspl
## Antenna gain from its size
**What is happening.** An antenna collects more when its area is large compared with the wavelength. So you need the area in m², the wavelength in m, and then the gain in dBi.

!ar معاك مقاس الهوائي: هات المساحة، وبعدين $G$، وبعدين dBi.
::: steps Antenna gain from its size
**Spot it:** horn or dish with dimensions, "effective aperture".
1. $\lambda=c/f$ in metres
2. $A_e=$ width × height in m² (× efficiency)
3. $G=4\pi A_e/\lambda^2$, then $10\log G$ in dBi
4. $FSPL$, then $P_r=P_t+2G-FSPL$ for two equal antennas
**Trap:** cm² to m² is ÷ 10000.
:::
::: q Two horns at 5 GHz
Horn 10 × 8 cm at both ends, 2 W, 500 m.
---
1. $\lambda=3\times10^8/5\times10^9=\mathbf{0.06}$ m
2. $A_e=0.1(0.08)=\mathbf{0.008}$ m²
3. $G=\dfrac{4\pi(0.008)}{0.06^2}=27.9=\mathbf{14.46}$ dBi
4. $FSPL=32.4+73.98-6.02=\mathbf{100.36}$ dB
5. $P_t=3$ dBW, $P_r=3+2(14.46)-100.36=\mathbf{-68.4}$ dBW
:::
!do horn
## Log-distance model
**What is happening.** Somebody measured the power at one distance. For every ten times further you lose $10n$ dB. If the distance is the unknown, turn the formula around.

!ar من power معروف لمسافة تانية. ولو المجهول المسافة اقلب القانون.
::: steps Log-distance model
**Spot it:** a power at a reference distance and an exponent.
1. Write $P_r(d_0)$ in dB (1 µW = −60 dBW = −30 dBm)
2. $P_r(d)=P_r(d_0)-10n\log\dfrac d{d_0}$
3. For a distance: $d=d_0\,10^{(P_r(d_0)-P_r)/10n}$
**Trap:** the ratio is $d/d_0$, not $d$.
:::
::: ex Sheet 1.5 {1 µW at 0.5 km, n = 3}
Power at 1, 2.5, 5 and 10 km.
---
1. $1\ \mu W=\mathbf{-60}$ dBW
2. 1 km: $-60-30\log2=\mathbf{-69.03}$ dBW
3. 2.5 km: $-60-30\log5=\mathbf{-80.97}$ dBW
4. 5 km: $-60-30\log10=\mathbf{-90}$ dBW
5. 10 km: $-60-30\log20=\mathbf{-99.03}$ dBW
:::
!do logd
## Hata models
**What is happening.** In a city nobody can calculate every building. The Hata formula was fitted to measurements. Choose it by the frequency, then calculate it in five short lines.

!ar اختار الموديل بالتردد، وقسم القانون 5 سطور.
::: steps Hata models
**Spot it:** urban, $h_b$, $h_m$, MHz.
1. Model: up to 1500 MHz Okumura-Hata, above it COST 231
2. $a(h_m)$ for the size of the city
3. Slope $=44.9-6.55\log h_b$
4. $L=$ constant + $f$ term − $13.82\log h_b$ − $a$ + slope × $\log d$ (+ $C_M$)
5. $P_r=P_t+G_t+G_r-L$
**Trap:** $a(h_m)$ can be negative, and then minus minus is plus. $C_M=3$ dB only downtown.
:::
::: q COST 231 in a medium city
2100 MHz, $h_b=30$, $h_m=1.5$ m, 2 km, 58 dBm with the antennas.
---
1. 2100 is above 1500: **COST 231**, $C_M=0$
2. $a=(1.11\log2100-0.7)1.5-(1.56\log2100-0.8)=\mathbf{0.10}$ dB
3. Slope $=44.9-6.55\log30=\mathbf{35.22}$
4. $L=46.3+112.62-20.41-0.10+10.60=\mathbf{149.0}$ dB
5. $P_r=58-149=\mathbf{-91}$ dBm
:::
!do hata
## Find n from measurements
**What is happening.** The measured points do not lie on one line exactly. The formula finds the slope with the smallest total squared error. A table with four columns is all you need.

!ar اعمل جدول 4 أعمدة، والباقي جمع وقسمة.
::: steps Find n from measurements
**Spot it:** a list of distances and powers, "minimum mean square error".
1. Make columns: $x_i=\log(d_i/d_0)$, $P_ix_i$, $x_i^2$
2. Add the last two columns
3. $n=-\dfrac{\sum P_ix_i}{10\sum x_i^2}$ when $P(d_0)=0$
4. Any other distance: $P=-10n\log(d/d_0)$
**Trap:** if $P(d_0)$ is not 0, use $P_i-P(d_0)$ in place of $P_i$.
:::
::: q Four measurements
100, 300, 1000, 2000 m: 0, −15, −32, −41 dBm. Find n and the power at 1.5 km.
---
1. $x$: 0, 0.477, 1, 1.301
2. $\sum Px=-(7.16+32+53.34)=\mathbf{-92.5}$
3. $\sum x^2=0.228+1+1.693=\mathbf{2.92}$
4. $n=92.5/29.2=\mathbf{3.17}$
5. $P(1.5\text{ km})=-31.7\log15=\mathbf{-37.3}$ dBm
:::
!do fitn

=== q5 | solve | Group 5 | UMTS: codes, users and HSDPA | Lecture 4 examples, Sheet 5, Quiz 2
## Spread, add, despread
**What is happening.** All users send at the same time, so their chips add in the air. Your code is the key: multiply and add, and all other users become zero because their codes are orthogonal to yours.

!ar اعمل جدول: سطر لكل مستخدم، اجمع الأعمدة، وبعدين اضرب في كود اللي عايزه واقسم على طول الكود.
::: steps Spread, add, despread
**Spot it:** codes and bits, "the transmitted signal", "recover the data of user".
1. Bit 0 is −1, bit 1 is +1
2. Each user: bit × code, one row
3. Add the **columns**: the signal in the air
4. Receiver: signal × code, add, ÷ length of the code
5. Positive: +1. Negative: −1. Zero: the code is not used
**Trap:** add columns, not rows. Check with one user before you go on.
:::
::: ex Sheet 4.1 {bits 1, −1, 1, 1 on four codes}
$C_1=(1,1,1,1),\ C_2=(1,-1,1,-1),\ C_3=(1,1,-1,-1),\ C_4=(1,-1,-1,1)$. Signal, and the bit of user 2.
---
1. User 1: $(1,1,1,1)$. User 2: $(-1,1,-1,1)$
2. User 3: $(1,1,-1,-1)$. User 4: $(1,-1,-1,1)$
3. Columns: $\mathbf{(2,2,-2,2)}$
4. × $C_2$: $2-2-2-2=-4$
5. $-4/4=\mathbf{-1}$ ✓
:::
!do spread
## Codes left in the tree
**What is happening.** The code tree is a cake. A fast user has a short code and takes a big piece. Every code above or below a used code is blocked. What is left is cut into the small pieces that voice users need.

!ar كل مستخدم بياخد $\frac1{SF}$ من الشجرة. اللي باقي × SF بتاع الصوت.
::: steps Codes left in the tree
**Spot it:** data users with kb/s, "how many voice users can still enter".
1. $SF=3840/R$ for each user (if it is not a power of 2, take the **lower** power of 2)
2. Used share $=\sum1/SF$
3. Voice SF from the voice code rate (30 kb/s gives 128)
4. Codes left $=(1-\text{used})\times SF_{voice}$
**Trap:** a fast user takes a **big** part of the tree: SF 4 is a quarter.
:::
::: q Fast and slow users
Data users: 960, 240, 240 and 120 kb/s. How many 30 kb/s voice codes are left?
---
1. SF: 4, 16, 16, 32
2. Used: $\frac14+\frac2{16}+\frac1{32}=\frac{13}{32}$
3. Voice: $3840/30=128$
4. $\left(1-\frac{13}{32}\right)128=\mathbf{76}$ codes
:::
!do ovsf
!app tree
## Users of a WCDMA cell
**What is happening.** Two things can fill the cell. Too much noise from the other users, or no free codes. Calculate both and take the **smaller** one.

!ar حدين وخد الأصغر. حول الـ dB الأول.
::: steps Users of a WCDMA cell
**Spot it:** $E_b/I_0$, rif, Walsh or code rate.
1. $G_p=3840/R_b$
2. $E_b/I_0$ from dB to ratio
3. $N=\dfrac{G_p}{(E_b/I_0)(1+rif)}+1$, round **down**
4. $N_{Walsh}=3840/R_{code}$
5. Answer: the **smaller** one
**Trap:** $G_p$ uses the bit rate, $N_{Walsh}$ uses the code rate. They are different numbers.
:::
::: ex Quiz 2, question 4 {7.5 kb/s, Walsh rate 30 kb/s}
(a) 10 dB, rif 0.6 (b) 5 dB, rif 0.2.
---
1. $G_p=3840/7.5=\mathbf{512}$ and $N_{Walsh}=3840/30=\mathbf{128}$
2. (a) $\dfrac{512}{10(1.6)}+1=\mathbf{33}$ users
3. (b) $5\text{ dB}=3.16$, $\dfrac{512}{3.16(1.2)}+1=135.9$
4. $135.9>128$, so $\mathbf{128}$ users: the codes are the limit
:::
!do wusers
## Processing gain and SNR
**What is happening.** Spreading hides the signal under the noise. Despreading brings it back stronger by the processing gain. In dB this is one addition.

!ar في الـ dB كل حاجة جمع: SNR الخارج = الداخل + $G_p$.
::: steps Processing gain and SNR
**Spot it:** signal in mW, noise in W, bit rate, "SNR after despreading".
1. $G_p=3840/R_b$, then $10\log G_p$
2. SNR in $=P_s/N$ in the **same** unit, then dB
3. SNR out $=$ SNR in + $G_p$ (dB)
**Trap:** mW against W. 20 mW is 0.02 W.
:::
::: q 19.2 kb/s
Signal 20 mW, noise 2.5 W. SNR before and after the receiver?
---
1. $G_p=3840/19.2=200=\mathbf{23}$ dB
2. In: $0.02/2.5=0.008=\mathbf{-21}$ dB
3. Out: $-21+23=\mathbf{2}$ dB (a ratio of 1.6)
:::
!do snr
## HSDPA throughput
**What is happening.** One code with SF 16 carries 3.84/16 million symbols in a second. Multiply by the bits of a symbol, by the useful part (code rate), and by the number of codes.

!ar هات سرعة كود واحد، واضرب في عدد الأكواد (أو متوسطها).
::: steps HSDPA throughput
**Spot it:** QPSK or 16-QAM, code rate, number of codes, TTI.
1. One code: $\dfrac{3.84\times b\times r}{16}$ Mb/s
2. $b$ = 2 for QPSK, 4 for 16-QAM, 6 for 64-QAM
3. Codes change with time: take the **average** number
4. Multiply
**Trap:** SF is always 16 here. All users together cannot pass 15 codes.
:::
::: ex Sheet 4.13, user 1 {16-QAM, rate ¾, codes 11, 8, 5, 10, 11, 2, 0, 0}
Average rate of user 1.
---
1. One code: $\dfrac{3.84(4)(0.75)}{16}=\mathbf{0.72}$ Mb/s
2. Average: $47/8=\mathbf{5.875}$ codes
3. $0.72(5.875)=\mathbf{4.23}$ Mb/s
:::
!do hsdpa

=== q6 | solve | Group 6 | GSM and LTE numbers | Lecture 3 and 5 examples, Sheet 4
## GSM timing
**What is happening.** Everything comes from two numbers: 156.25 bits and 0.577 ms in one slot. Multiply by 8 for a frame.

!ar كل الأرقام من رقمين: 156.25 bit و 0.577 ms.
::: steps GSM timing
**Spot it:** slot, guard bits, burst, frame, multiframe.
1. Bits in a slot: data bits + guard = 156.25
2. Rate $=156.25/0.577\text{ ms}=270.8$ kb/s
3. Frame $=8$ slots $=4.615$ ms $=1250$ bits
4. One user $=270.8/8=33.85$ kb/s
5. Several slots: slots × rate of one slot
**Trap:** 148 bits is without the guard. Add 8.25.
:::
::: ex Sheet 4, question 1 {148 bits, 577 µs slot, 8.25 guard bits}
Bit rate, bits and length of a frame.
---
1. $148+8.25=\mathbf{156.25}$ bits
2. $156.25/0.5769\text{ ms}=\mathbf{270.83}$ kb/s
3. Frame: $156.25(8)=\mathbf{1250}$ bits
4. $0.5769(8)=\mathbf{4.615}$ ms
:::
!do burst
## GSM customers and sites
**What is happening.** Cut the band into carriers, share them between sites and sectors, and multiply by the slots. This gives the users of a site. For the number of sites divide the customers by it.

!ar الـ band ← carriers ← في الموقع ← في الـ sector ← × 7 أو 8 مستخدمين ← × عدد المواقع. ولو عايز عدد المواقع: اقسم عدد السكان.
::: steps GSM customers and sites
**Spot it:** operators, sectors, traffic channels per carrier, number of sites or population.
1. Carriers $=$ band ÷ 0.2 MHz
2. Per site: ÷ N, per sector: ÷ 3, round **down**
3. Users: × traffic channels per carrier (7 or 8)
4. Known sites: multiply. Known population: divide and round **up**
**Trap:** 7 traffic channels per carrier when one slot is for control.
:::
::: q How many sites?
10 million customers, 10 MHz, 14 dB needed, $n=3.5$, 8 users per carrier. Cells and three-sector sites?
---
1. $10^{1.4}=25.1$, $(3N)^{1.75}=150.7$, $N\ge5.86$, so $\mathbf{N=7}$
2. Carriers: $10/0.2=50$, per cell $50/7=\mathbf7$
3. Users per cell: $7(8)=\mathbf{56}$
4. Cells: $10^7/56=\mathbf{178572}$ (round up)
5. Sites: $178572/3=\mathbf{59524}$
:::
!do gsm
!do sites
## GSM identities
**What is happening.** The numbers are put together from parts. What the **network** uses (IMSI, LAI) begins with MCC and MNC. What people **dial** (MSISDN) begins with CC and NDC.

!ar رص الأرقام بالترتيب. الـ IMSI من MCC و MNC. الـ MSISDN من CC و NDC.
::: steps GSM identities
**Spot it:** MCC, MNC, CC, NDC, LAC, CI.
1. IMSI = MCC + MNC + MSIN (15 digits)
2. MSISDN = CC + NDC + SN
3. LAI = MCC + MNC + LAC
4. CGI = LAI + CI
**Trap:** Egypt: MCC 602 but CC 20.
:::
!do ids
## LTE resource blocks and guard band
**What is happening.** A block is 180 kHz wide. Dividing by 200 kHz keeps 10% for the guard bands. Each guard band is half of what is not used.

!ar اقسم الـ BW على 200 kHz. والـ guard هو نص الفرق بين الـ BW واللي مستخدم.
::: steps LTE resource blocks
**Spot it:** LTE bandwidth, "how many subcarriers", "guard band".
1. $RB=BW/200$ kHz (1.4 MHz: 6 RB)
2. Subcarriers $=12\,RB$
3. Occupied $=$ subcarriers × 15 kHz
4. Guard on each side $=(BW-BW_{occ})/2$
**Trap:** 200 kHz is only the shortcut. One RB is 180 kHz wide.
:::
::: q 15 MHz
Resource blocks, subcarriers, occupied band, guard?
---
1. $15000/200=\mathbf{75}$ RB
2. $75(12)=\mathbf{900}$ subcarriers
3. $900(15)=\mathbf{13.5}$ MHz
4. $(15-13.5)/2=\mathbf{0.75}$ MHz on each side
:::
!do rb
## LTE data rate
**What is happening.** Count the bits of one symbol over all subcarriers. There are 14 000 symbols in a second. Take away the overhead, then multiply by the number of streams (MIMO).

!ar السلسلة: subcarriers × bits × 14000 × (1 − overhead) × MIMO.
::: steps LTE data rate
**Spot it:** QPSK, 16-QAM or 64-QAM, overhead, 2×2 or 4×4.
1. Subcarriers from the bandwidth
2. Bits per symbol: 2, 4 or 6
3. × 14000 symbols per second (12000 with extended CP)
4. × (1 − overhead)
5. × layers (2×2 gives 2, 4×4 gives 4)
**Trap:** 25% overhead means × 0.75, not × 0.25.
:::
::: ex Older Chapter 5, last slide {20 MHz, 64-QAM, 4×4, 25% overhead}
Peak rate?
---
1. $1200$ subcarriers, 6 bits each: $7200$ bits per symbol
2. $7200(14000)=\mathbf{100.8}$ Mb/s raw
3. $\times0.75=\mathbf{75.6}$ Mb/s
4. $\times4=\mathbf{302.4}$ Mb/s, about 300
:::
!do rate
## OFDM by hand
**What is happening.** Each subcarrier carries one point (+1 or −1). The IFFT adds the four waves and gives four time samples. With BPSK $x(3)$ is always the conjugate of $x(1)$, which is a quick check.

!ar 4 قوانين بس. و $x(3)$ دايما الـ conjugate بتاع $x(1)$ في الـ BPSK.
::: steps OFDM by hand (4 subcarriers)
**Spot it:** bits, BPSK, "4-point IFFT", "time samples".
1. 1 is +1, 0 is −1: write $X_0,X_1,X_2,X_3$
2. $x(0)=\frac{X_0+X_1+X_2+X_3}4$, $\ x(2)=\frac{X_0-X_1+X_2-X_3}4$
3. $x(1)=\frac{(X_0-X_2)+j(X_1-X_3)}4$
4. $x(3)=\frac{(X_0-X_2)-j(X_1-X_3)}4$
5. Check: the four samples add up to $X_0$
**Trap:** IFFT has $+j$ in $x(1)$. The FFT has $-j$.
:::
::: ex Lecture example 5.1, first symbol {bits 1100}
Find the time samples.
---
1. $X=(1,1,-1,-1)$
2. $x(0)=0$ and $x(2)=\frac{1-1-1+1}4=\mathbf0$
3. $x(1)=\frac{(1+1)+j(1+1)}4=\mathbf{0.5+0.5j}$
4. $x(3)=\mathbf{0.5-0.5j}$
5. Check: the sum is $1=X_0$ ✓
:::
!do ifft

=== sheet1 | sheets | Sheet 1 | Cells, capacity, interference | Problem set 1 solution, recalculated, homework included
This sheet is Chapter 1: capacity, received power and interference. Solve each question on paper first. Press **Hint** if you cannot start, then open the solution one step at a time. Each solution starts with the name of every number and when you use it, then the main rule. Every step has its rule, the substitution, and **why** you do it there.
!ar الشيت ده على Chapter 1: السعة، والـ power، والتداخل. حل كل سؤال على ورق الأول، وبعدين افتح الحل خطوة خطوة.
::: q 1.1. Capacity from the band
Uplink 880 to 915 MHz, downlink 925 to 960 MHz, channel 200 kHz, 8 time slots, N = 4, 3000 clusters. Find the channels of the network, of a cluster and of a cell, and the users of a cell, a cluster and the network.
!hint The uplink band is already separate from the downlink band, so use one direction only: 35 MHz. Divide by the channel width, then by N, then multiply by 8.
!ar السعة من الـ band: اقسم عرض الـ band على عرض القناة، وبعدين على $N$ (قرب لتحت)، وبعدين اضرب في 8 slots.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 880 to 915 MHz | uplink band, phone to tower. Its width is $B$ | to count the channels (steps 1, 2) |
| 925 to 960 MHz | downlink band, tower to phone | **not used**: it is the pair of the uplink, with the same width |
| 200 kHz | $B_{ch}$, width of one channel | to change a band into channels |
| 8 | $N_{slot}$, time slots: users on one channel | to change channels into users |
| 4 | $N$, cluster size: cells in a cluster | ÷ N from cluster to cell, × N from cell to cluster |
| 3000 | $M$, number of clusters | from one cluster to the whole network |

**Find:** $S$ (channels of the network), $K$ (channels of a cell), $U$ (users).

**Main rule:** a band and a channel width are given, so count channels first, then users.
$$S=\frac B{B_{ch}}\qquad K=\frac SN\qquad U_{cell}=K\,N_{slot}$$
---
1. **Width of one direction**
   **Rule:** $B=f_{high}-f_{low}$
   **Substitute:** $B=915-880=\mathbf{35}$ MHz
   *A call needs one channel up and one channel down. The downlink has its own 35 MHz, so every uplink channel already has its partner. Count one direction only.*
2. **Channels of the network**
   **Rule:** $S=\dfrac B{B_{ch}}$
   **Substitute:** $S=\dfrac{35}{0.2}=\mathbf{175}$ channels
   *Channels lie beside each other in the band, so dividing tells you how many fit. Both must have the same unit: 200 kHz = 0.2 MHz.*
3. **Channels of a cluster**
   **Rule:** $S_{cluster}=S$
   **Substitute:** $S_{cluster}=\mathbf{175}$ channels
   *One cluster uses every channel once. The next cluster uses all of them again. So no division here.*
4. **Channels of a cell**
   **Rule:** $K=\dfrac SN$
   **Substitute:** $K=\dfrac{175}4=43.75$, down to $\mathbf{43}$
   *The 4 cells of a cluster share the channels without repeating. Round down, because there is no three-quarters of a channel.*
5. **Users of a cell**
   **Rule:** $U_{cell}=K\,N_{slot}$
   **Substitute:** $U_{cell}=43(8)=\mathbf{344}$ users
   *Each channel is divided into 8 time slots, and each slot carries one user.*
6. **Users of a cluster**
   **Rule:** $U_{cluster}=U_{cell}\,N$
   **Substitute:** $U_{cluster}=344(4)=\mathbf{1376}$ users
   *A cluster is 4 equal cells. Start from the 344 of the cell and not from 175 × 8 = 1400, because the rounding already lost some channels.*
7. **Users of the network**
   **Rule:** $U_{net}=U_{cluster}\,M$
   **Substitute:** $U_{net}=1376(3000)=\mathbf{4.128}$ million users
   *Every cluster repeats the same channels, so every cluster serves the same number of users. This is the gain of frequency reuse.*
:::
::: q 1.2 (homework). Capacity from the band, PCS 1900
Uplink 1850 to 1910 MHz, downlink 1930 to 1990 MHz, channel 200 kHz, 8 time slots, N = 7, 2700 clusters. Find the same values as in 1.1.
!hint The same five steps as 1.1. Only the band, N and the number of clusters change.
!ar نفس خطوات 1.1 بالظبط بأرقام تانية.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 1850 to 1910 MHz | uplink band, its width is $B$ | to count the channels (steps 1, 2) |
| 1930 to 1990 MHz | downlink band | **not used**: it is the pair of the uplink |
| 200 kHz | $B_{ch}$, width of one channel | to change a band into channels |
| 8 | $N_{slot}$, time slots | to change channels into users |
| 7 | $N$, cluster size | ÷ N from cluster to cell, × N from cell to cluster |
| 2700 | $M$, number of clusters | from one cluster to the whole network |

**Find:** $S$, $K$ and the users $U$ of a cell, a cluster and the network.

**Main rule:** the same as 1.1, because the same things are given.
$$S=\frac B{B_{ch}}\qquad K=\frac SN\qquad U_{cell}=K\,N_{slot}$$
---
1. **Width of one direction**
   **Rule:** $B=f_{high}-f_{low}$
   **Substitute:** $B=1910-1850=\mathbf{60}$ MHz
   *The downlink has its own 60 MHz as the partner, so one direction counts all the calls.*
2. **Channels of the network, and of each cluster**
   **Rule:** $S=\dfrac B{B_{ch}}$
   **Substitute:** $S=\dfrac{60}{0.2}=\mathbf{300}$ channels
   *How many channels of 0.2 MHz fit in 60 MHz. A cluster uses all of them once, so it also has 300.*
3. **Channels of a cell**
   **Rule:** $K=\dfrac SN$
   **Substitute:** $K=\dfrac{300}7=42.86$, down to $\mathbf{42}$
   *The 7 cells share the 300 channels. Round down even at 42.86, because a 43rd channel does not exist for every cell.*
4. **Users of a cell**
   **Rule:** $U_{cell}=K\,N_{slot}$
   **Substitute:** $U_{cell}=42(8)=\mathbf{336}$ users
   *8 users take turns on each channel.*
5. **Users of a cluster**
   **Rule:** $U_{cluster}=U_{cell}\,N$
   **Substitute:** $U_{cluster}=336(7)=\mathbf{2352}$ users
   *Now you go back up from one cell to its 7 cells.*
6. **Users of the network**
   **Rule:** $U_{net}=U_{cluster}\,M$
   **Substitute:** $U_{net}=2352(2700)=\mathbf{6.35}$ million users
   *All clusters are equal and use the same channels again.*
:::
::: q 1.3. 50 × 30 km, N = 12, R = 5 km, 60 MHz, 200 kHz, 8 slots
How many users can the network serve at the same time?
!hint Go from small to large: area of a cell, area of a cluster, number of clusters in the city. Then users of a cell, of a cluster, of the city.
!ar المساحة كلها 1500 km². احسب مساحة الـ cluster وشوف كام cluster يغطي المدينة، وبعدين المستخدمين.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 50 and 30 km | sides of the city, they give $A_{total}$ | to find how many clusters cover it |
| 12 | $N$, cluster size | area of a cluster, and channels of a cell |
| 5 km | $R$, cell radius | only for the area of a cell |
| 60 MHz | $B$, the band. The sheet takes it for one direction | to count the channels |
| 200 kHz | $B_{ch}$, width of one channel | to count the channels |
| 8 | $N_{slot}$, time slots | to change channels into users |

**Find:** $U_{city}$, the users at the same time in the whole city.

**Main rule:** in 1.1 the number of clusters was given. Here you get it from the areas.
$$A_{cell}=2.6R^2\qquad M=\frac{A_{total}}{N\,A_{cell}}\qquad U_{city}=K\,N_{slot}\,N\,M$$
---
1. **Area of the city**
   **Rule:** $A_{total}=\text{length}\times\text{width}$
   **Substitute:** $A_{total}=50(30)=\mathbf{1500}$ km²
   *You will divide it by the area of a cluster, so you need an area and not two lengths.*
2. **Area of a cell**
   **Rule:** $A_{cell}=2.6R^2$
   **Substitute:** $A_{cell}=2.6(5)^2=\mathbf{65}$ km²
   *The cell is a hexagon. Its radius is the only size that the question gives.*
3. **Area of a cluster**
   **Rule:** $A_{cluster}=N\,A_{cell}$
   **Substitute:** $A_{cluster}=12(65)=\mathbf{780}$ km²
   *The channels repeat with every cluster, so the cluster is the piece that you count in the city.*
4. **Number of clusters**
   **Rule:** $M=\dfrac{A_{total}}{A_{cluster}}$
   **Substitute:** $M=\dfrac{1500}{780}=1.92$, up to $\mathbf2$
   *Round up, because the whole city must be covered. With 1 cluster almost half of it has no signal.*
5. **Channels of the network**
   **Rule:** $S=\dfrac B{B_{ch}}$
   **Substitute:** $S=\dfrac{60}{0.2}=\mathbf{300}$ channels
   *The area part is finished. Now you start the channel part, which begins with the band.*
6. **Channels of a cell**
   **Rule:** $K=\dfrac SN$
   **Substitute:** $K=\dfrac{300}{12}=\mathbf{25}$ channels
   *The 12 cells of a cluster share the 300 channels.*
7. **Users of a cell**
   **Rule:** $U_{cell}=K\,N_{slot}$
   **Substitute:** $U_{cell}=25(8)=\mathbf{200}$ users
   *The question asks for users, and each channel carries 8 of them.*
8. **Users of a cluster**
   **Rule:** $U_{cluster}=U_{cell}\,N$
   **Substitute:** $U_{cluster}=200(12)=\mathbf{2400}$ users
   *12 equal cells.*
9. **Users of the city**
   **Rule:** $U_{city}=U_{cluster}\,M$
   **Substitute:** $U_{city}=2400(2)=\mathbf{4800}$ users
   *Here the two parts meet: users of one cluster, times the clusters from step 4.*
:::
::: q 1.4 (homework). 25 × 15 km, N = 7, R = 2 km, 1000 channels
Cell area $2.5981R^2$. Number of users at the same time?
!hint The same as 1.3, but the channels are given. Write your assumption: do you round the clusters, and does a channel carry one user or eight?
!ar نفس السؤال اللي قبله بأرقام تانية. ركز: هتقرب عدد الـ clusters ولا لأ؟ اكتب افتراضك.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 25 and 15 km | sides of the city, they give $A_{total}$ | to find how many clusters cover it |
| 7 | $N$, cluster size | only for the area of a cluster |
| 2 km | $R$, cell radius | only for the area of a cell |
| 1000 | $S$, all channels of the operator | at the end, every cluster uses all of them |
| 2.5981 | $\tfrac{3\sqrt3}2$, the constant of a hexagon | the area of a cell. Usually you write 2.6 |

**Find:** $C$, the capacity: users at the same time in the city.

**Main rule:** $S$ is given, so there is no band and no channel width. You only need the number of clusters.
$$M=\frac{A_{total}}{N\,A_{cell}}\qquad C=M\,S$$
---
1. **Area of the city**
   **Rule:** $A_{total}=\text{length}\times\text{width}$
   **Substitute:** $A_{total}=25(15)=\mathbf{375}$ km²
   *You compare it with the area of a cluster in step 4.*
2. **Area of a cell**
   **Rule:** $A_{cell}=2.5981R^2$
   **Substitute:** $A_{cell}=2.5981(2)^2=\mathbf{10.39}$ km²
   *The cell is a hexagon. Use the constant of the question, so that your answer has the same decimals.*
3. **Area of a cluster**
   **Rule:** $A_{cluster}=N\,A_{cell}$
   **Substitute:** $A_{cluster}=7(10.39)=\mathbf{72.75}$ km²
   *The 1000 channels repeat with every cluster, so count clusters and not cells.*
4. **Number of clusters**
   **Rule:** $M=\dfrac{A_{total}}{A_{cluster}}$
   **Substitute:** $M=\dfrac{375}{72.75}=5.15$, up to $\mathbf6$
   *5 clusters leave a small part of the city without a signal, so you need a sixth one.*
5. **Capacity**
   **Rule:** $C=M\,S$
   **Substitute:** $C=6(1000)=\mathbf{6000}$ users
   *Every cluster uses all 1000 channels. Do not divide by 7 and multiply by 7 again. The question gives no time slots, so one channel carries one user.*

**Write your assumption**

- Only the 5 full clusters: $5(1000)=\mathbf{5000}$.
- If the question says GSM, each channel has 8 slots: $6000(8)=\mathbf{48\,000}$.
:::
::: q 1.5. Received power with n = 3
1.8 GHz, isotropic antennas, $P_r(0.5\text{ km})=1$ µW. Find $P_r$ at 1, 2.5, 5 and 10 km.
!hint One power is known, so the frequency and the gains are not needed. Change 1 µW to dBW, then subtract $30\log$ of the distance ratio.
!ar الـ power عند مسافات مختلفة: $-60-10n\log\frac d{0.5}$ بالـ dBW.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 1 µW | $P_0$, received power at the reference distance | the starting point of the law, in dBW |
| 0.5 km | $d_0$, reference distance: where $P_0$ was measured | under every distance, $d/d_0$ |
| 3 | $n$, path loss exponent: how fast the power falls | the slope, $10n=30$ |
| 1, 2.5, 5, 10 km | $d$, distance of the phone | one substitution for each |
| 1.8 GHz | $f$, frequency | **not used**: its effect is already inside $P_0$ |
| isotropic | gain $G=1$ (0 dBi) | **not used**, for the same reason |

**Find:** $P_r(d)$, the received power at each distance.

**Main rule:** one power at one distance is known and they ask for another distance. This is the log-distance law.
$$P_r(d)=P_0-10\,n\log\frac d{d_0}$$
---
1. **Change the known power to dBW**
   **Rule:** $P_0\,[\text{dBW}]=10\log P_0\,[\text{W}]$
   **Substitute:** $P_0=10\log(10^{-6})=\mathbf{-60}$ dBW
   *The law subtracts decibels, so the starting power must be in decibels too. 1 µW is $10^{-6}$ W.*
2. **Write the law with your numbers**
   **Rule:** $P_r(d)=P_0-10\,n\log\dfrac d{d_0}$
   **Substitute:** $P_r(d)=-60-30\log\dfrac d{0.5}$
   *Only $d$ changes in this question. Write the law once, then you only put in the distance.*
3. **At 1 km**
   **Rule:** the same law, ratio $\dfrac1{0.5}=2$, so the loss is $30\log2=9.03$ dB
   **Substitute:** $P_r=-60-9.03=\mathbf{-69.03}$ dBW
   *Only the ratio counts. Twice the distance costs 9 dB when n = 3.*
4. **At 2.5 km**
   **Rule:** the same law, ratio $\dfrac{2.5}{0.5}=5$, so the loss is $30\log5=20.97$ dB
   **Substitute:** $P_r=-60-20.97=\mathbf{-80.97}$ dBW
   *Always divide by 0.5 and not by the distance before it, because $P_0$ belongs to 0.5 km.*
5. **At 5 km**
   **Rule:** the same law, ratio $\dfrac5{0.5}=10$, so the loss is $30\log10=30$ dB
   **Substitute:** $P_r=-60-30=\mathbf{-90}$ dBW
   *log 10 is 1, so ten times the distance costs exactly 10n = 30 dB. Use this value to check the others.*
6. **At 10 km**
   **Rule:** the same law, ratio $\dfrac{10}{0.5}=20$, so the loss is $30\log20=39.03$ dB
   **Substitute:** $P_r=-60-39.03=\mathbf{-99.03}$ dBW
   *It is twice 5 km, so it must be 9.03 dB below step 5. It is, so the work is right.*
7. **In dBm, if they ask**
   **Rule:** $P\,[\text{dBm}]=P\,[\text{dBW}]+30$
   **Substitute:** $-69.03+30=\mathbf{-39.03}$ dBm at 1 km
   *1 W is 1000 mW, and $10\log1000=30$. Do it at the end, so that you never mix the two units.*
:::
::: q 1.6 (homework). Received power with n = 4
The same link as 1.5 with $n=4$.
!hint Only the slope changes: $40\log$ in place of $30\log$.
!ar نفس 1.5 بس الميل 40 بدل 30.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 1 µW | $P_0$, received power at the reference distance | the starting point, −60 dBW |
| 0.5 km | $d_0$, reference distance | under every distance, $d/d_0$ |
| **4** | $n$, path loss exponent | the slope, now $10n=40$ |
| 1, 2.5, 5, 10 km | $d$, distance of the phone | one substitution for each |
| 1.8 GHz, isotropic | $f$ and $G$ | **not used**, they are inside $P_0$ |

**Find:** $P_r(d)$ at each distance, and compare with 1.5.

**Main rule:** the same law. Only $n$ is new, so only the slope changes.
$$P_r(d)=P_0-10\,n\log\frac d{d_0}$$
---
1. **Write the law with your numbers**
   **Rule:** $P_r(d)=P_0-10\,n\log\dfrac d{d_0}$
   **Substitute:** $P_r(d)=-60-40\log\dfrac d{0.5}$
   *$P_0$ was measured at 0.5 km, so it stays −60 dBW. The new n works only after that point.*
2. **At 1 km**
   **Rule:** the same law, ratio 2, so the loss is $40\log2=12.04$ dB
   **Substitute:** $P_r=-60-12.04=\mathbf{-72.04}$ dBW
   *Twice the distance now costs 12 dB and not 9.*
3. **At 2.5 km**
   **Rule:** the same law, ratio 5, so the loss is $40\log5=27.96$ dB
   **Substitute:** $P_r=-60-27.96=\mathbf{-87.96}$ dBW
   *The ratio is the same as in 1.5, because the distances did not change.*
4. **At 5 km**
   **Rule:** the same law, ratio 10, so the loss is $40\log10=40$ dB
   **Substitute:** $P_r=-60-40=\mathbf{-100}$ dBW
   *Ten times the distance costs exactly 10n = 40 dB. This is your check.*
5. **At 10 km**
   **Rule:** the same law, ratio 20, so the loss is $40\log20=52.04$ dB
   **Substitute:** $P_r=-60-52.04=\mathbf{-112.04}$ dBW
   *Twice 5 km, so 12.04 dB below step 4.*
6. **Compare with 1.5**
   **Rule:** $\text{difference}=10(4-3)\log\dfrac d{d_0}$
   **Substitute:** $10\log2=\mathbf3$ dB at 1 km, and $10\log20=\mathbf{13}$ dB at 10 km
   *A larger n loses more, and the difference grows with the distance. That is also why a large n protects you from far co-channel cells.*
:::
::: q 1.7. A and B are co-channel, $i=1,j=2$, 15 dB needed, $n=2.5$
(a) N (b) S/I with the first tier (c) is it enough? If not, which N? (d) 20 MHz in total, simplex channel 25 kHz: duplex channels, channels per cell, cluster capacity.
!hint First N from the steps i and j. Then S/I in dB and compare. If it is too low, solve the formula backwards for N. In the last part a duplex channel needs two simplex channels.
!ar أول حاجة $N$ من $i,j$. بعدها $S/I$ وقارنه بالمطلوب. لو مش كفاية هات $N$ أكبر. آخر جزء: simplex يعني اضرب عرض القناة في 2.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 1 and 2 | $i$ and $j$, steps from cell A to its co-channel cell B | only to find $N$ in (a) |
| 2.5 | $n$, path loss exponent | the power in the S/I rule |
| first tier | $n_0=6$, number of interferers | under the S/I rule |
| 15 dB | $(S/I)_{min}$, the S/I you need | to compare in (c), then as a **ratio** to find the new N |
| 20 MHz in total | $B$, band of **both** directions | to count the channels in (d) |
| 25 kHz simplex | width of a channel for **one** direction | × 2 for a call, in (d) |

**Find:** $N$, $S/I$, the new $N$, then $S$ and $K$.

**Main rule:** S/I and N are in the same rule. In (b) you know N and find S/I. In (c) you know S/I and find N.
$$\frac SI=\frac{(\sqrt{3N})^n}{n_0}\qquad N\ge\frac13\,(n_0\,r)^{2/n}$$
---
1. **(a) Cluster size**
   **Rule:** $N=i^2+ij+j^2$
   **Substitute:** $N=1^2+1(2)+2^2=\mathbf7$
   *The drawing gives only the way from A to B. The S/I rule needs N, so this comes first.*
2. **(b) Reuse ratio**
   **Rule:** $Q=\dfrac DR=\sqrt{3N}$
   **Substitute:** $Q=\sqrt{21}=\mathbf{4.58}$
   *It says how many times further the interferers are than your own tower. This distance is your only protection.*
3. **S/I as a ratio**
   **Rule:** $\dfrac SI=\dfrac{Q^n}{n_0}$
   **Substitute:** $\dfrac SI=\dfrac{4.58^{2.5}}6=\mathbf{7.49}$
   *The power falls with $d^n$, so the ratio of distances gets the power n. Divide by 6, because six cells of the first tier interfere together.*
4. **S/I in dB**
   **Rule:** $10\log(\text{ratio})$
   **Substitute:** $10\log7.49=\mathbf{8.75}$ dB
   *The needed value is in dB. You can compare only the same unit.*
5. **(c) Is it enough?**
   **Rule:** $\dfrac SI\ge\left(\dfrac SI\right)_{min}$
   **Substitute:** $8.75<15$, so **N = 7 is not enough**
   *The interference is too strong. The co-channel cells must go further away, and that means a larger N.*
6. **The needed S/I as a ratio**
   **Rule:** $r=10^{dB/10}$
   **Substitute:** $r=10^{15/10}=\mathbf{31.62}$
   *Now you go backwards into the rule, and the rule works with ratios and not with dB.*
7. **Take the 6 away**
   **Rule:** $(3N)^{n/2}=n_0\,r$
   **Substitute:** $(3N)^{1.25}=6(31.62)=\mathbf{189.7}$
   *You want N alone, so first remove what divides it. A square root to the power 2.5 is the power 1.25.*
8. **Take the power away**
   **Rule:** $3N=(n_0\,r)^{2/n}$
   **Substitute:** $3N=189.7^{1/1.25}=66.45$, so $N\ge\mathbf{22.15}$
   *The power 1/1.25 is the opposite of the power 1.25. Then divide by 3.*
9. **Choose a valid N**
   **Rule:** $N=i^2+ij+j^2\ge22.15$
   **Substitute:** the sheet takes $i=j=3$: $\mathbf{N=27}$
   *22.15 is not a cluster. You need a size that exists and is not smaller than 22.15.*
10. **Check the new N**
   **Rule:** $10\log\dfrac{(3N)^{n/2}}{n_0}$
   **Substitute:** $10\log\dfrac{81^{1.25}}6=\mathbf{16.07}$ dB, more than 15 ✓
   *It proves that your N passes, and it finds calculator mistakes.*
11. **(d) Width of a duplex channel**
   **Rule:** $B_{duplex}=2\,B_{simplex}$
   **Substitute:** $B_{duplex}=2(25)=\mathbf{50}$ kHz
   *20 MHz is the total for both directions, and a call needs one channel up and one down. In 1.1 the two bands were separate, so there was no × 2.*
12. **Channels, which is also the cluster capacity**
   **Rule:** $S=\dfrac B{B_{duplex}}$
   **Substitute:** $S=\dfrac{20\,000}{50}=\mathbf{400}$ channels
   *Both in kHz. One cluster uses all channels once, so its capacity is 400.*
13. **Channels of a cell**
   **Rule:** $K=\dfrac SN$
   **Substitute:** $K=\dfrac{400}{27}=14.8$, down to $\mathbf{14}$
   *Use the new N = 27 and not 7, because N = 7 failed in (c).*

**A smaller valid size exists: 25** ($i=5,j=0$). It gives 15.66 dB, which is enough, with $400/25=16$ channels per cell. Write 25 if the question says "minimum".
:::
::: q 1.8 (homework). The same drawing, 18 dB, $n=3$, 25 MHz, 200 kHz simplex
The same four parts as 1.7.
!hint Copy the steps of 1.7. With n = 3 the exponent of 3N is 1.5.
!ar نفس 1.7 بأرقام تانية. اعمله لوحدك وبعدين قارن.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 1 and 2 | $i$ and $j$, from the same drawing | only to find $N$ in (a) |
| 3 | $n$, path loss exponent | the power in the S/I rule |
| first tier | $n_0=6$, number of interferers | under the S/I rule |
| 18 dB | $(S/I)_{min}$, the S/I you need | to compare in (c), then as a ratio |
| 25 MHz | $B$, band of both directions | to count the channels in (d) |
| 200 kHz simplex | channel for one direction | × 2 for a call, in (d) |

**Find:** $N$, $S/I$, the new $N$, then $S$ and $K$.

**Main rule:** the same rule as 1.7, used forwards in (b) and backwards in (c).
$$\frac SI=\frac{(\sqrt{3N})^n}{n_0}\qquad N\ge\frac13\,(n_0\,r)^{2/n}$$
---
1. **(a) Cluster size**
   **Rule:** $N=i^2+ij+j^2$
   **Substitute:** $N=1+2+4=\mathbf7$
   *The drawing is the same, so N is the same. You need it for S/I.*
2. **(b) S/I as a ratio**
   **Rule:** $\dfrac SI=\dfrac{(3N)^{n/2}}{n_0}$
   **Substitute:** $\dfrac SI=\dfrac{21^{1.5}}6=\mathbf{16.04}$
   *A square root to the power 3 is the power 1.5. Six cells of the first tier interfere, so divide by 6.*
3. **S/I in dB**
   **Rule:** $10\log(\text{ratio})$
   **Substitute:** $10\log16.04=\mathbf{12.05}$ dB
   *The needed value is in dB. It is better than the 8.75 dB of 1.7, because a larger n kills the far interferers faster.*
4. **(c) Is it enough?**
   **Rule:** $\dfrac SI\ge\left(\dfrac SI\right)_{min}$
   **Substitute:** $12.05<18$, so **not enough**
   *You need a larger N, so go backwards now.*
5. **The needed S/I as a ratio**
   **Rule:** $r=10^{dB/10}$
   **Substitute:** $r=10^{1.8}=\mathbf{63.1}$
   *The rule works with ratios.*
6. **Take the 6 away**
   **Rule:** $(3N)^{n/2}=n_0\,r$
   **Substitute:** $(3N)^{1.5}=6(63.1)=\mathbf{378.6}$
   *Remove what divides N first.*
7. **Take the power away**
   **Rule:** $3N=(n_0\,r)^{2/n}$
   **Substitute:** $3N=378.6^{1/1.5}=52.3$, so $N\ge\mathbf{17.44}$
   *The opposite power leaves 3N alone. Then divide by 3.*
8. **Choose a valid N**
   **Rule:** $N=i^2+ij+j^2\ge17.44$
   **Substitute:** after 16 comes $\mathbf{N=19}$ ($i=3,j=2$)
   *16 is too small, and 17 and 18 do not exist. So 19 is the smallest N that is clean enough.*
9. **Check the new N**
   **Rule:** $10\log\dfrac{(3N)^{n/2}}{n_0}$
   **Substitute:** $10\log\dfrac{57^{1.5}}6=\mathbf{18.56}$ dB, more than 18 ✓
   *It proves that 19 passes.*
10. **(d) Width of a duplex channel**
   **Rule:** $B_{duplex}=2\,B_{simplex}$
   **Substitute:** $B_{duplex}=2(200)=\mathbf{400}$ kHz
   *The word is simplex, and a call needs two directions.*
11. **Channels, which is also the cluster capacity**
   **Rule:** $S=\dfrac B{B_{duplex}}$
   **Substitute:** $S=\dfrac{25\,000}{400}=62.5$, down to $\mathbf{62}$
   *Half a channel cannot carry a call. One cluster uses all 62.*
12. **Channels of a cell**
   **Rule:** $K=\dfrac SN$
   **Substitute:** $K=\dfrac{62}{19}=3.26$, down to $\mathbf3$
   *Use the new N = 19. You see the price of good quality: only 3 channels in a cell.*
:::
::: q 1.9. Minimum radius for 30 dB
N = 12, 900 MHz, $P_t=20$ W, gains 10 and 3 dBi, $d_0=1$ km, own cell $n_1=2$, one interferer with $n_2=3.5$.
!hint Write the signal and the interference in dB with R as the unknown. The signal travels R, the interferer travels D − R. The power at 1 km is the same in both, so it cancels.
!ar أصغر نصف قطر: اكتب $S/I$ بالـ dB بدلالة $R$. الإشارة ماشية $R$ بـ $n_1$، والتداخل ماشي $D-R$ بـ $n_2$. الـ power والـ gains بيروحوا مع بعض.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 30 dB | $(S/I)_{min}$, the S/I you need | at the end, $S-I=30$. It stays in dB here |
| 12 | $N$, cluster size | to find $D$ |
| 2 | $n_1$, path loss exponent in your own cell | in the signal $S$ |
| 3.5 | $n_2$, path loss exponent of the interferer | in the interference $I$ |
| one | $n_0=1$ interferer | no ÷ 6 here |
| 1 km | $d_0$, reference distance | it makes $R$ come out in km |
| 20 W | $P_t$, transmitted power | **only for** $P_0$, which cancels |
| 10 and 3 dBi | $G_b$ and $G_m$, gains of tower and phone | **only for** $P_0$, which cancels |
| 900 MHz | $f$, frequency | **only for** $P_0$, which cancels |

**Find:** $R$, the smallest cell radius.

**Main rule:** there are **two exponents**, so $\frac{(\sqrt{3N})^n}6$ does not work. Write each power with the log-distance law and subtract.
$$S=P_0-10n_1\log R\qquad I=P_0-10n_2\log(D-R)$$
---
1. **Reuse distance**
   **Rule:** $D=\sqrt{3N}\,R$
   **Substitute:** $D=\sqrt{36}\,R=\mathbf{6R}$
   *You need to know where the interferer is. R is unknown, so keep it as a letter.*
2. **Distance from the interferer to you**
   **Rule:** $d_I=D-R$
   **Substitute:** $d_I=6R-R=\mathbf{5R}$
   *You stand at the edge of your cell on the side of the interferer. This is the worst place, and a minimum must hold there too.*
3. **The signal**
   **Rule:** $S=P_0-10n_1\log\dfrac R{d_0}$
   **Substitute:** $S=P_0-20\log R$
   *Your tower is R away, and inside your cell the exponent is $n_1=2$. Dividing by 1 km changes nothing.*
4. **The interference**
   **Rule:** $I=P_0-10n_2\log\dfrac{D-R}{d_0}$
   **Substitute:** $I=P_0-35\log(5R)=P_0-24.46-35\log R$
   *The interferer is 5R away with its own exponent 3.5. Split log(5R) into log 5 + log R, so that the unknown stands alone.*
5. **Subtract**
   **Rule:** $\dfrac SI\,[\text{dB}]=S-I$
   **Substitute:** $S-I=-20\log R+24.46+35\log R=\mathbf{24.46+15\log R}$
   *In dB, dividing becomes subtracting. Both towers are the same, so $P_0$ goes away with the 20 W, the gains and the 900 MHz.*
6. **Put in the needed value**
   **Rule:** $S-I=\left(\dfrac SI\right)_{min}$
   **Substitute:** $24.46+15\log R=30$, so $\log R=\dfrac{5.54}{15}=\mathbf{0.369}$
   *At the smallest radius the S/I is exactly the needed one. A larger R gives more.*
7. **Take the log away**
   **Rule:** $R=10^{\log R}$
   **Substitute:** $R=10^{0.369}=\mathbf{2.34}$ km (the sheet writes 2.31)
   *10 to the power is the opposite of log. It is in km because $d_0$ was 1 km.*
8. **Only if they ask for $P_0$**
   **Rule:** $P_0=\dfrac{P_tG_bG_m\lambda^2}{(4\pi)^2d_0^2}$ with $\lambda=\dfrac cf$
   **Substitute:** $\lambda=0.333$ m, $P_0=\dfrac{20(10)(2)(0.333)^2}{(4\pi)^2(1000)^2}$. This is $2.8\times10^{-7}$ W, so $\mathbf{-65.5}$ dBW
   *Now the "not needed" numbers are used. The gains must be ratios: 10 dBi = 10 and 3 dBi = 2. The distance is in metres, like λ.*

The sheet writes −65.6 "dBm", but it is dBW (−35.5 dBm). It cancels, so the answer does not change.
:::
::: q 1.10 (homework). 20 dB, 30 and 10 dBi, 50 W, $n_1=2$, $n_2=2.5$, the same $i=j=2$ drawing
Minimum cell radius? This was also question 1 of Assignment 1.
!hint The drawing shows i = j = 2. Find N first, then do the same as 1.9.
!ar نفس الفكرة: $N=12$ يعني $D=6R$ والتداخل على بعد $5R$.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 2 and 2 | $i$ and $j$, steps to the co-channel cell | to find $N$, then $D$ |
| 20 dB | $(S/I)_{min}$, the S/I you need | at the end, $S-I=20$ |
| 2 | $n_1$, exponent in your own cell | in the signal $S$ |
| 2.5 | $n_2$, exponent of the interferer | in the interference $I$ |
| 50 W | $P_t$, transmitted power | **not used**, it cancels |
| 30 and 10 dBi | $G_b$ and $G_m$, the gains | **not used**, they cancel |

**Find:** $R$, the smallest cell radius. $d_0=1$ km as in 1.9.

**Main rule:** two exponents again, so write S and I in dB and subtract.
$$S=P_0-10n_1\log R\qquad I=P_0-10n_2\log(D-R)$$
---
1. **Cluster size**
   **Rule:** $N=i^2+ij+j^2$
   **Substitute:** $N=4+4+4=\mathbf{12}$
   *In 1.9 N was given. Here the drawing gives i and j, so this step is extra.*
2. **Reuse distance**
   **Rule:** $D=\sqrt{3N}\,R$
   **Substitute:** $D=\sqrt{36}\,R=\mathbf{6R}$
   *It tells you where the interferer is.*
3. **Distance from the interferer to you**
   **Rule:** $d_I=D-R$
   **Substitute:** $d_I=6R-R=\mathbf{5R}$
   *You stand on the edge nearest to it, the worst place.*
4. **The signal**
   **Rule:** $S=P_0-10n_1\log R$
   **Substitute:** $S=P_0-20\log R$
   *Your tower is R away with $n_1=2$.*
5. **The interference**
   **Rule:** $I=P_0-10n_2\log(D-R)$
   **Substitute:** $I=P_0-25\log(5R)=P_0-17.47-25\log R$
   *The interferer uses its own exponent 2.5. $25\log5=17.47$ is a number, and only log R stays unknown.*
6. **Subtract**
   **Rule:** $\dfrac SI\,[\text{dB}]=S-I$
   **Substitute:** $S-I=\mathbf{17.47+5\log R}$
   *$P_0$ is the same in both, so it goes away. Write one line that the 50 W, the gains and the frequency cancel.*
7. **Put in the needed value**
   **Rule:** $S-I=\left(\dfrac SI\right)_{min}$
   **Substitute:** $17.47+5\log R=20$, so $\log R=\dfrac{2.53}5=\mathbf{0.505}$
   *At the smallest radius the S/I is exactly 20 dB.*
8. **Take the log away**
   **Rule:** $R=10^{\log R}$
   **Substitute:** $R=10^{0.505}=\mathbf{3.2}$ km
   *10 to the power is the opposite of log. It is larger than in 1.9, although 20 dB is easier, because $n_2-n_1$ is only 0.5 and the S/I grows slowly with R.*
:::
=== sheet2 | sheets | Sheet 2 | Handoff and trunking | Problem set 2 solution, recalculated, homework included
This sheet has two ideas only: **handoff** (two distances and a speed) and **trunking** (the Erlang B table). When the first question of each idea is clear, the others are the same steps. Each solution starts with the name of every number and when you use it, then the main rule. Every step has its rule, the substitution, and **why** you do it there.
!ar شيت الـ handoff والـ trunking. نفس الخطوات في كل سؤال، فلو فهمت أول واحد الباقي سهل.
::: q 2.1. Handoff between two base stations
D = 10 km, $P_0=0$ dBm at 1 m, $n=2$, $P_{min}=-74$, $P_{HO}=-73$ dBm. (i) The margin. (ii) The handoff distance and the time at 100 km/h. (iii) The time at 120 km/h.
!hint Use the same law twice: once for the handoff level and once for the minimum level. The difference of the distances divided by the speed in m/s is the time.
!ar مسافتين من نفس القانون، اطرحهم واقسم على السرعة بالـ m/s.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 0 dBm | $P_0$, received power at the reference distance | the starting point of the law |
| 1 m | $d_0$, reference distance | under the distance, $d/d_0$. It makes $d$ come out in metres |
| 2 | $n$, path loss exponent | the slope, $10n=20$ |
| −73 dBm | $P_{HO}$, handoff level: the handoff starts here | margin, and the first distance $d_{HO}$ |
| −74 dBm | $P_{min}$, minimum level: below it the call is lost | margin, and the second distance $d_{max}$ |
| 100 and 120 km/h | $v$, speed of the phone | to change a distance into a time, in m/s |
| 10 km | $D$, distance between the two towers | **not used**: all levels are measured from tower 1 |

**Find:** $\Delta P$ (margin), $d_{HO}$ (handoff distance), $\Delta t$ (time for the handoff).

**Main rule:** two power levels and a speed are given, and they ask for a time. So change each level into a distance, then the distances into a time.
$$P_r=P_0-10\,n\log\frac d{d_0}\qquad\Delta t=\frac{d_{max}-d_{HO}}v$$
---
1. **(i) The margin**
   **Rule:** $\Delta P=P_{HO}-P_{min}$
   **Substitute:** $\Delta P=-73-(-74)=\mathbf1$ dB
   *The handoff starts at the first level and must finish before the second one. The space between them is your safety. Minus a minus is plus, and dBm − dBm gives dB.*
2. **(ii) Write the law with your numbers**
   **Rule:** $P_r=P_0-10\,n\log\dfrac d{d_0}$
   **Substitute:** $P_r=0-20\log d$, with $d$ in metres
   *You know powers but you need distances, and this law joins them. $d_0$ is 1 m, so $d/d_0$ is only $d$.*
3. **Where the handoff starts**
   **Rule:** $d=d_0\,10^{(P_0-P_r)/10n}$
   **Substitute:** $d_{HO}=10^{73/20}=\mathbf{4467}$ m
   *This is the same law turned around: $-73=-20\log d$, divide by 20, then 10 to the power removes the log. At this point the MSC starts to work.*
4. **Where the call is lost**
   **Rule:** $d=d_0\,10^{(P_0-P_r)/10n}$
   **Substitute:** $d_{max}=10^{74/20}=\mathbf{5012}$ m
   *The same rule with the other level. Below $P_{min}$ there is no call, so this is the last point where the handoff can finish.*
5. **The way between them**
   **Rule:** $\Delta d=d_{max}-d_{HO}$
   **Substitute:** $\Delta d=5012-4467=\mathbf{545}$ m
   *The phone drives this way while the MSC works. It is the only distance that matters for the time.*
6. **Speed in m/s**
   **Rule:** $v\,[\text{m/s}]=\dfrac{v\,[\text{km/h}]}{3.6}$
   **Substitute:** $v=\dfrac{100}{3.6}=\mathbf{27.78}$ m/s
   *The distance is in metres and you want seconds, so the speed must be in metres per second.*
7. **The time**
   **Rule:** $\Delta t=\dfrac{\Delta d}v$
   **Substitute:** $\Delta t=\dfrac{545}{27.78}=\mathbf{19.6}$ s
   *Time is distance over speed. The MSC must finish in less than this.*
8. **(iii) The second speed in m/s**
   **Rule:** $v\,[\text{m/s}]=\dfrac{v\,[\text{km/h}]}{3.6}$
   **Substitute:** $v=\dfrac{120}{3.6}=\mathbf{33.33}$ m/s
   *Only the speed is new. The levels did not change, so do not calculate the distances again.*
9. **The new time**
   **Rule:** $\Delta t=\dfrac{\Delta d}v$
   **Substitute:** $\Delta t=\dfrac{545}{33.33}=\mathbf{16.4}$ s
   *The same 545 m, but the phone finishes them faster.*

**Write this sentence:** a faster user has less time, so the margin $\Delta P$ should be **larger**. Then the handoff starts earlier.
:::
::: q 2.2 (homework). $P_0=5$ dBm at 10 m, $n=2.5$, $P_{min}=-90$, handoff needs 4 s
D = 2500 m, speed **30 m/s** (the sheet forgets it, Assignment 1 gives it). (a) The limit distance. (b) The smallest margin. (c) The effect of the margin.
!hint Now the time is given and the margin is asked. Go back from the limit distance by the way the mobile drives in 4 seconds, and calculate the power there.
!ar هنا العكس: معاك الوقت (4 ثواني) وعايز الـ margin. ارجع من $d_{max}$ مسافة $4v$ وهات الـ power عندها. السرعة 30 m/s مكتوبة في Assignment 1.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 5 dBm | $P_0$, received power at the reference distance | the starting point of the law |
| 10 m | $d_0$, reference distance. **Not 1 m here** | multiply by it when you find a distance |
| 2.5 | $n$, path loss exponent | the slope, $10n=25$ |
| −90 dBm | $P_{min}$, minimum level | to find $d_{max}$ in (a) |
| 4 s | $\Delta t$, time that the handoff needs | to find the way $\Delta d$ in (b) |
| 30 m/s | $v$, speed, already in m/s | with the 4 s, in (b) |
| 2500 m | $D$, distance between the two towers | only to check if the answer is real |

**Find:** $d_{max}$ (limit distance), $\Delta P$ (smallest margin).

**Main rule:** this is 2.1 backwards. There you had the levels and found the time. Here you have the time and find the margin, so start from the limit and go back.
$$d_{HO}=d_{max}-v\,\Delta t\qquad\Delta P=10\,n\log\frac{d_{max}}{d_{HO}}$$
---
1. **(a) The loss that the call can have**
   **Rule:** $10\,n\log\dfrac{d_{max}}{d_0}=P_0-P_{min}$
   **Substitute:** $25\log\dfrac{d_{max}}{10}=5-(-90)=\mathbf{95}$ dB
   *From the known power down to the last level. Start here, because the handoff must be finished at this point.*
2. **The limit distance**
   **Rule:** $d_{max}=d_0\,10^{(P_0-P_{min})/10n}$
   **Substitute:** $\dfrac{95}{25}=3.8$, so $d_{max}=10(10^{3.8})=\mathbf{63\,096}$ m
   *Divide by 25, then 10 to the power removes the log. Multiply by 10, because $d_0$ is 10 m. This is 63.1 km.*
3. **(b) The way during the handoff**
   **Rule:** $\Delta d=v\,\Delta t$
   **Substitute:** $\Delta d=30(4)=\mathbf{120}$ m
   *The time is given, so change it into a distance. Only distances can go back into the power law.*
4. **Where the handoff must start**
   **Rule:** $d_{HO}=d_{max}-\Delta d$
   **Substitute:** $d_{HO}=63\,096-120=\mathbf{62\,976}$ m
   *It must start 120 m before the limit. Subtract, because the start is nearer to the tower.*
5. **The smallest margin**
   **Rule:** $\Delta P=10\,n\log\dfrac{d_{max}}{d_{HO}}$
   **Substitute:** $\Delta P=25\log\dfrac{63\,096}{62\,976}=\mathbf{0.02}$ dB
   *Both levels come from the same law. When you subtract them, $P_0$ and $d_0$ go away and only the two distances stay. It is very small, because far away the power changes slowly.*
6. **Is this answer real?**
   **Rule:** $P_r(D)=P_0-10\,n\log\dfrac D{d_0}$
   **Substitute:** $P_r=5-25\log\dfrac{2500}{10}=\mathbf{-54.9}$ dBm
   *Tower 2 is only 2.5 km away, and even there the signal is far above −90. So the phone changes the tower long before 63 km, and this call is never lost because of a weak signal.*

**(c) The effect of the margin**

- **Large margin:** handoff too early, useless handoffs, more load on the MSC.
- **Small margin:** not enough time, the call drops.
:::
::: q 2.3. Users for 0.2 Erlang and GoS 0.2%
Each user makes 0.2 Erlang. How many users for 5, 10, 20 and 100 channels?
!hint Find A in the column 0.002 of the Erlang B table, then divide by 0.2. Always round down.
!ar هات $A$ من الجدول حسب القنوات والـ GoS، واقسم على $A_u$، وقرب لتحت.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 0.2 Erlang | $A_u$, traffic of one user | you divide by it, at the end |
| 0.2% | GoS, grade of service: part of the calls that is blocked | the **column** of the table |
| 5, 10, 20, 100 | $C$, number of channels | the **row** of the table |
| from the table | $A$, traffic that the channels can carry | you divide it by $A_u$ |

**Find:** $N_{users}$ for each number of channels.

**Main rule:** channels and a GoS are given, so $A$ comes from the Erlang B table and not from a formula.
$$N_{users}=\frac A{A_u}$$
---
1. **Choose the column**
   **Rule:** $\text{column}=\dfrac{\text{GoS}\,\%}{100}$
   **Substitute:** $\dfrac{0.2}{100}=\mathbf{0.002}$
   *The table writes the GoS as a number and not in percent. Be careful: the other 0.2 is the traffic of the user, and it has nothing to do with the column.*
2. **5 channels**
   **Rule:** $N_{users}=\dfrac A{A_u}$, row 5: $A=0.9$
   **Substitute:** $\dfrac{0.9}{0.2}=4.5$, down to $\mathbf4$
   *The channels carry 0.9 Erlang and each user takes 0.2 of it. Round down, because a fifth user makes the blocking worse than 0.2%.*
3. **10 channels**
   **Rule:** the same, row 10: $A=3.43$
   **Substitute:** $\dfrac{3.43}{0.2}=17.15$, down to $\mathbf{17}$
   *Twice the channels, but about 4 times the users. The sheet writes 16, but 17 users make 3.4 Erlang, which is still below 3.43.*
4. **20 channels**
   **Rule:** the same, row 20: $A=10.1$
   **Substitute:** $\dfrac{10.1}{0.2}=50.5$, down to $\mathbf{50}$
   *Only the row changes. The column and $A_u$ stay the same.*
5. **100 channels**
   **Rule:** the same, row 100: $A=77.4$
   **Substitute:** $\dfrac{77.4}{0.2}=\mathbf{387}$
   *It is a whole number already, so there is nothing to round.*
6. **Compare**
   **Rule:** $\text{users per channel}=\dfrac{N_{users}}C$
   **Substitute:** $\dfrac45=\mathbf{0.8}$ with 5 channels, $\dfrac{387}{100}=\mathbf{3.87}$ with 100
   *Each channel of a large group serves more users. This is trunking efficiency: 20 times more channels serve 97 times more users.*
:::
::: q 2.4 (homework). Users for 0.5 Erlang and GoS 1%
The same channels: 5, 10, 20, 100.
!hint The same as 2.3 with the column 0.01 and a division by 0.5.
!ar نفس 2.3 من عمود 0.01 والقسمة على 0.5.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 0.5 Erlang | $A_u$, traffic of one user | you divide by it |
| 1% | GoS, part of the calls that is blocked | the **column** of the table |
| 5, 10, 20, 100 | $C$, number of channels | the **row** of the table |
| from the table | $A$, traffic that the channels can carry | you divide it by $A_u$ |

**Find:** $N_{users}$ for each number of channels.

**Main rule:** the same as 2.3. Only the column and $A_u$ are new.
$$N_{users}=\frac A{A_u}$$
---
1. **Choose the column**
   **Rule:** $\text{column}=\dfrac{\text{GoS}\,\%}{100}$
   **Substitute:** $\dfrac1{100}=\mathbf{0.01}$
   *1% is a worse service than 0.2%. More calls may be blocked, so the same channels carry more traffic.*
2. **5 channels**
   **Rule:** $N_{users}=\dfrac A{A_u}$, row 5: $A=1.36$
   **Substitute:** $\dfrac{1.36}{0.5}=2.72$, down to $\mathbf2$
   *Down even at 2.72, because a third user breaks the GoS.*
3. **10 channels**
   **Rule:** the same, row 10: $A=4.46$
   **Substitute:** $\dfrac{4.46}{0.5}=8.92$, down to $\mathbf8$
   *9 users make 4.5 Erlang, a little more than the 4.46 that 10 channels carry. So 9 is not allowed.*
4. **20 channels**
   **Rule:** the same, row 20: $A=12.0$
   **Substitute:** $\dfrac{12.0}{0.5}=\mathbf{24}$
   *Only the row changes.*
5. **100 channels**
   **Rule:** the same, row 100: $A=84.1$
   **Substitute:** $\dfrac{84.1}{0.5}=168.2$, down to $\mathbf{168}$
   *Fewer users than the 387 of 2.3, although the GoS is easier, because each user talks 2.5 times more.*
:::
::: q 2.5. Three operators, 1 million people, GoS 0.5%, $A_u=0.1$
Each user makes 2 calls per hour of 3 minutes. A: 350 cells with 24 channels. B: 90 cells with 40. C: 35 cells with 70. Subscribers and market share of each?
!hint For each operator: table, users of one cell, times the number of cells. At the end divide by the population.
!ar 3 شركات: لكل شركة احسب مستخدمين الخلية ثم × عدد الخلايا، وبعدين اجمع واقسم على عدد السكان.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 2 calls per hour | $\lambda$, request rate of one user | traffic of one user, $A_u$ |
| 3 minutes | $H$, holding time: length of a call | traffic of one user, **in hours** |
| 0.5% | GoS, part of the calls that is blocked | the **column** of the table |
| 24, 40, 70 | $C$, channels of **one cell** | the **row** of the table |
| 350, 90, 35 | number of cells of the operator | × after the users of one cell |
| 1 million | population | only for the market share, at the end |

**Find:** the subscribers and the market share of A, B and C.

**Main rule:** the table works for one cell. So find the users of one cell, then multiply by the cells.
$$A_u=\lambda H\qquad U_{cell}=\frac A{A_u}\qquad U_{total}=U_{cell}\times\text{cells}$$
---
1. **Traffic of one user**
   **Rule:** $A_u=\lambda\,H$
   **Substitute:** $A_u=2\left(\dfrac3{60}\right)=\mathbf{0.1}$ Erlang
   *Erlang is hours of talking in one hour, so 3 minutes must become 3/60 of an hour. The users are the same for all operators, so do this once.*
2. **Choose the column**
   **Rule:** $\text{column}=\dfrac{\text{GoS}\,\%}{100}$
   **Substitute:** $\dfrac{0.5}{100}=\mathbf{0.005}$
   *All three operators have the same GoS, so the column is the same too.*
3. **A: users of one cell**
   **Rule:** $U_{cell}=\dfrac A{A_u}$, row 24: $A=14.2$
   **Substitute:** $U_{cell}=\dfrac{14.2}{0.1}=\mathbf{142}$ users
   *Read the row of one cell (24) and not all the channels of the operator. A user can only use the channels of the cell where he is.*
4. **A: all users**
   **Rule:** $U_{total}=U_{cell}\times\text{cells}$
   **Substitute:** $U_A=142(350)=\mathbf{49\,700}$ users
   *The 350 cells are equal. Multiply after the users of a cell are a whole number.*
5. **B: the same two steps**
   **Rule:** row 40: $A=27.3$, then × 90 cells
   **Substitute:** $\dfrac{27.3}{0.1}=273$, and $U_B=273(90)=\mathbf{24\,570}$ users
   *B has more channels in a cell, but far fewer cells.*
6. **C: the same two steps**
   **Rule:** row 70: $A=53.7$, then × 35 cells
   **Substitute:** $\dfrac{53.7}{0.1}=537$, and $U_C=537(35)=\mathbf{18\,795}$ users
   *C has the best cells, 537 users in each, but only 35 of them.*
7. **Market share of each**
   **Rule:** $\text{share}=\dfrac{U_{total}}{\text{population}}$
   **Substitute:** A $=\dfrac{49\,700}{1\,000\,000}=\mathbf{4.97}$%, B **2.46%**, C **1.88%**
   *The share is a part of all the people, and not of the users of the three operators.*
8. **Together**
   **Rule:** $U=U_A+U_B+U_C$
   **Substitute:** $49\,700+24\,570+18\,795=\mathbf{93\,065}$ users, which is **9.31%**
   *Add the users first and divide once. If you add the rounded shares, a small error stays.*

The sheet writes 39 700 for A. $142\times350=49\,700$, so its total 83 065 and 8.3% are wrong too.
:::
::: q 2.6 (homework). A: 300 cells, 40 channels. B: 80, 70. C: 40, 100. GoS 0.2%
One million people, 2 calls per hour of 3 minutes.
!hint The same as 2.5 with the column 0.002.
!ar نفس 2.5 بأرقام تانية.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 2 calls per hour | $\lambda$, request rate of one user | traffic of one user, $A_u$ |
| 3 minutes | $H$, holding time | traffic of one user, **in hours** |
| 0.2% | GoS, part of the calls that is blocked | the **column** of the table |
| 40, 70, 100 | $C$, channels of **one cell** | the **row** of the table |
| 300, 80, 40 | number of cells of the operator | × after the users of one cell |
| 1 million | population | only for the market share |

**Find:** the subscribers and the market share of A, B and C.

**Main rule:** the same as 2.5: one cell first, then all cells, then the share.
$$A_u=\lambda H\qquad U_{cell}=\frac A{A_u}\qquad U_{total}=U_{cell}\times\text{cells}$$
---
1. **Traffic of one user**
   **Rule:** $A_u=\lambda\,H$
   **Substitute:** $A_u=2\left(\dfrac3{60}\right)=\mathbf{0.1}$ Erlang
   *Minutes become hours, because Erlang is hours of talking in one hour.*
2. **Choose the column**
   **Rule:** $\text{column}=\dfrac{\text{GoS}\,\%}{100}$
   **Substitute:** $\dfrac{0.2}{100}=\mathbf{0.002}$
   *A better service than 2.5, so the same channels carry less traffic here: 40 channels give 25.7 and not 27.3.*
3. **A: users of one cell, then all**
   **Rule:** row 40: $A=25.7$, ÷ $A_u$, then × 300 cells
   **Substitute:** $\dfrac{25.7}{0.1}=257$, and $U_A=257(300)=\mathbf{77\,100}$ users
   *The table gives one cell only. The cells come after it.*
4. **B: the same**
   **Rule:** row 70: $A=51.0$, ÷ $A_u$, then × 80 cells
   **Substitute:** $\dfrac{51.0}{0.1}=510$, and $U_B=510(80)=\mathbf{40\,800}$ users
   *The row changes because the cell of B has 70 channels.*
5. **C: the same**
   **Rule:** row 100: $A=77.4$, ÷ $A_u$, then × 40 cells
   **Substitute:** $\dfrac{77.4}{0.1}=774$, and $U_C=774(40)=\mathbf{30\,960}$ users
   *Dividing by 0.1 is the same as × 10, so you can check it quickly.*
6. **Market share of each**
   **Rule:** $\text{share}=\dfrac{U_{total}}{\text{population}}$
   **Substitute:** A $=\dfrac{77\,100}{1\,000\,000}=\mathbf{7.71}$%, B **4.08%**, C **3.1%**
   *Divide by all the people.*
7. **Together**
   **Rule:** $U=U_A+U_B+U_C$
   **Substitute:** $77\,100+40\,800+30\,960=\mathbf{148\,860}$ users, which is **14.9%**
   *Add the users first, then divide once.*
:::
::: q 2.7. City of 1500 km², N = 12, R = 5 km, 25 MHz, 200 kHz, GoS 0.2%, $A_u=0.5$
(a) clusters (b) channels per cell (c) traffic of a cell (d) total traffic (e) users (f) mobiles per channel.
!hint The chain is: cell, cluster, number of clusters, channels per cell, Erlang B table, total traffic, users.
!ar مدينة كاملة: مساحة الخلية ← الـ cluster ← القنوات في الخلية ← $A$ من الجدول ← الإجمالي ← المستخدمين.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 1500 km² | $A_{total}$, area of the city | to find the number of clusters |
| 12 | $N$, cluster size | area of a cluster, channels of a cell, number of cells |
| 5 km | $R$, cell radius | only for the area of a cell |
| 25 MHz | $B$, the band. The sheet takes it for one direction | to count the channels |
| 200 kHz | $B_{ch}$, width of one channel | to count the channels |
| 0.2% | GoS, part of the calls that is blocked | the **column** of the table |
| 0.5 Erlang | $A_u$, traffic of one user | to change the traffic into users |

**Find:** $M$, $K$, $A$ of a cell, $A_{sys}$ of the city, $U$ and the mobiles per channel.

**Main rule:** three short questions in a row: areas give the number of cells, the band gives the channels of a cell, and the table gives the traffic.
$$M=\frac{A_{total}}{N\,A_{cell}}\qquad K=\frac{B/B_{ch}}N\qquad A_{sys}=A\,N\,M$$
---
1. **(a) Area of a cell**
   **Rule:** $A_{cell}=2.5981R^2$
   **Substitute:** $A_{cell}=2.5981(5)^2=\mathbf{64.95}$ km²
   *The cell is a hexagon. You need its size to know how many cells the city has.*
2. **Area of a cluster**
   **Rule:** $A_{cluster}=N\,A_{cell}$
   **Substitute:** $A_{cluster}=12(64.95)=\mathbf{779.4}$ km²
   *The question asks for clusters, so the piece that you count is 12 cells.*
3. **Number of clusters**
   **Rule:** $M=\dfrac{A_{total}}{A_{cluster}}$
   **Substitute:** $M=\dfrac{1500}{779.4}=1.92$, up to $\mathbf2$
   *Round up, because the whole city must be covered.*
4. **(b) All channels**
   **Rule:** $S=\dfrac B{B_{ch}}$
   **Substitute:** $S=\dfrac{25}{0.2}=\mathbf{125}$ channels
   *Now the channel part starts. 200 kHz = 0.2 MHz, so both have the same unit.*
5. **Channels of a cell**
   **Rule:** $K=\dfrac SN$
   **Substitute:** $K=\dfrac{125}{12}=10.4$, down to $\mathbf{10}$
   *The Erlang table needs the channels of one cell. Round down, there is no part of a channel.*
6. **(c) Traffic of a cell**
   **Rule:** $A$ from the table: row $C=K$, column GoS
   **Substitute:** row 10, column 0.002: $A=\mathbf{3.43}$ Erlang
   *This is the most traffic that 10 channels carry when only 2 calls of 1000 are blocked.*
7. **(d) Number of cells**
   **Rule:** $\text{cells}=N\,M$
   **Substitute:** $12(2)=\mathbf{24}$ cells
   *A = 3.43 is for one cell, so you must know how many cells there are. Two clusters are 24 cells and not 2.*
8. **Total traffic**
   **Rule:** $A_{sys}=A\times\text{cells}$
   **Substitute:** $A_{sys}=3.43(24)=\mathbf{82.3}$ Erlang
   *Every cell has its own 10 channels and carries the same traffic.*
9. **(e) Users**
   **Rule:** $U=\dfrac{A_{sys}}{A_u}$
   **Substitute:** $U=\dfrac{82.3}{0.5}=164.6$, down to $\mathbf{164}$ users
   *All the traffic over the traffic of one user. Round down, because one more user breaks the GoS.*
10. **(f) Mobiles per channel**
   **Rule:** $\dfrac US$
   **Substitute:** $\dfrac{164}{125}=\mathbf{1.3}$ mobiles per channel
   *The 164 users are of the whole city, so divide by all the channels (125) and not by the 10 of one cell.*

**Another way to round:** users of one cell first, $3.43/0.5=6.86$, down to 6, then $6(24)=144$. The question asks for the total traffic before the users, so 164 follows its order.
:::
::: watch The sheet solves 2.7 with 7 cells
The question says 12-cell reuse, but the sheet divides by **7**: 17 channels, then reads the 20-channel row (10.1 Erlang), 141 Erlang and 282 users. It also divides by the 17 channels of one cell for the last part (16 mobiles). The method is right, the numbers are not.
:::
::: q 2.8 (homework). The same city, 75 MHz, GoS 0.5%, $A_u=0.4$
(a) cells and channels per cell (b) traffic of a cell and total (c) users (d) mobiles per channel.
!hint The same chain as 2.7. 31 channels is not in the small table. It is in the larger table of the lecture.
!ar نفس 2.7 بـ band أكبر. لو عدد القنوات مش في الجدول استخدم حاسبة Erlang في الموقع.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| the same city | 1500 km², N = 12, R = 5 km | $M=2$ clusters, already found in 2.7 |
| 75 MHz | $B$, the band, 3 times larger | to count the channels |
| 200 kHz | $B_{ch}$, width of one channel, as in 2.7 | to count the channels |
| 0.5% | GoS, part of the calls that is blocked | the **column** of the table |
| 0.4 Erlang | $A_u$, traffic of one user | to change the traffic into users |

**Find:** the cells, $K$, $A$ of a cell, $A_{sys}$, $U$ and the mobiles per channel.

**Main rule:** the same chain as 2.7. The areas did not change, so start from the cells.
$$K=\frac{B/B_{ch}}N\qquad A_{sys}=A\,N\,M\qquad U=\frac{A_{sys}}{A_u}$$
---
1. **(a) Number of cells**
   **Rule:** $\text{cells}=N\,M$
   **Substitute:** $12(2)=\mathbf{24}$ cells
   *The city, N and R are the same as in 2.7, so there are again 2 clusters. Write that you take it from there.*
2. **All channels**
   **Rule:** $S=\dfrac B{B_{ch}}$
   **Substitute:** $S=\dfrac{75}{0.2}=\mathbf{375}$ channels
   *The band is new, so the channels are new. Both in MHz.*
3. **Channels of a cell**
   **Rule:** $K=\dfrac SN$
   **Substitute:** $K=\dfrac{375}{12}=31.25$, down to $\mathbf{31}$
   *The 12 cells of a cluster share the 375 channels, and the table needs the channels of one cell.*
4. **(b) Traffic of a cell**
   **Rule:** $A$ from the table: row $C=K$, column GoS
   **Substitute:** row 31, column 0.005: $A=\mathbf{19.85}$ Erlang
   *31 is not in the small table of the midterm. It is in the larger table of the lecture.*
5. **Total traffic**
   **Rule:** $A_{sys}=A\times\text{cells}$
   **Substitute:** $A_{sys}=19.85(24)=\mathbf{476.4}$ Erlang
   *24 equal cells. The band is 3 times larger than in 2.7, but the traffic is almost 6 times larger: large groups work better, and the GoS is easier.*
6. **(c) Users**
   **Rule:** $U=\dfrac{A_{sys}}{A_u}$
   **Substitute:** $U=\dfrac{476.4}{0.4}=\mathbf{1191}$ users
   *All the traffic over the traffic of one user.*
7. **(d) Mobiles per channel**
   **Rule:** $\dfrac US$
   **Substitute:** $\dfrac{1191}{375}=\mathbf{3.2}$ mobiles per channel
   *The users are of the whole city, so divide by all the channels. In 2.7 it was 1.3, so each channel is used better here.*
:::
=== sheet3 | sheets | Sheet 3 | Path loss models | Problem set 3 solution, recalculated, homework included
The units decide the marks here: **MHz and km** in the loss formulas, **metres** for the antenna heights. Write the loss in dB, then the received power.
!ar شيت الـ path loss. أهم حاجة الوحدات: MHz و km و m.
::: q 3.1. Horn antennas at 60 GHz
$P_t=1$ W, horn 4.6 × 3.5 cm at both ends. Path loss and received power at 1, 100 and 1000 m?
!hint Three things: the loss in dB, the gain from the area of the horn, then the link budget. The same gain counts twice, once at each end.
!ar الهوائي مديك مساحته: $G=\frac{4\pi A_e}{\lambda^2}$، حوله dBi، وبعدين اجمع واطرح مع الـ FSPL.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 60 GHz | $f$, frequency | in MHz (60 000) for the loss, in Hz for the wavelength |
| 1 W | $P_t$, transmitted power | start of the link budget, in dBW |
| 4.6 × 3.5 cm | size of the horn | its area gives the gain, in metres |
| both ends | the same horn sends and receives | count the gain **twice** |
| 1, 100, 1000 m | $d$, distance | in km for the loss: 0.001, 0.1, 1 |

**Find:** FSPL and $P_r$ at the three distances.

**Main rule:** the loss in dB, the gain from the area, then the link budget.
$$P_r=P_t+G_t+G_r-FSPL$$
---
1. **Loss at 1 m**
   **Rule:** $FSPL=32.4+20\log f+20\log d$
   **Substitute:** $32.4+20\log60\,000+20\log0.001=32.4+95.56-60=\mathbf{67.96}$ dB
   *The number 32.4 is made for MHz and km, so 60 GHz is 60 000 and 1 m is 0.001.*
2. **Loss at 100 m and 1000 m**
   **Rule:** ten times the distance costs 20 dB
   **Substitute:** $67.96+40=\mathbf{107.96}$ dB, $67.96+60=\mathbf{127.96}$ dB
   *Only the distance changed, so you do not need the long formula again. 100 is two times ten, 1000 is three times ten.*
3. **Wavelength**
   **Rule:** $\lambda=\dfrac cf$
   **Substitute:** $\dfrac{3\times10^8}{60\times10^9}=\mathbf{0.005}$ m
   *The gain of a horn depends on its size compared with the wavelength. Here f is in Hz, because c is in m/s.*
4. **Area of the horn**
   **Rule:** $A_e=e_a\times\text{width}\times\text{height}$
   **Substitute:** $0.046(0.035)=\mathbf{1.61\times10^{-3}}$ m²
   *In metres like the wavelength. No efficiency is given, so it is 1.*
5. **Gain**
   **Rule:** $G=\dfrac{4\pi A_e}{\lambda^2}$, then $10\log G$
   **Substitute:** $\dfrac{4\pi(1.61\times10^{-3})}{0.005^2}=809=\mathbf{29.08}$ dBi
   *The link budget adds dB values, so change the ratio into dBi.*
6. **Transmit power in dB**
   **Rule:** $P_{dBW}=10\log P$
   **Substitute:** $10\log1=\mathbf0$ dBW
   *Watts cannot be added to dB.*
7. **Received power**
   **Rule:** $P_r=P_t+2G-FSPL$
   **Substitute:** $0+58.16-67.96=\mathbf{-9.8}$ dBW, $58.16-107.96=\mathbf{-49.8}$ dBW, $58.16-127.96=\mathbf{-69.8}$ dBW
   *Both antennas help, so the gain is there twice. The way takes the loss.*
:::
::: q 3.2 (homework). Horn antennas at 10 GHz
$P_t=2$ W, horn 6 × 5 cm, distances 10, 100 and 1000 m.
!hint The same steps as 3.1. 2 W is 3 dBW.
!ar نفس 3.1. الـ 2 W يعني 3 dBW.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 10 GHz | $f$, frequency | 10 000 MHz for the loss, Hz for the wavelength |
| 2 W | $P_t$, transmitted power | start of the link budget |
| 6 × 5 cm | size of the horn | area, then gain |
| 10, 100, 1000 m | $d$, distance | 0.01, 0.1 and 1 km |

**Find:** $P_r$ at the three distances.

**Main rule:** the same as 3.1.
$$P_r=P_t+2G-FSPL$$
---
1. **Loss at 10 m**
   **Rule:** $FSPL=32.4+20\log f+20\log d$
   **Substitute:** $32.4+80-40=\mathbf{72.4}$ dB
   *The log of 10 000 is 4 and the log of 0.01 is −2. No calculator needed.*
2. **Loss at 100 m and 1000 m**
   **Rule:** ten times the distance costs 20 dB
   **Substitute:** $72.4+20=\mathbf{92.4}$ dB, $72.4+40=\mathbf{112.4}$ dB
   *Each step is exactly ten times further.*
3. **Wavelength and area**
   **Rule:** $\lambda=\dfrac cf$, $A_e=\text{width}\times\text{height}$
   **Substitute:** $\lambda=\dfrac{3\times10^8}{10\times10^9}=0.03$ m, $A_e=0.06(0.05)=0.003$ m²
   *You need both for the gain, and both in metres.*
4. **Gain**
   **Rule:** $G=\dfrac{4\pi A_e}{\lambda^2}$, then $10\log G$
   **Substitute:** $\dfrac{4\pi(0.003)}{0.03^2}=41.9=\mathbf{16.22}$ dBi
   *Less than in 3.1, because the wavelength is six times longer and the horn is only a little larger.*
5. **Transmit power in dB**
   **Rule:** $10\log P$
   **Substitute:** $10\log2=\mathbf{3.01}$ dBW
   *The double of 1 W is 3 dB more.*
6. **Received power**
   **Rule:** $P_r=P_t+2G-FSPL$
   **Substitute:** $3.01+32.44-72.4=\mathbf{-36.95}$ dBW, then $\mathbf{-56.95}$ dBW and $\mathbf{-76.95}$ dBW
   *Each ten times further is 20 dB less.*
:::
::: q 3.3. From GSM (940 MHz, 2 km) to UMTS (2100 MHz, 4 km), downtown, $h_b=35$, $h_m=1$ m
How much more transmit power is needed (a) in free space (b) with the practical models?
!hint The received power must stay the same. So the extra power is exactly the extra loss. Calculate the loss twice and subtract.
!ar كام dB زيادة محتاجين لما التردد والمسافة يزيدوا؟ احسب الـ loss مرتين واطرح.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 940 MHz, 2 km | $f_1,\ d_1$ of GSM | first loss. Below 1500 MHz: Okumura-Hata |
| 2100 MHz, 4 km | $f_2,\ d_2$ of UMTS | second loss. Above 1500 MHz: COST 231 |
| 35 m | $h_b$, height of the base station | the tower term and the slope |
| 1 m | $h_m$, height of the mobile | the correction $a(h_m)$ |
| downtown | centre of a big city | $C_M=3$ dB in COST 231 |

**Find:** how many dB more $P_t$ UMTS needs, in (a) free space and (b) with the practical models.

**Main rule:** the received power and the gains stay the same. So the extra power is exactly the extra loss.
$$P_{t2}-P_{t1}=L_2-L_1$$
---
1. **(a) Free space**
   **Rule:** $L_2-L_1=20\log\dfrac{f_2}{f_1}+20\log\dfrac{d_2}{d_1}$
   **Substitute:** $20\log\dfrac{2100}{940}+20\log\dfrac42=6.98+6.02=\mathbf{13}$ dB
   *You subtract two losses, so 32.4 cancels and only the two ratios are left.*
2. **(b) The two terms of the tower**
   **Rule:** $13.82\log h_b$ and slope $=44.9-6.55\log h_b$
   **Substitute:** $13.82\log35=21.34$, $44.9-6.55\log35=\mathbf{34.79}$
   *Both models use the same terms, so calculate them once.*
3. **Height of the mobile, GSM**
   **Rule:** $a=(1.11\log f-0.7)h_m-(1.56\log f-0.8)$
   **Substitute:** $(1.11\log940-0.7)(1)-(1.56\log940-0.8)=\mathbf{-1.24}$ dB
   *The sheet uses this formula. A phone at 1 m is lower than the normal 1.5 m, so the correction is negative.*
4. **Loss of GSM**
   **Rule:** $L=69.55+26.16\log f-13.82\log h_b-a+\text{slope}\cdot\log d$
   **Substitute:** $69.55+77.78-21.34+1.24+10.47=\mathbf{137.7}$ dB (the sheet writes 137.15)
   *Minus a negative $a$ is plus. The last piece is 34.79 log 2.*
5. **Height of the mobile, UMTS**
   **Rule:** the same formula with $f=2100$
   **Substitute:** $(1.11\log2100-0.7)(1)-(1.56\log2100-0.8)=\mathbf{-1.39}$ dB
   *$a$ depends on the frequency, so do it again.*
6. **Loss of UMTS**
   **Rule:** $L=46.3+33.9\log f-13.82\log h_b-a+\text{slope}\cdot\log d+C_M$
   **Substitute:** $46.3+112.62-21.34+1.39+20.95+3=\mathbf{162.9}$ dB (the sheet writes 162.15)
   *Above 1500 MHz the constants are different. Downtown adds 3 dB.*
7. **The extra power**
   **Rule:** $L_2-L_1$
   **Substitute:** $162.9-137.7=\mathbf{25.2}$ dB (the sheet writes 25)
   *UMTS must send this much more, so that the phone receives the same power.*

**Write this sentence:** the practical models need 12 dB more than free space. They are more accurate, because they include the city and the heights of the antennas.
:::
::: q 3.4 (homework). DCS 1800, 2.5 km, to 2100 MHz with the same power, $h_b=40$, $h_m=1.5$. New radius?
(a) free space (b) Hata-COST.
!hint The same power at both ends means the same loss. Write loss(new) = loss(old). The only unknown is the new distance.
!ar نفس الـ power يعني نفس الـ loss. ساوي الـ loss الجديد بالقديم وهات المسافة.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 1800 MHz, 2.5 km | $f_1,\ R_1$, the old cell | gives the loss that the system can take |
| 2100 MHz | $f_2$, the new frequency | the new loss |
| same power | $P_t$ does not change | so the loss at the edge must be the same |
| 40 m, 1.5 m | $h_b,\ h_m$ | tower term, slope and $a(h_m)$ |
| downtown | | $C_M=3$ dB |

**Find:** the new radius $R_2$.

**Main rule:** same power at both ends means same loss.
$$L_2(R_2)=L_1(R_1)$$
---
1. **(a) Free space**
   **Rule:** $20\log f_1+20\log R_1=20\log f_2+20\log R_2$, so $f_1R_1=f_2R_2$
   **Substitute:** $R_2=\dfrac{1800(2.5)}{2100}=\mathbf{2.14}$ km
   *The constant 32.4 is on both sides and cancels. What is left says that f times R must stay the same.*
2. **(b) Slope**
   **Rule:** $44.9-6.55\log h_b$
   **Substitute:** $44.9-6.55\log40=\mathbf{34.41}$
   *Both frequencies are above 1500 MHz, so both use COST 231 with the same tower.*
3. **Loss of the old cell**
   **Rule:** $L=46.3+33.9\log f-13.82\log h_b-a+\text{slope}\cdot\log d+C_M$
   **Substitute:** $46.3+110.35-22.14-0.09+13.69+3=\mathbf{151.1}$ dB
   *This is the largest loss the system can take, because the phone still works at the edge.*
4. **Loss of the new system at 1 km**
   **Rule:** the same formula with $f=2100$ and $d=1$
   **Substitute:** $46.3+112.62-22.14-0.10+0+3=\mathbf{139.7}$ dB
   *log 1 = 0, so the distance term disappears and you have a clean starting point.*
5. **Solve for the radius**
   **Rule:** $L_2(1)+\text{slope}\cdot\log R_2=L_1$
   **Substitute:** $139.7+34.41\log R_2=151.1$, $\log R_2=\dfrac{11.43}{34.41}=0.332$
   *The distance term is the only unknown, so put it alone.*
6. **Remove the log**
   **Rule:** $R_2=10^{\log R_2}$
   **Substitute:** $10^{0.332}=\mathbf{2.15}$ km
   *10 to the power is the opposite of log.*

**Write this sentence:** the higher frequency makes the cell smaller, so more sites are needed.
:::
::: q 3.5. Path loss exponent from measurements, $d_0=100$ m
100, 200, 1000 and 4000 m: 0, −24, −30, −59 dBm. (a) n with the least square error (b) the power at 3.5 km.
!hint Make a table with four columns: the ratio, its log x, P times x, and x squared. Add the last two columns.
!ar هات $n$ من القياسات: اعمل جدول فيه $\log\frac{d}{d_0}$ وعمود للضرب وعمود للتربيع، وبعدين اقسم.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 100 m | $d_0$, reference distance | every distance is divided by it |
| 100, 200, 1000, 4000 m | $d_i$, measured distances | first column of the table |
| 0, −24, −30, −59 dBm | $P_i$, measured powers | second column |
| 0 dBm at $d_0$ | $P(d_0)$ | it is 0, so the short formula works |
| 3.5 km | the new distance | only in (b), after $n$ |

**Find:** (a) $n$ (b) the power at 3.5 km.

**Main rule:** the best line through the points, with the smallest squared error.
$$n=-\frac{\sum P_ix_i}{10\sum x_i^2}\qquad x_i=\log\frac{d_i}{d_0}$$

| $d_i$ | $P_i$ | $x_i$ | $P_ix_i$ | $x_i^2$ |
|---|---|---|---|---|
| 100 | 0 | 0 | 0 | 0 |
| 200 | −24 | 0.301 | −7.22 | 0.0906 |
| 1000 | −30 | 1 | −30 | 1 |
| 4000 | −59 | 1.602 | −94.52 | 2.567 |
| | | **Sum** | **−131.75** | **3.657** |
---
1. **Column x**
   **Rule:** $x_i=\log\dfrac{d_i}{d_0}$
   **Substitute:** $\log1=0$, $\log2=0.301$, $\log10=1$, $\log40=1.602$
   *In x the path loss law is a straight line, and n is its slope.*
2. **Column P times x**
   **Rule:** multiply each row, then add
   **Substitute:** $0-7.22-30-94.52=\mathbf{-131.75}$
   *This is the top of the formula. Points far away count more.*
3. **Column x squared**
   **Rule:** square each x, then add
   **Substitute:** $0+0.0906+1+2.567=\mathbf{3.657}$
   *This is the bottom. Square first, add after.*
4. **The exponent**
   **Rule:** $n=-\dfrac{\sum P_ix_i}{10\sum x_i^2}$
   **Substitute:** $\dfrac{131.75}{36.57}=\mathbf{3.6}$
   *The two minus signs cancel. 3.6 is a normal number for a city, so the result is sensible.*
5. **(b) The power at 3.5 km**
   **Rule:** $P=P(d_0)-10n\log\dfrac d{d_0}$
   **Substitute:** $0-36\log35=\mathbf{-55.6}$ dBm
   *Now it is the normal law. 3500 over 100 is 35, and 10n is 36.*
6. **In watts**
   **Rule:** $10^{dBm/10}$ mW
   **Substitute:** $10^{-5.56}$ mW $=\mathbf{2.75}$ nW
   *Only if they ask for watts. 1 mW is a million nW.*
:::
::: q 3.6 (homework). Second set of measurements, $d_0=100$ m
100, 500, 1000 and 2000 m: 0, −25, −30, −36 dBm. (a) n (b) the power at 5 km.
!hint The same table as 3.5.
!ar نفس جدول 3.5 بأرقام تانية.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 100 m | $d_0$, reference distance | under every distance |
| 100, 500, 1000, 2000 m | $d_i$ | first column |
| 0, −25, −30, −36 dBm | $P_i$ | second column |
| 5 km | the new distance | in (b) |

**Find:** (a) $n$ (b) the power at 5 km.

**Main rule:** the same table as 3.5.
$$n=-\frac{\sum P_ix_i}{10\sum x_i^2}$$

| $d_i$ | $P_i$ | $x_i$ | $P_ix_i$ | $x_i^2$ |
|---|---|---|---|---|
| 100 | 0 | 0 | 0 | 0 |
| 500 | −25 | 0.699 | −17.47 | 0.489 |
| 1000 | −30 | 1 | −30 | 1 |
| 2000 | −36 | 1.301 | −46.84 | 1.693 |
| | | **Sum** | **−94.31** | **3.181** |
---
1. **The two sums**
   **Rule:** fill the table, add the last two columns
   **Substitute:** $-17.47-30-46.84=\mathbf{-94.31}$ and $0.489+1+1.693=\mathbf{3.181}$
   *The first point gives 0 in both columns, because log 1 = 0.*
2. **The exponent**
   **Rule:** $n=-\dfrac{\sum P_ix_i}{10\sum x_i^2}$
   **Substitute:** $\dfrac{94.31}{31.81}=\mathbf{2.96}$
   *Smaller than in 3.5, so this place is easier for the wave.*
3. **(b) The power at 5 km**
   **Rule:** $P=-10n\log\dfrac d{d_0}$
   **Substitute:** $-29.6\log50=\mathbf{-50.4}$ dBm
   *5000 over 100 is 50. The reference power is 0, so the law starts with the minus.*
4. **In watts**
   **Rule:** $10^{dBm/10}$ mW
   **Substitute:** $10^{-5.04}$ mW $=\mathbf{9.2}$ nW
   *The exact power is −50.37 dBm. With −50.4 you get 9.1, and this is fine too.*
:::

=== sheet4 | sheets | Sheet 4 | GSM | Sheet 4 solution
A short GSM sheet: the numbers of a slot, the codes of a network, and how many sites a country needs.
!ar شيت GSM قصير: أرقام الـ slot، وأكواد الشبكات، وعدد المواقع لمصر.
::: q 1. Bit rate and frame
148 bits in 546 µs, the slot is 577 µs with 8.25 guard bits. Speed, bits and duration of a frame?
!hint Count the guard bits too: 156.25 bits in one slot. Bits divided by time is the speed. A frame is 8 slots.
!ar اقسم الـ bits على زمن الـ slot، وبعدين اضرب ×8 للـ frame.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 148 bits | data, training, flags and tail | the bits that are really sent |
| 546 µs | time of these 148 bits | **not used** if you take the whole slot |
| 577 µs | time of one slot (exact 576.9) | divide the bits by it |
| 8.25 bits | guard period | add it to the 148 |
| 8 | slots in one frame | from memory, for the frame |

**Find:** the speed $R$, the bits of a frame, the duration of a frame.

**Main rule:** speed is bits over time, and bits and time must belong to the same slot.
$$R=\frac{\text{bits of one slot}}{\text{time of one slot}}$$
---
1. **Bits of one slot**
   **Rule:** data bits + guard bits
   **Substitute:** $148+8.25=\mathbf{156.25}$ bits
   *577 µs contains the guard time too, so the bits must contain it too.*
2. **Speed**
   **Rule:** $R=\dfrac{\text{bits}}{\text{time}}$
   **Substitute:** $\dfrac{156.25}{0.5769\text{ ms}}=\mathbf{270.83}$ kb/s
   *Bits over milliseconds gives kb/s directly. Check: 148 over 0.546 ms is 271, the same speed.*
3. **Bits of a frame**
   **Rule:** 8 slots
   **Substitute:** $156.25(8)=\mathbf{1250}$ bits
   *One frame is one turn for each of the eight users.*
4. **Duration of a frame**
   **Rule:** 8 slots
   **Substitute:** $0.5769(8)=\mathbf{4.615}$ ms
   *Check: 1250 bits in 4.615 ms is again 270.8 kb/s.*
:::
::: q 2. Codes of two operators
Germany: MCC 262, CC 49. D1: MNC 01, NDC 171, LAC 10. D2: MNC 02, NDC 172, LAC 11. Do they overlap? IMSI, MSISDN, LAI?
!hint IMSI and LAI are for the network, so they begin with MCC. MSISDN is for dialling, so it begins with CC.
!ar رص الأرقام: IMSI يبدأ بـ MCC، و MSISDN يبدأ بـ CC.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 262 | MCC, mobile country code of Germany | begins the IMSI and the LAI |
| 49 | CC, telephone country code of Germany | begins the MSISDN |
| 01, 02 | MNC, the network | after the MCC |
| 171, 172 | NDC, the operator in the phone number | after the CC |
| 10, 11 | LAC, location area code | end of the LAI |

**Find:** overlap, IMSI, MSISDN and LAI of D1 and D2.

**Main rule:** what the **network** uses begins with MCC. What people **dial** begins with CC.
---
1. **Do they overlap?**
   **Rule:** two operators of one country cover the same area
   **Substitute:** yes, D1 and D2 **overlap**
   *They have different MNC and different carriers, so they do not disturb each other.*
2. **IMSI**
   **Rule:** MCC + MNC + MSIN (10 digits)
   **Substitute:** D1: **262 01 xxxxxxxxxx**, D2: **262 02 xxxxxxxxxx**
   *The IMSI names the SIM inside the network. The x are the number of the customer.*
3. **MSISDN**
   **Rule:** CC + NDC + SN
   **Substitute:** D1: **49 171 xxxxxxx**, D2: **49 172 xxxxxxx**
   *This is the number you dial, so it uses the telephone codes.*
4. **LAI**
   **Rule:** MCC + MNC + LAC
   **Substitute:** D1: **262 01 10**, D2: **262 02 11**
   *It names a place in the network, so it begins like the IMSI.*
:::
::: q 3. How many sites for Egypt?
65 million customers, one operator, 25 MHz, 200 kHz, 17 dB, $n=3.5$, 3 sectors per site, 7 slots per carrier.
!hint Four steps: N from the 17 dB, carriers per cell, users per cell, then customers divided by users.
!ar أول حاجة $N$ من الـ 17 dB، بعدها carriers في الخلية، بعدها المستخدمين، بعدها عدد الخلايا والمواقع.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 65 million | customers | at the end, divide by the users of a cell |
| 25 MHz | band of the operator | number of carriers |
| 200 kHz | width of a carrier | number of carriers |
| 17 dB, $n=3.5$ | needed S/I, path loss exponent | they give the cluster size $N$ |
| 3 | sectors on one site | cells of one site |
| 7 | slots for calls on one carrier | users of a cell |

**Find:** the number of sites.

**Main rule:** the 17 dB gives N, N gives the carriers of a cell, the slots give its users, and the customers give the number of cells.
$$\text{cells}=\frac{\text{customers}}{\text{users per cell}}\qquad\text{sites}=\frac{\text{cells}}3$$
---
1. **dB to ratio**
   **Rule:** $r=10^{dB/10}$
   **Substitute:** $10^{1.7}=\mathbf{50.1}$
   *The S/I formula needs a ratio.*
2. **Cluster size**
   **Rule:** $r=\dfrac{(3N)^{n/2}}6$
   **Substitute:** $(3N)^{1.75}=6(50.1)=300.7$, $3N=300.7^{1/1.75}=26.07$, $N\ge\mathbf{8.69}$
   *N is not given, and without it you cannot share the carriers.*
3. **Next valid size**
   **Rule:** valid sizes are 7, 9, 12, 13 ...
   **Substitute:** the sheet takes $\mathbf{N=12}$
   *9 is also valid. It gives 17.27 dB and needs fewer sites. Write 9 if they ask for the smallest, and follow the sheet if the numbers must match.*
4. **Carriers of a cell**
   **Rule:** $\dfrac{\text{band}}{200\text{ kHz}}$, then ÷ N
   **Substitute:** $\dfrac{25}{0.2}=125$, $\dfrac{125}{12}=10.4$, down to $\mathbf{10}$
   *Round down, there is no part of a carrier.*
5. **Users of a cell**
   **Rule:** carriers × slots
   **Substitute:** $10(7)=\mathbf{70}$
   *One of the 8 slots is for signalling.*
6. **Cells**
   **Rule:** customers ÷ users of a cell
   **Substitute:** $\dfrac{65\times10^6}{70}=\mathbf{928\,572}$
   *Round up, every customer needs a place.*
7. **Sites**
   **Rule:** each site has 3 cells
   **Substitute:** $\dfrac{928\,572}3=\mathbf{309\,524}$
   *Three sectors on one tower are three cells.*

**Write this sentence:** this assumes that all customers call at the same moment. A real network uses Erlang B and needs far fewer.
:::

=== sheet5 | sheets | Sheet 5 | UMTS: codes, capacity, HSDPA | Problem set 5 solution, recalculated, homework included
The most important sheet for the final: codes, number of users and HSDPA. If you have little time, do **4.1, 4.3, 4.5, 4.9 and 4.13** first.
!ar أهم شيت للفاينال: الأكواد، وعدد المستخدمين، و HSDPA. اعمل 4.1 و 4.3 و 4.5 و 4.9 و 4.13 الأول.
::: q 4.1. Four users, build the signal
$C_1=(1,1,1,1),\ C_2=(1,-1,1,-1),\ C_3=(1,1,-1,-1),\ C_4=(1,-1,-1,1)$. Bits: 1, −1, 1, 1.
!hint Write one row for each user: bit times code. Then add the columns. You do not add the rows.
!ar اضرب كل bit في كودها، وبعدين اجمع عمود عمود.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| four rows of ±1 | $C_1$ to $C_4$, orthogonal codes of SF 4 | each user multiplies his bit by his code |
| 1, −1, 1, 1 | the bits of the four users | the sign of each row |
| 4 | length of the code | the receiver divides by it |

**Find:** the signal in the air.

**Main rule:** one row for each user, bit × code. Then add the **columns**.
---
1. **Row of user 1**
   **Rule:** bit × code
   **Substitute:** $(+1)C_1=(1,1,1,1)$
   *A bit of +1 leaves the code as it is.*
2. **Row of user 2**
   **Rule:** bit × code
   **Substitute:** $(-1)C_2=(-1,1,-1,1)$
   *A bit of −1 changes every sign.*
3. **Rows of user 3 and 4**
   **Rule:** bit × code
   **Substitute:** $(1,1,-1,-1)$ and $(1,-1,-1,1)$
   *Both bits are +1.*
4. **Add the columns**
   **Rule:** signal = sum of all rows, chip by chip
   **Substitute:** $1-1+1+1=2$, $1+1+1-1=2$, $1-1-1-1=-2$, $1+1-1+1=2$, so $\mathbf{(2,\ 2,\ -2,\ 2)}$
   *All users send at the same time, so the first chips meet in the air, then the second chips, and so on.*
5. **Check with user 2**
   **Rule:** signal × code, add, ÷ 4
   **Substitute:** $2-2-2-2=-4$, $\dfrac{-4}4=\mathbf{-1}$ ✓
   *The other three users cancel, because the codes are orthogonal. This check costs one line and finds every sign mistake.*
:::
::: q 4.2 (homework). The same with other codes
$C_1=(-1,1,-1,-1),\ C_2=(-1,-1,-1,1),\ C_3=(-1,-1,-1,-1),\ C_4=(-1,-1,1,1)$. Bits: 1, −1, 1, 1.
!hint The same method. At the end test two codes with each other: are they orthogonal?
!ar نفس الطريقة. بس لاحظ إن الأكواد دي مش orthogonal، فمش هتعرف ترجع الـ bits.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| four rows of ±1 | $C_1$ to $C_4$ | multiply each by its bit |
| 1, −1, 1, 1 | the bits | the sign of each row |

**Find:** the signal in the air.

**Main rule:** the same as 4.1: rows first, then columns.
---
1. **The four rows**
   **Rule:** bit × code
   **Substitute:** $(-1,1,-1,-1)$, $(1,1,1,-1)$, $(-1,-1,-1,-1)$, $(-1,-1,1,1)$
   *Only user 2 has the bit −1, so only his signs change.*
2. **Add the columns**
   **Rule:** chip by chip
   **Substitute:** $-1+1-1-1=-2$, $1+1-1-1=0$, $-1+1-1+1=0$, $-1-1-1+1=-2$, so $\mathbf{(-2,\ 0,\ 0,\ -2)}$
   *This is what the question asks for.*
3. **Are the codes orthogonal?**
   **Rule:** multiply two codes and add. It must be 0
   **Substitute:** $C_1\cdot C_3=1-1+1+1=\mathbf2$
   *Not 0, so these codes are not orthogonal, and a receiver cannot get the bits back. Write it, it shows that you understand.*
:::
::: watch The codes of 4.2 are not orthogonal
So a receiver cannot recover the bits: user 2 gets 0. The sheet has probably a typing mistake. The sum above is still what the question asks for.
:::
::: q 4.3. Two mobiles with different spreading factors
MS1 sends 1, 1, −1, −1 with $C_{8,7}$. MS2 sends 1, −1, 1, −1 with $C_{4,2}$. (a) SF? (b) First eight chips. (c) MS2 recovers its data.
!hint All users have the same chip rate. So while MS1 sends one bit (8 chips), MS2 sends two bits (4 chips each).
!ar اتنين بـ SF مختلف: في وقت bit واحدة لـ SF 8 بيتبعت 2 bits لـ SF 4. الاستقبال كل 4 chips لوحدهم.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| $C_{8,7}$ | code of MS1, length 8, number 7 | the 8 is the SF |
| $C_{4,2}$ | code of MS2, length 4, number 2 | the 4 is the SF |
| 1, 1, −1, −1 | bits of MS1 | only the first one fits in 8 chips |
| 1, −1, 1, −1 | bits of MS2 | the first two fit in 8 chips |

**Find:** (a) the two SF (b) the first eight chips in the air (c) the bits of MS2.

**Main rule:** all users have the same chip rate. So in the time of one MS1 bit, MS2 sends two bits.
---
1. **(a) Spreading factors**
   **Rule:** in $C_{SF,k}$ the first number is the SF
   **Substitute:** $\mathbf8$ and $\mathbf4$
   *The name of the code tells its length.*
2. **The codes**
   **Rule:** the tree, $(C,C)$ and $(C,-C)$
   **Substitute:** $C_{8,7}=(1,-1,-1,1,-1,1,1,-1)$, $C_{4,2}=(1,-1,1,-1)$
   *Number 7 is the last one of SF 8: $C_{4,3}$ followed by its opposite.*
3. **(b) MS1, one bit +1**
   **Rule:** bit × code
   **Substitute:** $1,-1,-1,1,-1,1,1,-1$
   *One bit fills all eight chips.*
4. **MS2, bits +1 and −1**
   **Rule:** bit × code, twice
   **Substitute:** $1,-1,1,-1$ and then $-1,1,-1,1$
   *Each bit needs only four chips, so two bits fit.*
5. **Add chip by chip**
   **Rule:** signal = sum of the two rows
   **Substitute:** $\mathbf{2,-2,0,0,-2,2,0,0}$
   *Write the two rows under each other, then add down.*
6. **(c) MS2, first four chips**
   **Rule:** signal × $C_{4,2}$, add, ÷ 4
   **Substitute:** $2+2+0+0=4$, $\dfrac44=\mathbf{+1}$ ✓
   *Each receiver uses its own code length.*
7. **MS2, next four chips**
   **Rule:** the same
   **Substitute:** $-2-2+0+0=-4$, $\dfrac{-4}4=\mathbf{-1}$ ✓
   *The next four chips carry the next bit.*

**Write this sentence:** MS2 sends twice as many bits, because its SF is half.
:::
::: q 4.4 (homework). MS1: −1, 1, −1, 1 with $C_{8,3}$. MS2: 1, 1, −1, −1 with $C_{16,10}$
(a) SF? (b) The signal of the first 16 chips. (c) MS2 recovers its first bit.
!hint Now MS2 has the longer code. In 16 chips MS1 sends two bits and MS2 sends one.
!ar نفس 4.3 بـ SF أكبر. اكتب 16 chip.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| $C_{8,3}$ | code of MS1, SF 8 | two bits in 16 chips |
| $C_{16,10}$ | code of MS2, SF 16 | one bit in 16 chips |
| −1, 1, −1, 1 | bits of MS1 | the first two |
| 1, 1, −1, −1 | bits of MS2 | the first one |

**Find:** (a) SF (b) the first 16 chips (c) the first bit of MS2.

**Main rule:** the same as 4.3, but now MS2 has the longer code.
---
1. **(a) Spreading factors**
   **Rule:** first number of the name
   **Substitute:** $\mathbf8$ and $\mathbf{16}$
   *MS2 is the slow user now.*
2. **The codes**
   **Rule:** go down the tree, halve the number to find the parent
   **Substitute:** $C_{8,3}=(1,1,-1,-1,-1,-1,1,1)$. $C_{16,10}$ is $C_{8,5}$ twice: $(1,-1,1,-1,-1,1,-1,1)$ and the same again
   *10 is even, so it is the child (C, C) of number 5.*
3. **MS1 in 16 chips**
   **Rule:** bit × code, twice
   **Substitute:** $(-1,-1,1,1,1,1,-1,-1)$, then $(1,1,-1,-1,-1,-1,1,1)$
   *The first bit is −1, the second +1.*
4. **(b) Chips 1 to 8**
   **Rule:** add the first half of $C_{16,10}$
   **Substitute:** $\mathbf{0,-2,2,0,0,2,-2,0}$
   *The bit of MS2 is +1, so add its code without a change.*
5. **Chips 9 to 16**
   **Rule:** add the second half
   **Substitute:** $\mathbf{2,0,0,-2,-2,0,0,2}$
   *Only MS1 changed its sign.*
6. **(c) The bit of MS2**
   **Rule:** signal × $C_{16,10}$, add all 16, ÷ 16
   **Substitute:** $8+8=16$, $\dfrac{16}{16}=\mathbf{+1}$ ✓
   *MS2 must wait for all 16 chips before it knows its bit.*
:::
::: rule Rate, spreading factor and codes left
$SF=\dfrac{3840}{R\text{ (kb/s)}}$: 960 → 4, 480 → 8, 240 → 16, 120 → 32, 30 → 128.
A user with spreading factor SF takes the share $\dfrac1{SF}$ of the tree. Codes left at level $L$: $\left(1-\sum\dfrac1{SF}\right)L$
:::
::: q 4.5. Codes left for voice (30 kb/s)
Six data users: 240, 240, 240, 480, 480, 480 kb/s. How many codes are left for voice?
!hint Think of the tree as a cake. A code with SF 8 eats one eighth of it. What is left is cut into pieces of 1/128.
!ar كل مستخدم بياخد $\frac1{SF}$ من الشجرة. اطرح من 1، واضرب الباقي في 128.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 240 kb/s, three users | rate of the code | SF 16 |
| 480 kb/s, three users | rate of the code | SF 8 |
| 30 kb/s | rate of a voice code | SF 128, the size of the small pieces |

**Find:** how many voice codes are free.

**Main rule:** a user with spreading factor SF takes the part 1/SF of the tree.
$$\text{codes left}=\left(1-\sum\frac1{SF}\right)SF_{voice}$$
---
1. **SF of each user**
   **Rule:** $SF=\dfrac{3840}R$
   **Substitute:** $\dfrac{3840}{240}=16$ three times, $\dfrac{3840}{480}=8$ three times
   *The rate tells where the code stands in the tree.*
2. **Used part of the tree**
   **Rule:** $\sum\dfrac1{SF}$
   **Substitute:** $\dfrac3{16}+\dfrac38=\mathbf{\dfrac9{16}}$
   *A used code blocks everything below it. Think of a cake: SF 8 eats one eighth.*
3. **Free part**
   **Rule:** 1 − used
   **Substitute:** $1-\dfrac9{16}=\mathbf{\dfrac7{16}}$
   *The whole tree is 1.*
4. **SF of voice**
   **Rule:** $SF=\dfrac{3840}R$
   **Substitute:** $\dfrac{3840}{30}=\mathbf{128}$
   *There are 128 codes of this length in the whole tree.*
5. **Codes left**
   **Rule:** free part × $SF_{voice}$
   **Substitute:** $\dfrac7{16}(128)=\mathbf{56}$
   *The sheet counts down the tree: 5 codes of SF 8 are free, they give 10 of SF 16, minus 3 is 7, and each has 8 children: 7 × 8 = 56. The same.*
:::
::: q 4.6 (homework). Voice code rate 50 kb/s
Data users: 120, 120, 240, 240, 480, 480 kb/s. How many voice codes are left?
!hint 3840/50 is not a power of two. Choose the SF that still gives at least 50 kb/s.
!ar 50 kb/s مش قوة 2، فخد أقرب SF **أقل** (64) عشان السرعة تكفي.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 120, 240, 480 kb/s, two users each | rates of the data codes | SF 32, 16, 8 |
| 50 kb/s | rate that voice needs | choose an SF that is fast enough |

**Find:** the free voice codes.

**Main rule:** the same as 4.5, but 3840/50 is not a power of 2.
---
1. **SF of the data users**
   **Rule:** $SF=\dfrac{3840}R$
   **Substitute:** 32, 32, 16, 16, 8, 8
   *First the places in the tree.*
2. **Used and free part**
   **Rule:** $\sum\dfrac1{SF}$
   **Substitute:** $\dfrac2{32}+\dfrac2{16}+\dfrac28=\dfrac7{16}$, free $1-\dfrac7{16}=\mathbf{\dfrac9{16}}$
   *Change all to sixteenths: 1 + 2 + 4 = 7.*
3. **SF of voice**
   **Rule:** $\dfrac{3840}R$, then the next **lower** power of 2
   **Substitute:** $\dfrac{3840}{50}=76.8$, so $\mathbf{64}$
   *SF 128 gives only 30 kb/s, too slow. SF 64 gives 60 kb/s, enough.*
4. **Codes left**
   **Rule:** free part × $SF_{voice}$
   **Substitute:** $\dfrac9{16}(64)=\mathbf{36}$
   *Fewer than in 4.5, although more of the tree is free. Each voice code is larger here.*
:::
::: q 4.7. Processing gain and SNR
9.6 kb/s, signal 45 mW, noise 3 W. Processing gain, SNR before and after despreading?
!hint The gain is chip rate divided by bit rate. In dB it is simply added to the input SNR.
!ar $G_p=\frac{3840}{R}$، حوله dB، واجمعه على الـ SNR الداخل.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 9.6 kb/s | $R_b$, bit rate | processing gain |
| 3.84 Mcps | $R_{chip}$, from memory | processing gain |
| 45 mW | $P_s$, signal power | SNR at the input, in watts |
| 3 W | $N$, noise power | SNR at the input |

**Find:** $G_p$, SNR before and after despreading.

**Main rule:** despreading makes the SNR better by the processing gain.
$$SNR_{out}=SNR_{in}+10\log G_p\ \text{(dB)}$$
---
1. **Processing gain**
   **Rule:** $G_p=\dfrac{R_{chip}}{R_b}$
   **Substitute:** $\dfrac{3840}{9.6}=\mathbf{400}$, $10\log400=\mathbf{26.02}$ dB
   *400 chips carry one bit, and the receiver adds them all.*
2. **SNR at the input**
   **Rule:** $\dfrac{P_s}N$, then $10\log$
   **Substitute:** $\dfrac{0.045}3=0.015$, $10\log0.015=\mathbf{-18.24}$ dB
   *Both in watts. The result is negative: the signal is hidden under the noise.*
3. **SNR at the output**
   **Rule:** add the gain in dB
   **Substitute:** $-18.24+26.02=\mathbf{7.78}$ dB
   *Multiplying ratios is adding dB. Check: 0.015 × 400 = 6, and 10 log 6 = 7.78.*
:::
::: q 4.8 (homework). Processing gain and SNR, second set
14.4 kb/s, signal 50 mW, noise 5 W.
!hint The same four lines as 4.7.
!ar نفس 4.7.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 14.4 kb/s | $R_b$, bit rate | processing gain |
| 50 mW | $P_s$, signal power | SNR at the input |
| 5 W | $N$, noise power | SNR at the input |

**Find:** $G_p$, SNR before and after.

**Main rule:** the same as 4.7.
---
1. **Processing gain**
   **Rule:** $G_p=\dfrac{R_{chip}}{R_b}$
   **Substitute:** $\dfrac{3840}{14.4}=\mathbf{266.7}$, $10\log266.7=\mathbf{24.26}$ dB
   *A faster user has a smaller gain than in 4.7.*
2. **SNR at the input**
   **Rule:** $\dfrac{P_s}N$, then $10\log$
   **Substitute:** $\dfrac{0.05}5=0.01=\mathbf{-20}$ dB
   *50 mW is 0.05 W.*
3. **SNR at the output**
   **Rule:** add the gain in dB
   **Substitute:** $-20+24.26=\mathbf{4.26}$ dB
   *As a ratio: 0.01 × 266.7 = 2.67.*
:::
::: q 4.9. Users, 4.8 kb/s, Walsh 30 kb/s
(a) 7 dB, no other cells (b) 8 dB, rif 0.5 (c) 5 dB, rif 0.2.
!hint There are two limits, interference and codes. Calculate both and take the smaller one.
!ar احسب حد التداخل وحد الأكواد وخد الأصغر.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 4.8 kb/s | $R_b$, bit rate | $G_p$, for the interference limit |
| 30 kb/s | $R_{code}$, Walsh rate | number of codes, the second limit |
| 7, 8, 5 dB | $E_b/I_0$, needed quality | change it to a ratio |
| 0, 0.5, 0.2 | $rif$, interference from other cells | the factor $(1+rif)$ |

**Find:** the users in the three cases.

**Main rule:** two things can fill the cell, the noise or the codes. Calculate both and take the smaller.
$$N=\frac{G_p}{(E_b/I_0)(1+rif)}+1\qquad N_{Walsh}=\frac{3840}{R_{code}}$$
---
1. **Processing gain**
   **Rule:** $G_p=\dfrac{3840}{R_b}$
   **Substitute:** $\dfrac{3840}{4.8}=\mathbf{800}$
   *From the bit rate. It is the same for all three parts.*
2. **Code limit**
   **Rule:** $N_{Walsh}=\dfrac{3840}{R_{code}}$
   **Substitute:** $\dfrac{3840}{30}=\mathbf{128}$ codes
   *From the code rate, not from the bit rate. Every user needs one code.*
3. **(a) 7 dB, one cell**
   **Rule:** ratio, then the user formula
   **Substitute:** $10^{0.7}=5.01$, $N=\dfrac{800}{5.01}+1=160.6$
   *No other cells, so $1+rif=1$.*
4. **(a) The answer**
   **Rule:** the smaller of the two
   **Substitute:** $160>128$, so $\mathbf{128}$ users
   *The codes are the limit here. Write which limit it is.*
5. **(b) 8 dB, rif 0.5**
   **Rule:** the same
   **Substitute:** $10^{0.8}=6.31$, $N=\dfrac{800}{6.31(1.5)}+1=85.5$, so $\mathbf{85}$ users
   *Better quality and more noise, so fewer users. Round down. Below 128, so interference is the limit.*
6. **(c) 5 dB, rif 0.2**
   **Rule:** the same
   **Substitute:** $10^{0.5}=3.16$, $N=\dfrac{800}{3.16(1.2)}+1=211.8$, so $\mathbf{128}$ users
   *More than the codes again.*
:::
::: q 4.10 (homework). 28.8 kb/s, Walsh 50 kb/s
(a) 9 dB (b) 10 dB, rif 0.4 (c) 5 dB, rif 0.3.
!hint The same as 4.9. Here the bit rate is high, so the gain is small. Which limit wins?
!ar هنا الأكواد (76) أكتر من المستخدمين دايما، فالتداخل هو الحد.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 28.8 kb/s | $R_b$, bit rate | $G_p$ |
| 50 kb/s | $R_{code}$, Walsh rate | number of codes |
| 9, 10, 5 dB | $E_b/I_0$ | as a ratio |
| 0, 0.4, 0.3 | $rif$ | the factor $(1+rif)$ |

**Find:** the users in the three cases.

**Main rule:** the same two limits as 4.9.
---
1. **Processing gain**
   **Rule:** $G_p=\dfrac{3840}{R_b}$
   **Substitute:** $\dfrac{3840}{28.8}=\mathbf{133.3}$
   *A high bit rate gives a small gain, so expect few users.*
2. **Code limit**
   **Rule:** $\dfrac{3840}{R_{code}}$, round down
   **Substitute:** $\dfrac{3840}{50}=76.8$, so $\mathbf{76}$
   *There is no part of a code.*
3. **(a) 9 dB**
   **Rule:** $N=\dfrac{G_p}{(E_b/I_0)(1+rif)}+1$
   **Substitute:** $\dfrac{133.3}{7.94}+1=17.8$, so $\mathbf{17}$ users
   *9 dB is the ratio 7.94.*
4. **(b) 10 dB, rif 0.4**
   **Rule:** the same
   **Substitute:** $\dfrac{133.3}{10(1.4)}+1=10.5$, so $\mathbf{10}$ users
   *10 dB is the ratio 10.*
5. **(c) 5 dB, rif 0.3**
   **Rule:** the same
   **Substitute:** $\dfrac{133.3}{3.16(1.3)}+1=33.4$, so $\mathbf{33}$ users
   *All three are below 76, so interference is always the limit.*
:::
::: q 4.11. Which codes does MS2 use before and after handoff?
Downlink to MS2: data 960, video 480, control 240 kb/s. Uplink: 960, 960, 240. In NB1 (scrambling code SC1), MS1 already uses $C_{8,0},C_{8,2},C_{8,6}$. In NB2 (SC3), MS3 uses $C_{8,1},C_{8,3},C_{8,7}$. SC2, SC4 are taken by MS1 and MS3 in the uplink. Also: voice codes left in case 1, and the effect of voice activity.
!hint Ask "who is the source?" Down: the cell, so its scrambling code. Up: the phone, so its own scrambling code. Then choose channelization codes that are not above or below a used one.
!ar **نزول:** الـ scrambling بتاع الخلية، فيتغير بعد الـ handoff. **طلوع:** بتاع الموبايل، فيفضل زي ما هو. ومتاخدش كود فوق أو تحت كود مستخدم.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 960, 480, 240 kb/s down | rates of data, video, control | SF 4, 8, 16 |
| 960, 960, 240 kb/s up | rates in the uplink | SF 4, 4, 16 |
| NB1 with SC1 | first cell and its scrambling code | downlink before the handoff |
| $C_{8,0},C_{8,2},C_{8,6}$ | codes of MS1 in NB1 | they block their parents |
| NB2 with SC3 | second cell | downlink after the handoff |
| $C_{8,1},C_{8,3},C_{8,7}$ | codes of MS3 in NB2 | they block their parents there |
| SC2, SC4 | scrambling codes of MS1 and MS3 | taken, so MS2 needs another one |

**Find:** the codes of MS2 before and after, and the voice codes left in case 1.

**Main rule:** ask **who is the source?** Downlink: the cell. Uplink: the phone. The source gives the scrambling code. Then choose channelization codes that are not above or below a used one.
---
1. **SF from the rates**
   **Rule:** $SF=\dfrac{3840}R$
   **Substitute:** 960 → $\mathbf4$, 480 → $\mathbf8$, 240 → $\mathbf{16}$
   *You need the length before you can choose a number.*
2. **Before, downlink: scrambling code**
   **Rule:** source = the cell
   **Substitute:** **SC1**
   *MS2 is in NB1.*
3. **Before, downlink: SF 4**
   **Rule:** parent of $C_{8,k}$ is $C_{4,k/2}$ without the remainder
   **Substitute:** $C_{8,0}$, $C_{8,2}$, $C_{8,6}$ block $C_{4,0}$, $C_{4,1}$, $C_{4,3}$. Free: $\mathbf{C_{4,2}}$
   *A code is repeated inside its children, so a parent and a child are not orthogonal.*
4. **Before, downlink: SF 8 and SF 16**
   **Rule:** take a free branch
   **Substitute:** $\mathbf{C_{8,1}}$, and $\mathbf{C_{16,6}}$, a child of the free $C_{8,3}$
   *$C_{4,2}$ blocks $C_{8,4}$ and $C_{8,5}$, so only $C_{8,1}$ and $C_{8,3}$ are free.*
5. **Before, uplink**
   **Rule:** source = the phone, with its own tree
   **Substitute:** **SC5** with $C_{4,0}+C_{4,1}+C_{16,8}$
   *SC1 to SC4 are taken. Its tree is empty, so any codes that do not block each other are right.*
6. **After, downlink**
   **Rule:** source = the new cell
   **Substitute:** **SC3** with $C_{4,2}+C_{8,0}+C_{16,4}$
   *MS3 blocks $C_{4,0}$, $C_{4,1}$, $C_{4,3}$. Free are $C_{4,2}$, $C_{8,0}$ and $C_{8,2}$ (parent of $C_{16,4}$).*
7. **After, uplink**
   **Rule:** source = the phone, and it did not change
   **Substitute:** **no change**: SC5 and the same codes
   *This is the point of the question.*
8. **Voice codes left in case 1**
   **Rule:** $\left(1-\sum\dfrac1{SF}\right)128$
   **Substitute:** $\left(1-\dfrac38-\dfrac14-\dfrac18-\dfrac1{16}\right)128=\dfrac3{16}(128)=\mathbf{24}$
   *MS1 uses 3/8, MS2 uses 1/4 + 1/8 + 1/16.*
9. **Voice activity**
   **Rule:** silence makes no interference
   **Substitute:** the capacity **increases**
   *Every silent user leaves room for others.*

| Case | Direction | Scrambling | Channelization (one good choice) |
|---|---|---|---|
| Before, NB1 | down | SC1 | $C_{4,2}+C_{8,1}+C_{16,6}$ |
| | up | SC5 | $C_{4,0}+C_{4,1}+C_{16,8}$ |
| After, NB2 | down | **SC3** | $C_{4,2}+C_{8,0}+C_{16,4}$ |
| | up | SC5 | the same as before |
:::
::: tip How to see if two codes clash
$C_{SF,k}$ has children $C_{2SF,2k}$ and $C_{2SF,2k+1}$. To find the parent, halve $k$ and drop the remainder. $C_{16,6}\to C_{8,3}\to C_{4,1}$.
:::
::: q 4.12 (homework). One cell, MS2 with 960, 240 and 30 kb/s down, 960, 480 and 30 up
MS1 uses $C_{8,0},C_{8,2},C_{8,6}$ in the downlink. Codes of MS2, and how many voice codes are left?
!hint The same as 4.11, but there is one cell only, so no handoff.
!ar نفس فكرة 4.11 بس في خلية واحدة.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 960, 240, 30 kb/s down | rates in the downlink | SF 4, 16, 128 |
| 960, 480, 30 kb/s up | rates in the uplink | SF 4, 8, 128 |
| $C_{8,0},C_{8,2},C_{8,6}$ | codes of MS1 | they block their parents |

**Find:** the codes of MS2, and the voice codes left.

**Main rule:** the same as 4.11 with one cell, so there is no handoff.
---
1. **SF from the rates**
   **Rule:** $SF=\dfrac{3840}R$
   **Substitute:** down 4, 16, 128. Up 4, 8, 128
   *The length first.*
2. **Downlink, SF 4**
   **Rule:** look for a branch without a used code
   **Substitute:** SC1 with $\mathbf{C_{4,2}}$
   *MS1 blocks the other three, as in 4.11.*
3. **Downlink, SF 16 and SF 128**
   **Rule:** children of a free code, in different branches
   **Substitute:** $\mathbf{C_{16,2}}$ and $\mathbf{C_{128,24}}$
   *Both are under the free $C_{8,1}$. $C_{16,2}$ covers $C_{128,16}$ to $C_{128,23}$, so 24 is the first one outside it.*
4. **Uplink**
   **Rule:** own scrambling code, empty tree
   **Substitute:** SC3 with $\mathbf{C_{4,0}+C_{8,3}+C_{128,64}}$
   *The sheet writes $C_{128,15}$, but this is a child of $C_{4,0}$ (numbers 0 to 31). Use one from 32 to 47, or from 64 up.*
5. **Voice codes left in the downlink**
   **Rule:** $\left(1-\sum\dfrac1{SF}\right)128$
   **Substitute:** $\left(1-\dfrac38-\dfrac14-\dfrac1{16}\right)128=40$, minus 1 $=\mathbf{39}$
   *MS2 itself uses one code of SF 128.*
:::
::: watch Slip in the answer of 4.12
The sheet gives $C_{128,15}$ for the uplink, but it is a child of $C_{4,0}$, which carries the data (all of $C_{128,0}$ to $C_{128,31}$ are). Use one from $C_{128,32}$ to $C_{128,47}$ or from 64 up.
:::
::: q 4.13. HSDPA, 15 codes shared by three users
16-QAM, rate ¾. Codes in the 8 intervals of 2 ms: UE1: 11, 8, 5, 10, 11, 2, 0, 0. UE2: 4, 7, 7, 0, 0, 13, 15, 9. UE3: 0, 0, 3, 5, 4, 0, 0, 6. Average rate of each?
!hint Find the rate of one code. Then the average number of codes of each user over the 8 intervals. Multiply.
!ar هات سرعة الكود الواحد، وبعدين متوسط عدد الأكواد لكل واحد على الـ 8 فترات، واضرب.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 16-QAM | $b=4$ bits per symbol | rate of one code |
| ¾ | $r$, code rate | rate of one code |
| 16 | SF of HSDPA, always | rate of one code |
| 2 ms | TTI, time of one interval | only tells that each column has the same length |
| three rows of numbers | codes of each user in 8 intervals | average number of codes |

**Find:** the average rate of each user.

**Main rule:** rate of one code × average number of codes.
$$R=\frac{3.84\times b\times r\times n_c}{16}$$
---
1. **Rate of one code**
   **Rule:** $\dfrac{3.84\times b\times r}{16}$
   **Substitute:** $\dfrac{3.84(4)(0.75)}{16}=\mathbf{0.72}$ Mb/s
   *The same for all users, so calculate it once.*
2. **User 1**
   **Rule:** sum of the codes ÷ 8, then × 0.72
   **Substitute:** $\dfrac{11+8+5+10+11+2}8=\dfrac{47}8=5.875$, $5.875(0.72)=\mathbf{4.23}$ Mb/s
   *Divide by 8, because the two intervals without codes also take time.*
3. **User 2**
   **Rule:** the same
   **Substitute:** $\dfrac{55}8=6.875$, $6.875(0.72)=\mathbf{4.95}$ Mb/s
   *4 + 7 + 7 + 13 + 15 + 9 = 55.*
4. **User 3**
   **Rule:** the same
   **Substitute:** $\dfrac{18}8=2.25$, $2.25(0.72)=\mathbf{1.62}$ Mb/s
   *3 + 5 + 4 + 6 = 18.*
5. **Check**
   **Rule:** all users together use at most 15 codes
   **Substitute:** $4.23+4.95+1.62=\mathbf{10.8}$ Mb/s $=15(0.72)$ ✓
   *In every interval the three users share exactly 15 codes. The sheet writes 10.7.*
:::
::: q 4.14. HSUPA channel rates
Rates for one code from SF 256 to SF 4, and for 2 × SF 4, 2 × SF 2 and both together.
!hint Halving the SF doubles the rate. SF 4 carries 960 kb/s.
!ar سرعة SF 4 هي 960 kb/s و SF 2 ضعفها. اجمع حسب عدد الأكواد.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| SF 256 to SF 4 | $SF$, spreading factor | rate of one code |
| 3840 | $R_{chip}$ in kcps | rate of one code |
| 2 × SF 4, 2 × SF 2 | two codes together | multiply by 2 |

**Find:** the channel rates.

**Main rule:** the SF rule backwards. BPSK carries one bit per symbol.
$$R=\frac{3840}{SF}$$
---
1. **One code**
   **Rule:** $R=\dfrac{3840}{SF}$
   **Substitute:** SF 256: $\mathbf{15}$, 128: 30, 64: 60, 32: 120, 16: 240, 8: 480, SF 4: $\mathbf{960}$ kb/s
   *Half the SF means half the chips for one bit, so double the rate.*
2. **Two codes of SF 4**
   **Rule:** number of codes × rate
   **Substitute:** $2(0.96)=\mathbf{1.92}$ Mb/s
   *Two codes at the same time carry two streams.*
3. **Two codes of SF 2**
   **Rule:** the same
   **Substitute:** $2(1.92)=\mathbf{3.84}$ Mb/s
   *One code of SF 2 gives 1920 kb/s.*
4. **Both together**
   **Rule:** add
   **Substitute:** $1.92+3.84=\mathbf{5.76}$ Mb/s
   *This is the top speed of HSUPA. Learn this number.*
:::

=== midterm | exam | Midterm Spring 2026, solved | 20 marks, 5 questions of 4 | Midterm model answer, recalculated
The real midterm of Spring 2026: five questions, four marks each. Try it in 45 minutes without looking. The marks of the model answer are written beside the steps.
!ar الميدتيرم الحقيقي بتاع Spring 2026: 5 أسئلة وكل سؤال 4 درجات. حله في 45 دقيقة من غير ما تبص.
::: q 1. System capacity (4)
960 channels, cell 6 km², area at least 2000 km². (a) Capacity for N = 4 (b) for N = 7 (c) compare the two.
!hint Do the same three lines twice: area of a cluster, number of clusters (round up), capacity.
!ar السعة مرتين ($N=4$ و $N=7$) والمقارنة. قرب عدد الـ clusters لفوق.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 960 | $S$, all channels | capacity, and channels of a cell |
| 6 km² | $A_{cell}$, area of a cell | area of the cluster. It is given, so no 2.6 R² |
| 2000 km² | $A_{total}$, area of the city | number of clusters |
| 4 and 7 | $N$, cluster size | do everything twice |

**Find:** $C$ for both, and the comparison.

**Main rule:** every cluster uses all the channels once. So count the clusters.
$$M=\frac{A_{total}}{N\,A_{cell}}\qquad C=M\,S$$
---
1. **(a) Area of a cluster**
   **Rule:** $N\,A_{cell}$
   **Substitute:** $4(6)=\mathbf{24}$ km²
   *The channels repeat with every cluster, not with every cell.*
2. **Number of clusters** (½ mark)
   **Rule:** $M=\dfrac{A_{total}}{N\,A_{cell}}$
   **Substitute:** $\dfrac{2000}{24}=83.3$, up to $\mathbf{84}$
   *Round up. "At least 2000 km²" must be covered.*
3. **Capacity** (1 mark)
   **Rule:** $C=M\,S$
   **Substitute:** $84(960)=\mathbf{80\,640}$ channels
   *Each of the 84 clusters uses all 960 channels.*
4. **(b) The same for N = 7** (½ mark)
   **Rule:** $M=\dfrac{A_{total}}{N\,A_{cell}}$
   **Substitute:** $\dfrac{2000}{42}=47.6$, up to $\mathbf{48}$
   *Larger clusters, so fewer fit.*
5. **Capacity** (1 mark)
   **Rule:** $C=M\,S$
   **Substitute:** $48(960)=\mathbf{46\,080}$ channels
   *A cell has 960/7 = 137 channels here and 240 with N = 4.*
6. **(c) Compare** (1 mark)
   **Rule:** small N against large N
   **Substitute:** **N = 4:** more capacity, more interference. **N = 7:** less capacity, less interference
   *With N = 4 the co-channel cells are nearer: D/R is 3.46 in place of 4.58.*
:::
::: q 2. Free space (4)
900 MHz, gains 1, $P_r(500\text{ m})=10$ µW. $P_r$ at 1, 5, 30 km?
!hint The known power gives you the transmit power. Then subtract the loss at each distance. Or go directly from 500 m with 20 log of the ratio.
!ar كل المسافات من نقطة معروفة: استخدم الاختصار $-50-20\log\frac d{0.5}$.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 900 MHz | $f$, frequency | in the loss |
| gain 1 | $G_t,\ G_r$ | 0 dBi, so nothing to add |
| 10 µW at 500 m | $P_r$ at the known distance | gives the transmit power |
| 1, 5, 30 km | $d$, the other distances | one loss for each |

**Find:** $P_r$ at 1, 5 and 30 km.

**Main rule:** the known point gives $P_t$. Then subtract the new loss.
$$P_t=P_r+FSPL\qquad P_r=P_t-FSPL$$
---
1. **Loss at 500 m** (1 mark)
   **Rule:** $FSPL=32.4+20\log f+20\log d$
   **Substitute:** $32.4+59.08-6.02=\mathbf{85.46}$ dB
   *500 m is 0.5 km. The log of 0.5 is negative.*
2. **Known power in dB**
   **Rule:** $10\log P$
   **Substitute:** $10\log10^{-5}=\mathbf{-50}$ dBW
   *10 µW is 10⁻⁵ W.*
3. **Transmit power** (1 mark)
   **Rule:** $P_t=P_r+FSPL$
   **Substitute:** $-50+85.46=\mathbf{35.46}$ dBW
   *What arrived plus what was lost is what was sent.*
4. **At 1 km** (1 mark)
   **Rule:** $P_r=P_t-FSPL$
   **Substitute:** $35.46-91.48=\mathbf{-56.02}$ dBW
   *Double distance, so 6 dB less than at 500 m.*
5. **At 5 km and 30 km** (1 mark)
   **Rule:** the same
   **Substitute:** $35.46-105.46=\mathbf{-70}$ dBW, $35.46-121.02=\mathbf{-85.56}$ dBW
   *Check without $P_t$: −50 − 20 log(d/0.5) gives the same numbers.*
:::
::: q 3. Cluster size (4)
18 dB, $n=3.5$, six interferers, N from 3, 4, 7, 12.
!hint Change the dB to a ratio first. Then solve the formula for N and take the first value of the list that is large enough.
!ar هات $N$ من الـ dB، وبعدين اختار من القيم اللي مديها السؤال.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 18 dB | needed S/I | change it to a ratio |
| 3.5 | $n$, path loss exponent | the power in the formula |
| 6 | $n_0$, interferers of the first ring | under the fraction |
| 3, 4, 7, 12 | the sizes you may choose | at the end |

**Find:** the smallest $N$ that is clean enough.

**Main rule:** your signal travels R, six interferers travel D.
$$\frac SI=\frac{(\sqrt{3N})^n}6$$
---
1. **dB to ratio**
   **Rule:** $10^{dB/10}$
   **Substitute:** $10^{1.8}=\mathbf{63.1}$
   *The formula divides watts by watts, so dB cannot go in.*
2. **Write the formula** (1 mark)
   **Rule:** $\dfrac SI=\dfrac{R^{-n}}{6D^{-n}}$ with $\dfrac DR=\sqrt{3N}$
   **Substitute:** $\dfrac{(3N)^{1.75}}6\ge63.1$
   *The root to the power 3.5 is the power 1.75.*
3. **Multiply by 6** (1 mark)
   **Rule:** put N alone
   **Substitute:** $(3N)^{1.75}\ge\mathbf{378.6}$
   *The 6 goes to the other side.*
4. **Remove the power** (1 mark)
   **Rule:** the opposite power, $1/1.75$
   **Substitute:** $3N\ge378.6^{1/1.75}=\mathbf{29.73}$, so $N\ge\mathbf{9.9}$
   *Then divide by 3.*
5. **Choose from the list** (1 mark)
   **Rule:** the first value that is large enough
   **Substitute:** $\mathbf{N=12}$
   *7 is too small, it gives only 15.36 dB.*
6. **Check in dB**
   **Rule:** $10\log\dfrac{(3N)^{1.75}}6$
   **Substitute:** $10\log\dfrac{36^{1.75}}6=\mathbf{19.45}$ dB ✓
   *More than 18, so the answer is right.*
:::
::: q 4. Users with Erlang B (4)
800 000 people. X: 200 cells, 24 channels. Y: 120 cells, 40. 3 calls per hour, 2 minutes, GoS 1%. Users of each system?
!hint Minutes to hours first. Then the table, then divide, then multiply by the number of cells.
!ar $A_u$ الأول، وبعدين الجدول، وبعدين × عدد الخلايا.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 800 000 | people in the city | only for the share |
| 200 and 120 | cells of X and of Y | at the end, multiply |
| 24 and 40 | $C$, channels of one cell | the row of the table |
| 3 per hour, 2 minutes | $\lambda$ calls per hour, $H$ holding time | traffic of one user |
| 1% | GoS | the column 0.01 |

**Find:** the users of each system.

**Main rule:** traffic of the cell ÷ traffic of one user, then × cells.
$$A_u=\lambda H\qquad\text{users}=\frac A{A_u}$$
---
1. **Traffic of one user** (1 mark)
   **Rule:** $A_u=\lambda H$
   **Substitute:** $3\left(\dfrac2{60}\right)=\mathbf{0.1}$ Erlang
   *Erlang counts hours in one hour, so 2 minutes are 2/60.*
2. **The table** (2 marks)
   **Rule:** row = channels of one cell, column = GoS
   **Substitute:** X: 24 channels, $A=\mathbf{15.3}$. Y: 40 channels, $A=\mathbf{29.0}$ Erlang
   *A user can only use the channels of his own cell.*
3. **Users of a cell** (1 mark)
   **Rule:** $\dfrac A{A_u}$, round down
   **Substitute:** X: $\dfrac{15.3}{0.1}=\mathbf{153}$, Y: $\dfrac{29}{0.1}=\mathbf{290}$
   *One more user would break the 1%.*
4. **Users of each system**
   **Rule:** × number of cells
   **Substitute:** X: $153(200)=\mathbf{30\,600}$, Y: $290(120)=\mathbf{34\,800}$
   *The model answer stops before this step, but the question asks for each system. Write it.*
5. **Share of the people**
   **Rule:** users ÷ people
   **Substitute:** X: $\dfrac{30\,600}{800\,000}=3.8$%, Y: $\dfrac{34\,800}{800\,000}=4.35$%
   *The 800 000 is in the question, so use it.*
:::
::: q 5. Handoff (4)
D = 8 km, $P_0=5$ dBm at 1 m, $n=3$, $P_{min}=-90$, $P_{HO}=-85$ dBm, 60 km/h. (a) limit distance (b) time (c) at 100 km/h, what happens to ΔP?
!hint Two distances from the same law. Take care with the signs: 5 − (−90) is 95.
!ar مسافتين ووقت. والجزء النظري: سرعة أكبر يعني margin أكبر.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 8 km | $D$, distance of the two towers | **not used** |
| 5 dBm at 1 m | $P_0$ at $d_0$ | start of the law |
| 3 | $n$, path loss exponent | $10n=30$ |
| −90 dBm | $P_{min}$, below it the call is lost | the far distance |
| −85 dBm | $P_{HO}$, the handoff starts | the near distance |
| 60 and 100 km/h | $v$, speed | in m/s, to change a distance into a time |

**Find:** (a) the limit distance (b) the time (c) what happens to ΔP at 100 km/h.

**Main rule:** two levels give two distances. Their difference over the speed is the time.
$$P_r=P_0-10n\log d\qquad\Delta t=\frac{d_{max}-d_{HO}}v$$
---
1. **(a) Where the call is lost** (1 mark)
   **Rule:** $d=10^{(P_0-P_r)/10n}$
   **Substitute:** $30\log d=5-(-90)=95$, $d_{max}=10^{95/30}=\mathbf{1468}$ m
   *Minus a minus is plus. The distance is in metres, because d₀ is 1 m.*
2. **(b) Where the handoff starts** (1 mark)
   **Rule:** the same with $P_{HO}$
   **Substitute:** $30\log d=5-(-85)=90$, $d_{HO}=10^3=\mathbf{1000}$ m
   *The MSC begins to work here.*
3. **The way between them**
   **Rule:** $\Delta d=d_{max}-d_{HO}$
   **Substitute:** $1468-1000=\mathbf{468}$ m
   *The phone drives this way while the MSC works.*
4. **Speed in m/s**
   **Rule:** ÷ 3.6
   **Substitute:** $\dfrac{60}{3.6}=\mathbf{16.67}$ m/s
   *Metres and seconds must fit together.*
5. **The time** (1 mark)
   **Rule:** $\Delta t=\dfrac{\Delta d}v$
   **Substitute:** $\dfrac{468}{16.67}=\mathbf{28.1}$ s
   *Distance over speed.*
6. **(c) At 100 km/h** (1 mark)
   **Rule:** the MSC needs a fixed time
   **Substitute:** the phone drives further in this time, so Δd must be longer and **ΔP must increase**
   *With the old margin it has only 16.8 s.*
:::

=== quiz1 | exam | Quiz 1, solved | 10 marks | Quiz 1 model answer, checked
Quiz 1 has one theory question about fading and two questions about N.
!ar كويز 1: سؤال نظري عن الـ fading، وسؤالين على $N$.
::: q 1. Channel impairments (3)
Discuss free space loss, large-scale and small-scale fading.
!hint Three names, and for each one the cause. One mark for each.
!ar اكتب 3 أنواع، وقدام كل واحد السبب في سطر.
---
1. **Free space loss (path loss).** The signal gets weaker on its way. Cause: the energy spreads over a larger and larger area (inverse square law).
2. **Large-scale fading (shadowing).** The signal is weaker behind large obstacles. Cause: buildings, hills or trees block the path. It changes slowly.
3. **Small-scale fading (multipath, Doppler).** Very fast changes within half a wavelength. Cause: the wave bounces from cars and buildings, and the copies arrive at different times and add or cancel.
:::
::: q 2. AMPS 18 dB and GSM 12 dB, $n=4$ (3)
Six interferers. Minimum cluster size of each?
!hint With n = 4 the formula becomes short: the fourth power of √(3N) is 9N².
!ar $n=4$ يعني $(\sqrt{3N})^4=9N^2$. أسرع طريق.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 18 dB and 12 dB | needed S/I of AMPS and of GSM | as ratios |
| 4 | $n$, path loss exponent | the formula becomes short |
| 6 | interferers | in the formula |

**Find:** the smallest $N$ of each.

**Main rule:** with $n=4$ the root and the power give $9N^2$.
$$\frac SI=\frac{9N^2}6\qquad N=\sqrt{\frac{6(S/I)}9}$$
---
1. **AMPS: ratio**
   **Rule:** $10^{dB/10}$
   **Substitute:** $10^{1.8}=\mathbf{63.1}$
   *The formula needs a ratio.*
2. **AMPS: N**
   **Rule:** $N=\sqrt{\dfrac{6(S/I)}9}$
   **Substitute:** $\sqrt{\dfrac{6(63.1)}9}=6.49$, so $\mathbf{N=7}$
   *6.49 is not a cluster. Take the next valid size, because a smaller one is not clean enough.*
3. **GSM: ratio**
   **Rule:** $10^{dB/10}$
   **Substitute:** $10^{1.2}=\mathbf{15.85}$
   *GSM is digital, so it works with a weaker signal.*
4. **GSM: N**
   **Rule:** $N=\sqrt{\dfrac{6(S/I)}9}$
   **Substitute:** $\sqrt{\dfrac{6(15.85)}9}=3.25$, so $\mathbf{N=4}$
   *3 is too small, 4 is the next valid size.*

**Write this sentence:** GSM can use smaller clusters, so it has more channels in each cell and more capacity.
:::
::: q 3. Cluster size for $n=4$ and $n=3$ from 3, 7, 12 (4)
Choose N for the largest capacity. The printed value is 12 dB, the model answer uses 15 dB.
!hint The largest capacity means the smallest N that is still good enough. Test the values one by one.
!ar جرب كل $N$ من الاختيارات لحد ما الـ dB يكفي.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 15 dB (printed: 12 dB) | needed S/I | compare with each result |
| 4 and 3 | $n$, path loss exponent | (a) and (b) |
| 3, 7, 12 | the sizes you may choose | test them from small to large |

**Find:** $N$ with the largest capacity.

**Main rule:** the largest capacity is the smallest N that passes. So test the values one by one.
$$\frac SI=\frac{(\sqrt{3N})^n}6$$
---
1. **(a) n = 4, test N = 3**
   **Rule:** $Q=\sqrt{3N}$, then $\dfrac{Q^4}6$
   **Substitute:** $\dfrac{3^4}6=13.5=\mathbf{11.3}$ dB
   *Below 15 dB, so it fails.*
2. **(a) n = 4, test N = 7**
   **Rule:** the same
   **Substitute:** $\dfrac{4.583^4}6=73.5=\mathbf{18.66}$ dB, so $\mathbf{N=7}$
   *The first value above 15 dB. A larger N would only lose capacity.*
3. **(b) n = 3, test N = 7**
   **Rule:** $\dfrac{Q^3}6$
   **Substitute:** $\dfrac{4.583^3}6=16.04=\mathbf{12.05}$ dB
   *A smaller n lets the interference travel further, so 7 is not enough now.*
4. **(b) n = 3, test N = 12**
   **Rule:** the same
   **Substitute:** $\dfrac{6^3}6=36=\mathbf{15.56}$ dB, so $\mathbf{N=12}$
   *Q is √36 = 6. This one passes.*
:::
::: watch 12 dB or 15 dB?
The printed question says **12 dB**, but the model answer uses the 15 dB of the lecture example. With 12 dB, N = 7 is already enough for $n=3$ (12.05 dB). Read the number in your paper, not the one you remember.
:::

=== quiz2 | exam | Quiz 2, solved | 10 marks, four questions | Quiz 2 model answer, recalculated
Quiz 2 covers a whole city, the GSM channels, the GSM drawing and WCDMA users. It used the lecture examples with the same numbers.
!ar كويز 2: مدينة كاملة، وقنوات GSM، والرسمة، ومستخدمين WCDMA. جه من أمثلة المحاضرة بنفس الأرقام.
::: q 1. The whole city (4)
1300 km², N = 7, R = 2 km, 40 MHz, duplex channel 60 kHz, GoS 1%, $A_u=0.03$. Clusters, channels per cell, traffic of a cell, total traffic, users, mobiles per channel, users at one time.
!hint This is example 13 of Chapter 1. The chain is: cell, cluster, clusters, channels, Erlang table, total, users.
!ar نفس مثال 13. امشي بالترتيب: خلية، cluster، قنوات، Erlang، مستخدمين.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 1300 km² | $A_{total}$, area of the city | number of clusters |
| 7 | $N$, cluster size | area of a cluster, channels of a cell |
| 2 km | $R$, radius | area of a cell |
| 40 MHz | band | number of channels |
| 60 kHz, duplex | width of a channel | do **not** multiply by 2 |
| 1% | GoS | column 0.01 |
| 0.03 Erlang | $A_u$, traffic of one user | divide by it |
| 8 | time slots of GSM | users at one time |

**Find:** clusters, channels per cell, traffic, users, mobiles per channel, users at one time.

**Main rule:** the area gives the number of cells, the band gives the channels of a cell, the table gives its traffic.
$$\text{users}=\frac{A\times N\times M}{A_u}$$
---
1. **Area of a cell and of a cluster**
   **Rule:** $2.6R^2$, then × N
   **Substitute:** $2.6(4)=10.4$ km², $7(10.4)=\mathbf{72.8}$ km²
   *You need it to know how many clusters fit.*
2. **Clusters**
   **Rule:** $M=\dfrac{A_{total}}{\text{cluster}}$
   **Substitute:** $\dfrac{1300}{72.8}=17.9$, up to $\mathbf{18}$
   *The whole city must be covered.*
3. **Channels of a cell**
   **Rule:** $S=\dfrac{\text{band}}{\text{duplex channel}}$, $K=\dfrac SN$
   **Substitute:** $\dfrac{40\,000}{60}=666$, $\dfrac{666}7=\mathbf{95}$
   *60 kHz is already for both directions. Round down.*
4. **Traffic of a cell**
   **Rule:** Erlang B table, row of the channels of **one cell**
   **Substitute:** row 100: $A=\mathbf{84.1}$ Erlang
   *The table has no row 95, so the lecture takes 100. Write that you did it. The exact value for 95 is 79.4.*
5. **Traffic of the city**
   **Rule:** $A\times N\times M$
   **Substitute:** $84.1(7)(18)=\mathbf{10\,596.6}$ Erlang
   *There are 7 × 18 = 126 cells.*
6. **Users**
   **Rule:** ÷ $A_u$
   **Substitute:** $\dfrac{10\,596.6}{0.03}=\mathbf{353\,220}$
   *Traffic of all over traffic of one.*
7. **Mobiles per channel**
   **Rule:** users ÷ S
   **Substitute:** $\dfrac{353\,220}{666}=\mathbf{530}$
   *All users of the city over all channels, so S and not K.*
8. **Users at one time**
   **Rule:** $K\times8\times N\times M$
   **Substitute:** $95(8)(7)(18)=\mathbf{95\,760}$
   *Here every channel is busy, so there is no Erlang in it. Each channel has 8 slots.*
:::
::: q 2. Describe the GSM logical channel types (2)
!hint Draw the tree with four groups: traffic, broadcast, common control, dedicated control. One line for each.
!ar ارسم الشجرة واكتب سطر لكل مجموعة: TCH و BCH و CCCH و DCCH.
---
!fig gsmch | Draw the tree and write one line for each group.
1. **TCH** carries speech and data, full rate or half rate.
2. **BCH** (FCCH, SCH, BCCH) goes down to every phone: frequency, time, cell information.
3. **CCCH** (PCH, RACH, AGCH) starts a connection: paging, request, answer.
4. **DCCH** (SDCCH, SACCH, FACCH) is for one phone: set-up, slow reports, fast handover.
:::
::: q 3. Draw the GSM architecture (1)
!hint Path first: MS, BTS, BSC, MSC, GMSC. Then hang the databases on the MSC. Then the names of the links.
!ar ارسم RSS و NSS و OSS، ومتنساش أسماء الوصلات.
---
!fig gsm | RSS, NSS and OSS, with the interfaces.
1. Draw MS, BTS, BSC and write **Um** and **Abis** on the links.
2. Draw the MSC and write **A** on the link from the BSC.
3. Add GMSC and the PSTN, then HLR, VLR, AuC, EIR at the MSC.
4. Add the OMC below. Write RSS, NSS, OSS above the three parts.
:::
::: q 4. WCDMA users (3)
7.5 kb/s, Walsh rate 30 kb/s. (a) 10 dB, rif 0.6 (b) 5 dB, rif 0.2.
!hint Two limits again: interference and codes. Take the smaller.
!ar حدين وخد الأصغر، وحول الـ dB الأول.
---
| Number | Symbol and name | When you use it |
|---|---|---|
| 7.5 kb/s | $R_b$, bit rate | processing gain |
| 30 kb/s | $R_{code}$, Walsh rate | number of codes |
| 10 and 5 dB | $E_b/I_0$ | as a ratio |
| 0.6 and 0.2 | $rif$, other cells | the factor $(1+rif)$ |

**Find:** the users in both cases.

**Main rule:** two limits, take the smaller.
$$N=\frac{G_p}{(E_b/I_0)(1+rif)}+1\qquad N_{Walsh}=\frac{3840}{R_{code}}$$
---
1. **Processing gain**
   **Rule:** $\dfrac{3840}{R_b}$
   **Substitute:** $\dfrac{3840}{7.5}=\mathbf{512}$
   *From the bit rate.*
2. **Number of codes**
   **Rule:** $\dfrac{3840}{R_{code}}$
   **Substitute:** $\dfrac{3840}{30}=\mathbf{128}$
   *From the code rate.*
3. **(a) 10 dB, rif 0.6**
   **Rule:** the user formula with a ratio
   **Substitute:** $\dfrac{512}{10(1.6)}+1=\mathbf{33}$ users
   *10 dB is the ratio 10. The lecture forgets the +1 and writes 32. Below 128, so interference is the limit.*
4. **(b) 5 dB, rif 0.2**
   **Rule:** the same
   **Substitute:** $10^{0.5}=3.16$, $\dfrac{512}{3.16(1.2)}+1=135.9$
   *Less quality and less noise, so more users.*
5. **(b) The answer**
   **Rule:** the smaller limit
   **Substitute:** $135>128$, so $\mathbf{128}$ users
   *There are not enough codes for 135.*
:::
::: tip What the two quizzes and the midterm say
Quiz 1 and Quiz 2 used **lecture examples with the same numbers**. So before the final, solve every example of Chapters 3, 4 and 5 again without looking.
:::

=== ideas | exam | Question ideas: keywords and steps | See the word, know the method | All chapters, sheets and exams
Read the words in the first column and say the method before you look at the second. Cover the second column and test yourself.

!ar اقرا كلمة السؤال في العمود الأول، تعرف القانون من التاني. اعمل الجدول ده وانت مغطي العمود التاني.
!ar **قبل ما تحسب اسأل نفسك:** dB ولا رقم؟ km ولا m؟ ساعات ولا دقايق؟ اتجاه ولا اتنين؟ أقرب لفوق ولا لتحت؟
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
!ar أسئلة تدريب مش من الدكتور. حلها بعد ما تخلص الشباتر، وركز على GSM و UMTS و LTE عشان الميدتيرم مكانش فيه غير 1 و 2.
**No past final is on Moodle for this course**, so these are practice questions I wrote. The midterm covered Chapters 1 and 2, so give extra time to **GSM, UMTS and LTE**.
::: q S1. Capacity and interference
18 MHz per direction, 200 kHz, 8 slots, 15 dB needed, $n=4$, first tier. Smallest N, users per cell, and the number of clusters for 900 km² with R = 2 km.
!hint Interference first, because it gives N. Then the channels, then the area.
!ar سؤال بيجمع التداخل والسعة: هات $N$ الأول، وبعدين المستخدمين، وبعدين الـ clusters.
---
1. Ratio: $10^{1.5}=31.62$
2. $n=4$: $31.62=\dfrac{9N^2}6$, so $N=\sqrt{\dfrac{6(31.62)}9}=4.59$
3. Next valid size: $\mathbf{N=7}$
4. Carriers: $\dfrac{18}{0.2}=90$, per cell $\dfrac{90}7=12.9$, down to $\mathbf{12}$
5. Users of a cell: $12(8)=\mathbf{96}$
6. Cluster area: $7(2.6)(2)^2=72.8$ km²
7. Clusters: $\dfrac{900}{72.8}=12.4$, up to $\mathbf{13}$
:::
::: q S2. Draw the GSM architecture and explain what happens when a landline calls a mobile
!hint Draw first. Then tell the call as a story: who asks whom, and what is the answer?
!ar ارسم الأول وبعدين اكتب الخطوات كأنك بتحكي قصة المكالمة.
---
!fig gsm | Name the blocks and the interfaces Um, Abis, A.
1. The PSTN user dials the MSISDN. The call goes to the **GMSC**.
2. The GMSC asks the **HLR**: where is this number? (MAP "send routing information")
3. The HLR asks the **VLR**, which gives a roaming number (MSRN).
4. The GMSC sends the call to the serving **MSC**.
5. The MSC **pages** the phone in its location area, through the BSCs and BTSs.
6. The phone answers on RACH, gets a channel on AGCH, and is checked on SDCCH.
7. The MSC gives a **traffic channel**, the phone rings, they talk.
8. One side hangs up and the channels are released.
:::
::: q S3. Which GSM logical channels are used, in order, when a mobile starts a call?
!hint Think what the phone must do: listen, ask, get a channel, prove who it is, talk.
!ar الترتيب: اسمع، اطلب، خد قناة، اتأكد، اتكلم.
---
1. **FCCH** and **SCH**: tune to the frequency and find the timing
2. **BCCH**: read the cell information
3. **RACH**: ask for a channel (the only one that goes up alone)
4. **AGCH**: the network gives a channel
5. **SDCCH**: authentication, ciphering, the dialled number
6. **TCH** with **SACCH**: talk, and send slow reports
7. **FACCH**: only if a handover is needed
:::
::: q S4. CDMA by hand
$C_1=(1,1,1,1)$, $C_2=(1,-1,1,-1)$, $C_3=(1,-1,-1,1)$. Bits +1, −1, +1. Signal in the air? Recover user 2. What does code $(1,1,-1,-1)$ give?
!hint Rows, then columns. To recover a user multiply by his code and add.
!ar جدول، جمع أعمدة، وبعدين ضرب في الكود.
---
1. User 1: $(1,1,1,1)$
2. User 2, bit −1: $(-1,1,-1,1)$
3. User 3: $(1,-1,-1,1)$
4. Sum of the columns: $\mathbf{(1,\ 1,\ -1,\ 3)}$
5. Recover user 2: $(1)(1)+(1)(-1)+(-1)(1)+(3)(-1)=-4$
6. $\dfrac{-4}4=\mathbf{-1}$ ✓
7. Code $(1,1,-1,-1)$: $1+1+1-3=\mathbf0$. Nobody uses this code.
:::
::: q S5. WCDMA capacity
12.2 kb/s voice, $E_b/I_0=5$ dB, rif = 0.55. Users?
!hint Gain, dB to ratio, formula, round down.
!ar عوض وقرب لتحت.
---
1. $G_p=\dfrac{3840}{12.2}=314.75$
2. $5\text{ dB}=10^{0.5}=3.162$
3. $N=\dfrac{314.75}{3.162(1+0.55)}+1=65.2$
4. Round down: $\mathbf{65}$ users
:::
::: q S6. HSDPA
QPSK, rate ½, 10 codes. Throughput? And which value of TTI and SF?
!hint The formula with SF 16. QPSK carries 2 bits.
!ar تعويض مباشر، والـ SF دايما 16.
---
1. $R=\dfrac{R_{chip}\times\text{bits}\times\text{code rate}\times\text{codes}}{SF}$
2. $R=\dfrac{3.84(2)(0.5)(10)}{16}=\mathbf{2.4}$ Mb/s
3. TTI = **2 ms**, SF = **16**
:::
::: q S7. LTE numbers
15 MHz, 64-QAM, normal CP, 2×2 MIMO, 25% overhead. RBs, subcarriers, guard band, rate?
!hint The LTE chain: blocks, subcarriers, bits, 14000 symbols, overhead, antennas.
!ar امشي بسلسلة LTE: RB ثم subcarriers ثم bits ثم 14000 ثم overhead ثم MIMO.
---
1. Blocks: $\dfrac{15\,000}{200}=\mathbf{75}$ RB
2. Subcarriers: $75(12)=\mathbf{900}$
3. Occupied: $900(15\text{ kHz})=13.5$ MHz, guard $\dfrac{15-13.5}2=\mathbf{0.75}$ MHz on each side
4. Bits of one symbol: $900(6)=5400$
5. Raw rate: $5400(14\,000)=75.6$ Mb/s
6. Without overhead: $75.6(0.75)=56.7$ Mb/s
7. Two streams: $\mathbf{113.4}$ Mb/s
:::
::: q S8. OFDM
BPSK, 4 subcarriers, bits 1010. Time samples? Check with the FFT.
!hint Change the bits to +1 and −1. Then the four formulas of the 4-point IFFT.
!ar الأربع قوانين بتاعة الـ IFFT.
---
1. Symbols: $X=(1,-1,1,-1)$
2. $x(0)=\dfrac{1-1+1-1}4=0$
3. $x(1)=\dfrac{X_0+jX_1-X_2-jX_3}4=\dfrac{1-j-1+j}4=0$
4. $x(2)=\dfrac{X_0-X_1+X_2-X_3}4=\dfrac44=1$
5. $x(3)=\dfrac{X_0-jX_1-X_2+jX_3}4=0$
6. Time samples: $\mathbf{(0,\ 0,\ 1,\ 0)}$
7. Check: the FFT of this is $X(k)=(-1)^k=(1,-1,1,-1)$ ✓
:::
::: q S9. Compare 2G, 3G and 4G
Access, channel width, switching, core, base station, handover.
!hint Every "compare" question wants a table. One row for each word of the question.
!ar أي سؤال compare اعمله **جدول**.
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
!hint Three loops: who does it, what does he measure, how often?
!ar Open تخمين في الأول. Inner سريع من الـ Node B. Outer بطيء من الـ RNC.
---
1. **Open loop:** only at the start. The phone estimates the loss from the pilot and raises its power until it gets an answer. Not exact.
2. **Closed inner loop:** the Node B compares the SIR with the target and sends TPC bits, **1500 times per second**. Faster than fast fading.
3. **Closed outer loop:** the RNC looks at the block errors (BLER) and changes the SIR target, every 10 ms or more.
4. Why all this: near-far effect, more capacity, longer battery life.
:::
::: q S11. Name the four types of handoff by the network level
For each one say who does it.
!hint Start inside one cell and go up: same cell, same BSC, other BSC, other MSC.
!ar من جوه لبره: نفس الخلية، نفس الـ BSC، BSC تاني، MSC تاني.
---
!fig hotypes | The higher the level, the more equipment must help.
1. **Intra-cell:** another frequency in the same cell, because of interference. BSC.
2. **Intra-BSS:** to another cell of the same BSC. BSC.
3. **Inter-BSS:** to a cell of another BSC. MSC.
4. **Inter-MSC:** to a cell of another MSC. Both MSCs.
:::
::: q S12. Guard band of 1.4 MHz and of 10 MHz in LTE
Guard band, occupied bandwidth, resource blocks and subcarriers of both.
!hint 1.4 MHz is the special case: round down BW/180 first. For 10 MHz use 200 kHz for one block.
!ar 1.4 MHz حالة خاصة بقانون $N_{ref}$. والباقي اقسم على 200 kHz.
---
1. 1.4 MHz: $N_{ref}=\left\lfloor\dfrac{1400}{180}\right\rfloor=\lfloor7.78\rfloor=7$
2. Guard: $\dfrac{1400-(7-1)180}2=\mathbf{160}$ kHz on each side
3. Occupied: $1400-2(160)=\mathbf{1080}$ kHz, $\dfrac{1080}{180}=\mathbf6$ RB, $6(12)=\mathbf{72}$ subcarriers
4. 10 MHz: $\dfrac{10\,000}{200}=\mathbf{50}$ RB, $50(12)=\mathbf{600}$ subcarriers
5. Occupied: $600(15)=\mathbf9$ MHz, guard $\dfrac{10-9}2=\mathbf{0.5}$ MHz on each side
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

=== morning | exam | Morning of the exam | Twenty minutes, nothing new | From the revision sheet
Nothing new in the morning. Only this page, then put the phone away.

!ar الصبح متذاكرش حاجة جديدة. الصفحة دي بس، وبعدين اقفل الموبايل.
## Take with you
Prepare these at night, not in the morning.

!ar جهزهم بالليل مش الصبح.
University card, two blue pens, a pencil and a ruler for the drawings, a scientific calculator (check that it is in **degrees** and that `log` is base 10), water.
## Ten numbers
Say them aloud once.

!ar قولهم بصوت عالي مرة واحدة.
| | |
|---|---|
| Cell area | $2.6R^2$ |
| Valid N | 1, 3, 4, 7, 9, 12, 13, 16, 19 |
| GSM | 200 kHz, 8 slots, 270.8 kb/s, 4.615 ms |
| GSM 900 | 890 to 915 up, 935 to 960 down, 124 carriers |
| UMTS | 5 MHz, 3.84 Mcps, 15 slots in 10 ms |
| HSDPA | SF 16, 2 ms, 15 codes |
| LTE | 15 kHz, 12 subcarriers, 84 RE, 14000 symbols per second |
| Hata | up to 1500 MHz, COST 231 above |
| dB | 3 is ×2, 7 is ×5, 10 is ×10 |
| Speed | km/h ÷ 3.6 |
## Six formulas
$$N\ge\tfrac13(6r)^{2/n}\qquad \Delta t=\frac{d_{max}-d_{HO}}{v}\qquad \text{users}=\frac{A}{\lambda H}$$
$$FSPL=32.4+20\log f+20\log d\qquad N=\frac{G_p}{(E_b/I_0)(1+rif)}+1\qquad R=12RB\cdot b\cdot14000$$
## Three drawings
Draw them in the air with your finger: GSM, UMTS, LTE. The names of the links matter more than the boxes.

!ar ارسمهم في الهوا بصباعك: GSM ثم UMTS ثم LTE. والوصلات أهم من المربعات.
- GSM: MS, BTS, BSC, MSC with **Um, Abis, A**
- UMTS: UE, Node B, RNC, core with **Uu, Iub, Iu**, and **Iur** between two RNCs
- LTE: UE, eNB, MME, S-GW, P-GW with **X2, S1**. No RNC
## In the hall
!ar اقرا الأربع أسئلة الأول. ابدأ بالأسهل. من 35 لـ 40 دقيقة للسؤال. ومتسيبش حاجة فاضية.
1. Read all four questions. Start with the easiest.
2. 35 to 40 minutes for each question, then move on.
3. Write the formula first, a unit on every line, a box around every answer.
4. The last 25 minutes: units, rounding, missing parts.

=== rules | rules | Revision sheet | Rules, steps, drawings and traps | All chapters
The whole course on one page: rules, steps and drawings. Read it on the last evening. Cover the right side and say the formula from memory.

!ar ورقة المراجعة: كل القوانين والخطوات والرسومات. اقراها آخر الليل قبل الامتحان، وغطي الحل وقول القانون من دماغك.
!ar **قرب لفوق:** عدد الـ clusters و $N$. **قرب لتحت:** القنوات والمستخدمين.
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
=== sum1 | rules | Chapter 1 summary | Everything in Chapters 1a and 1b on one sheet | Both lectures, Sheets 1 and 2, Midterm 1, 3, 4 and 5, Quiz 1 (2 and 3), Quiz 2 (1)
Read the explanation and the symbols once. Then keep the rules open and go through the 18 question types. The line **Why** under each step says why you use that step there.
## Chapter 1a explained
**The problem.** The frequencies are limited. With one strong tower for a whole city, each channel serves one person in the city.

**The idea.** Use many weak towers. Each one covers a small area, the **cell**. Its signal dies after a few kilometres, so another cell further away can use the same frequency again. This is **frequency reuse**: more users without more bandwidth.

**The cluster.** Take all the channels and share them between $N$ neighbour cells, so that no two of them have the same channels. This group is a **cluster**. Copy it over the whole city. Cells with the same channels are **co-channel cells**, and the distance between them is $D$.
!fig cluster | A cluster of N = 7 repeated. Cells with the same letter use the same channels.
**The trade you meet in every question**

| Small N | Large N |
|---|---|
| small clusters, so more of them fit: **more capacity** | fewer clusters: less capacity |
| co-channel cells are near: **more interference** | co-channel cells are far: **better quality** |

So you take the **smallest N that is still clean enough**.

**To find the co-channel cell:** walk $i$ cells straight, turn 60° counter-clockwise, walk $j$ cells. There are six of them around you.

**Why a hexagon?** It fills the map with no gaps and no overlap, its six neighbours are all at the same distance, and it is near to a circle, so you need the fewest cells. Real cells have another shape, the **footprint**.

**Smaller cells give** more capacity, more handoffs, more interference and more complexity, but less transmit power.

| Cell | Size | Where |
|---|---|---|
| Macro | up to 20 km | remote areas |
| Micro | 400 m to 2 km | shopping centres, airports |
| Pico | 4 to 200 m | inside buildings |
| Femto | up to 40 m | inside rooms |

**Where is the tower?** Center-excited: in the middle, with an omnidirectional antenna. Edge-excited: on three corners, with sectored antennas.

**Who gets which channel?**

| Assignment | How | Good | Bad |
|---|---|---|---|
| **Fixed** (FCA) | each cell owns its channels, and can borrow from a neighbour | simple | calls blocked when all are busy |
| **Dynamic** (DCA) | the MSC gives a channel for each call | less blocking | heavy load on the MSC |
| **Hybrid** (HCA) | a fixed set first, then a shared set | good in heavy traffic | more complex |

**The transmitter in order:** format, source coding (fewer bits), encryption (secret), channel coding (extra bits that correct errors), multiplexing, modulation, amplifier and antenna. The receiver does the same backwards.

**Why modulate?** The antenna must be about $\lambda/4$: 75 km at 1 kHz, but 8 cm at 900 MHz. And many users can sit beside each other on different carriers.

| Modulation | What changes | Bits per symbol |
|---|---|---|
| ASK, FSK, BPSK | amplitude, frequency, phase | 1 |
| QPSK | phase, 4 values | 2 |
| 8-PSK | phase, 8 values | 3 |
| 16-QAM, 64-QAM | amplitude and phase | 4, 6 |

More bits per symbol is faster, but it needs a stronger signal.

| Mode | Direction | Example |
|---|---|---|
| Simplex | one way | radio, TV |
| Half duplex | two ways, one at a time | walkie-talkie |
| Full duplex | two ways together, **twice the bandwidth** | mobile phone |
## Chapter 1b explained
**Interference** is a signal from another user that enters your receiver. It is the main limit of a cellular system.

| Kind | Cause | Cure |
|---|---|---|
| **Near-far** | a near phone covers a far phone in the same cell | power control |
| **Adjacent channel** | the next frequency leaks through the filter | better filters, channels of one cell far apart |
| **Co-channel** | another cell uses the same frequency | **distance**, so a larger $N$ |

More power does not cure co-channel interference, because the other cells would do the same.

**The S/I idea.** You stand at the edge of your cell, the worst place. Your signal travels $R$. Each interferer travels about $D$. Six cells in the first ring interfere.
!fig tier | The six grey cells use the same frequency as the cell in the middle.
**Handoff.** You move, the signal gets weak at the edge, and the network moves your call to a free channel of the next cell. It starts at the level $P_{HO}$ and must finish before the level $P_{min}$, or the call is lost. The space between the two levels is the **margin** $\Delta P$.
!fig handoff | The margin gives the MSC the time to finish.
| Margin | Result |
|---|---|
| too large | handoff too early, useless handoffs, load on the MSC |
| too small | not enough time, the call drops |
| faster phone | less time, so it needs a **larger** margin |

| Hard handoff | Soft handoff |
|---|---|
| break before make | make before break |
| one tower at a time | two or more towers together |
| the next cell has another frequency | same frequency |
| GSM | CDMA, UMTS |

**Soft handoff steps:** the new tower rises above T_ADD and joins the active set. The old one falls below T_DROP and the timer T_TDROP starts. If it does not come back before the timer ends, it leaves.

| Type | From and to | Who does it |
|---|---|---|
| Intra-cell | another frequency in the same cell | BSC |
| Intra-BSS | another cell, same BSC | BSC |
| Inter-BSS | another BSC, same MSC | MSC |
| Inter-MSC | another MSC | both MSCs |

**More capacity without new frequencies**

| Method | What happens | Price |
|---|---|---|
| **Cell splitting** | $R$ gets smaller, $D/R$ stays. Half the radius gives about 4 times the cells. | more towers and handoffs |
| **Sectoring** | $R$ stays. 120° leaves 2 interferers of 6, and 60° leaves 1, so $N$ can be smaller. | more antennas, less trunking efficiency |
| **Microcell zone** | three zones, one base station, the same channel follows the phone. No handoff at the MSC. | three sites for each cell |

!fig sector | With 120° sectors only the two red cells point at the phone.
**Umbrella cell:** one large cell above many small ones. Fast cars use the large one, so they need few handoffs.

| Repeater | Relay |
|---|---|
| amplifies everything, the noise too | decodes, corrects, sends again |
| SNR is not better | SNR is better |
| more coverage, **no** more capacity | used at the cell edge |

**Trunking.** Many users share a few channels, because they do not all talk together. If all channels are busy, a new call is **blocked**. The **GoS** is the part of the calls that is blocked in the busiest hour. Smaller is better.

| Erlang B | Erlang C |
|---|---|
| a blocked call is lost | a blocked call waits in a queue |
| probability that a call is refused | probability that you wait longer than a given time |

**Trunking efficiency:** one large group of channels carries more than the same channels in small groups. At 1%, 20 channels carry 12.0 Erlang, but two groups of 10 carry only 8.92.
## Symbols and their names
**Cells**

| Symbol | Name | Unit |
|---|---|---|
| $R$ | cell radius, centre to corner | km |
| $d$ | distance between two neighbour cells | km |
| $D$ | reuse distance, between two co-channel cells | km |
| $Q$ | co-channel reuse ratio, $D/R$ | none |
| $N$ | cluster size | cells |
| $i,\ j$ | steps to the co-channel cell | cells |
| $1/N$ | reuse factor | none |
| $A_{cell}$ | area of one cell | km² |
| $A_{total}$ | area of the city | km² |
| $S$ | all channels of the operator | channels |
| $K$ | channels of one cell | channels |
| $M$ | number of clusters in the city | clusters |
| $C$ | capacity of the system | channels |

**Interference and power**

| Symbol | Name | Unit |
|---|---|---|
| $S/I$ | signal to interference ratio | ratio or dB |
| $r$ | the needed S/I as a ratio | none |
| $n$ | path loss exponent: 2 in free space, about 4 in a city | none |
| $n_0$ | number of interferers in the first ring | cells |
| $n_1,\ n_2$ | exponent in your cell, exponent of the interferer | none |
| $P_t,\ P_r$ | transmitted power, received power | W or dBm |
| $P_0$ | received power at the reference distance | dBm |
| $d_0$ | reference distance | m or km |
| $G_b,\ G_m$ | gain of the base station, gain of the mobile | dBi |
| $\lambda$ | wavelength, $c/f$ | m |

**Handoff**

| Symbol | Name | Unit |
|---|---|---|
| $P_{HO}$ | handoff level | dBm |
| $P_{min}$ | minimum level, below it the call is lost | dBm |
| $\Delta P$ | handoff margin | dB |
| $d_{HO}$ | distance where the handoff starts | m |
| $d_{max}$ | distance where the call is lost | m |
| $v$ | speed | m/s |
| $\Delta t$ | time for the handoff | s |

**Trunking**

| Symbol | Name | Unit |
|---|---|---|
| $\lambda$ | request rate, calls per hour of one user | calls/h |
| $H$ | holding time, length of a call | h |
| $A_u$ | traffic of one user | Erlang |
| $A$ | traffic one cell can carry | Erlang |
| $C$ | channels of one cell | channels |
| GoS, $P_b$ | grade of service, probability of blocking | none |

**Short names**

| Short | Full name |
|---|---|
| BS, BTS | base station, base transceiver station: the tower |
| MS | mobile station: the phone |
| BSC | base station controller: controls a group of towers |
| BSS | base station subsystem: one BSC with its towers |
| MSC, MTSO | mobile switching centre, mobile telephone switching office |
| CAI | common air interface |
| FVC, RVC | forward (down) and reverse (up) voice channel |
| FCC, RCC | forward (down) and reverse (up) control channel |
| RSSI | received signal strength indicator |
| FDD, TDD | frequency and time division duplex |
| EIRP | effective isotropic radiated power |
| T_ADD, T_DROP, T_TDROP | add threshold, drop threshold, drop timer |

::: watch One letter, two meanings
- $\lambda$: wavelength in metres, or calls per hour in trunking.
- $A$: area in km², or traffic in Erlang.
- $C$: capacity of the system, or channels of one cell in Erlang B.
- $S$: all channels, or signal power in S/I.
- $N$: cluster size. $n$: path loss exponent. $n_0$: number of interferers.
:::
## All the rules
::: rule Cells
$$A_{cell}=\frac{3\sqrt3}2R^2=2.6R^2\qquad d=\sqrt3R\qquad N=i^2+ij+j^2$$
$$D=\sqrt{3N}\,R\qquad Q=\frac DR=\sqrt{3N}$$
Valid N: **1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28**
:::
::: rule Channels and capacity
$$S=\frac{\text{band}}{\text{duplex channel}}\qquad K=\frac SN\qquad M=\frac{A_{total}}{N\,A_{cell}}\qquad C=M\,S$$
Users at one time = channels × time slots.
:::
::: rule Signal to interference
$$\frac SI=\frac{(\sqrt{3N})^n}{n_0}\qquad N\ge\frac13\,(n_0\,r)^{2/n}\qquad n=4:\ N\ge\sqrt{\frac{6r}9}$$
$n_0=6$ omnidirectional, $2$ with 120° sectors, $1$ with 60° sectors. S/I is a **ratio** here.
:::
::: rule Received power
$$P_r(d)=P_0-10n\log\frac d{d_0}\qquad d=d_0\,10^{(P_0-P_r)/10n}$$
Only if you are asked for $P_0$ itself: $P_0=\dfrac{P_tG_bG_m\lambda^2}{(4\pi)^2d_0^2}$, with gains as ratios.
:::
::: rule Minimum cell radius, one interferer
$$k=\sqrt{3N}-1\qquad\frac SI=10n_2\log k+10(n_2{-}n_1)\log R$$
Here S/I is in **dB**.
$R$ is in km when $d_0=1$ km.
:::
::: rule Handoff
$$\Delta P=P_{HO}-P_{min}\qquad\Delta t=\frac{d_{max}-d_{HO}}v$$
:::
::: rule Cell splitting
$$P_{t2}=P_{t1}\left(\frac{R_2}{R_1}\right)^n\qquad\text{number of cells}\times\left(\frac{R_1}{R_2}\right)^2$$
:::
::: rule Trunking
$$A_u=\lambda H\qquad N_{users}=\frac A{A_u}\qquad A_{ch}=\frac AC\qquad P_b=\frac{A^C/C!}{\sum_{k=0}^CA^k/k!}$$
:::
**Erlang B table.** Row: channels of one **cell**. Column: GoS. The number is $A$ in Erlang.

| Channels | 0.01 | 0.005 | 0.002 | 0.001 |
|---|---|---|---|---|
| 2 | 0.153 | 0.105 | 0.065 | 0.046 |
| 4 | 0.869 | 0.701 | 0.535 | 0.439 |
| 5 | 1.36 | 1.13 | 0.900 | 0.762 |
| 10 | 4.46 | 3.96 | 3.43 | 3.09 |
| 20 | 12.0 | 11.1 | 10.1 | 9.41 |
| 24 | 15.3 | 14.2 | 13.0 | 12.2 |
| 30 | 20.34 | 19.03 | 17.5 | 16.68 |
| 31 | 21.19 | 19.85 | 18.2 | 17.44 |
| 40 | 29.0 | 27.3 | 25.7 | 24.5 |
| 41 | 29.89 | 28.23 | 26.5 | 25.24 |
| 70 | 56.1 | 53.7 | 51.0 | 49.2 |
| 100 | 84.1 | 80.9 | 77.4 | 75.2 |

**Table to check your S/I** (six interferers)

| N | Q | dB for n = 4 | dB for n = 3 |
|---|---|---|---|
| 3 | 3 | 11.3 | 6.5 |
| 4 | 3.46 | 13.8 | 8.4 |
| 7 | 4.58 | 18.7 | 12.1 |
| 9 | 5.20 | 20.8 | 13.7 |
| 12 | 6 | 23.3 | 15.6 |
| 13 | 6.24 | 24.0 | 16.1 |
| 19 | 7.55 | 27.3 | 18.6 |
## Conversions and rounding
Do the conversion **before** you touch the formula.

| From | To | Do this | Example |
|---|---|---|---|
| dB | ratio | $10^{dB/10}$ | 18 dB = 63.1 |
| ratio | dB | $10\log$ | 7.49 = 8.75 dB |
| W | dBW | $10\log P$ | 20 W = 13 dBW |
| W | dBm | $10\log(1000P)$ | 20 W = 43 dBm |
| dBm | W | $10^{dBm/10}\div1000$ | 46 dBm = 39.8 W |
| dBW | dBm | + 30 | −60 dBW = −30 dBm |
| dBd | dBi | + 2.14 | 0 dBd = 2.14 dBi |
| km/h | m/s | ÷ 3.6 | 60 km/h = 16.67 m/s |
| minutes | hours | ÷ 60 | 2 min = 0.0333 h |
| seconds | hours | ÷ 3600 | 90 s = 0.025 h |
| MHz | kHz | × 1000 | 24 MHz = 24 000 kHz |
| simplex | duplex | × 2 | 25 kHz = 50 kHz |
| GoS % | table column | ÷ 100 | 0.5% = 0.005 |
| µW | W | $\times10^{-6}$ | 1 µW = −60 dBW |

| dB | 3 | 6 | 7 | 10 | 12 | 15 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|
| ratio | 2 | 4 | 5 | 10 | 15.85 | 31.62 | 63.1 | 100 |

::: rule Adding in dB
dBm + dB = dBm. dBm − dBm = **dB**. Never add two dBm values: change them to mW first.
:::
| Round | What | Reason |
|---|---|---|
| **up** | clusters $M$ | the whole city must be covered |
| **next valid** | cluster size $N$ | a smaller N fails the S/I, and only valid sizes exist |
| **down** | channels per cell | there is no part of a channel |
| **down** | users | one more user breaks the GoS |
## How the questions are built
A long question is a chain of short ones. Find where the chain starts, then walk.

| Chain | Walk |
|---|---|
| **City** | $R$ → cell area → cluster area → $M$ → $C$ |
| **Band** | MHz → duplex width → $S$ → take control away → $K$ → users |
| **Interference** | dB → ratio → $N$ → next valid → check in dB |
| **Radius** | $N$ → $D-R=kR$ → S and I in dB → subtract → $R$ |
| **Handoff** | levels → two distances → $\Delta d$ → m/s → $\Delta t$ |
| **Traffic** | $\lambda,H$ → $A_u$ → table $A$ → users per cell → × cells → share |
| **Everything** | City, then Band, then Traffic |

**See the word, know the type**

| You read | Type |
|---|---|
| "can be a cluster size" | 1 |
| $i$, $j$, "reuse distance", "reuse factor" | 2 |
| MHz, kHz, simplex, duplex, control channels | 3 |
| city area, "capacity", "compare N = 4 and N = 7" | 4, 5 |
| "S/I at least ... dB", "smallest cluster" | 6, 7 |
| "is it enough?", N is given | 8 |
| sectors, 120°, 60° | 9 |
| two exponents, "minimum radius" | 10 |
| "power at ... is ...", other distances | 11 |
| "the radius is halved" | 12 |
| two levels, a speed, "how long does the MSC have" | 13 |
| "the handoff needs ... seconds" | 14 |
| calls per hour, minutes, GoS | 15, 16 |
| area, N, MHz, GoS and traffic together | 17 |
| S/I and a band or an area together | 18 |

**Write every answer in this form:** given with units, formula, conversion, numbers, result with its unit, then one sentence if it says "compare" or "is it enough".
## Questions on cells (1a)
::: type 1. Which cluster size is possible?
**Seen in:** lecture example 1. **Example:** 3, 8, 15 or 21?
1. Write $N=i^2+ij+j^2$ *Clusters must fit together without gaps, and only these sizes do.*
2. List the values: 1, 3, 4, 7, 9, 12, 13, 16, 19, 21 ... *$i$ and $j$ count whole cells, so they are whole numbers.*
3. Look for the numbers in the list: $\mathbf3$ and $\mathbf{21}$ *A number that is not in the list cannot be built from any $i$ and $j$.*
:::
::: type 2. Cluster geometry
**Seen in:** lecture example 3, Sheet 1.7. **Example:** $i=3$, $j=2$, $R=2$ km.
1. $N=9+6+4=\mathbf{19}$ *$i$ and $j$ are the way from a cell to its co-channel cell, so they fix the size of the cluster.*
2. $A_{cell}=2.6(2)^2=\mathbf{10.4}$ km² *A hexagon is six triangles, which gives 2.6 R².*
3. Cluster: $19(10.4)=\mathbf{197.6}$ km² *A cluster is N equal cells.*
4. $Q=\sqrt{3(19)}=\mathbf{7.55}$ *This is the distance measured in radii. It depends on N only.*
5. $D=QR=7.55(2)=\mathbf{15.1}$ km *Multiply by the real radius to get kilometres.*
6. Reuse factor $=\dfrac1{19}$ *N cells share all the channels, so each one gets 1/N.*
:::
::: type 3. Channels per cell from the band
**Seen in:** Sheet 1.1, 1.2 and 1.7, lecture examples 5 and 6. **Example:** 24 MHz for both directions, simplex channel 30 kHz, 40 control channels in the system, N = 4, 8 time slots.
1. Duplex channel: $2(30)=60$ kHz *A call needs one channel up and one channel down.*
2. $S=\dfrac{24\,000}{60}=\mathbf{400}$ channels *This is how many channels fit beside each other in the band. Both must be in kHz.*
3. Traffic channels: $400-40=\mathbf{360}$ *Control channels do not carry voice.*
4. $K=\dfrac{360}4=\mathbf{90}$ per cell *A cluster uses each channel once, so its N cells share them.*
5. Users: $90(8)=\mathbf{720}$ *With 8 time slots, 8 users take turns on one channel.*

**If the question changes**

- "Duplex channel 60 kHz": do not multiply by 2. It is already for two directions.
- "Uplink 880 to 915, downlink 925 to 960 MHz": use one band only, $35/0.2=175$. The other band is the pair.
- "10 control channels **per cell**": divide by N first, then subtract 10.
:::
::: type 4. Capacity of a city, and compare two clusters
**Seen in:** Midterm 1, lecture examples 2 and 4, Sheet 1.4. **Example:** 1200 km², R = 1.8 km, 840 channels, N = 4 and N = 7.
1. $A_{cell}=2.6(1.8)^2=\mathbf{8.42}$ km² *You need the size of one cell to know how many fit. Skip this step if the area is given.*
2. Cluster, N = 4: $4(8.42)=33.7$ km² *Channels repeat with every cluster, so you count clusters, not cells.*
3. $M=\dfrac{1200}{33.7}=35.6$, so $\mathbf{36}$ *Round up, because the whole city must be covered.*
4. $C=36(840)=\mathbf{30\,240}$ channels *Every cluster uses all 840 channels once.*
5. N = 7: cluster $59$ km², $M=20.3$, so $\mathbf{21}$, and $C=21(840)=\mathbf{17\,640}$ *The same steps with larger clusters, so fewer fit.*
6. Compare: N = 4 has **more capacity** and **more interference**. N = 7 has less of both. *$Q$ falls from 4.58 to 3.46, so the co-channel cells are nearer.*

**Only the number of cells?** City area ÷ cell area.
:::
::: type 5. Users that the network serves at one time
**Seen in:** Sheet 1.1, 1.2 and 1.3. **Example:** 50 × 30 km, N = 12, R = 5 km, 60 MHz, 200 kHz, 8 slots.
1. City: $50(30)=1500$ km² *You compare areas, so both must be in km².*
2. Cluster: $12(2.6)(5)^2=\mathbf{780}$ km² *Cell area times N.*
3. $M=\dfrac{1500}{780}=1.92$, so $\mathbf2$ *Round up to cover the city.*
4. $S=\dfrac{60}{0.2}=300$, $K=\dfrac{300}{12}=\mathbf{25}$ *First the channels of the band, then the share of one cell.*
5. Cell: $25(8)=\mathbf{200}$ users *Each channel has 8 time slots.*
6. Cluster: $200(12)=2400$. City: $2400(2)=\mathbf{4800}$ users *Go up the same way you came down: cell, cluster, city.*
:::
## Questions on interference (1b)
::: type 6. Smallest cluster from S/I
**Seen in:** Midterm 3, Quiz 1 question 2, lecture example 7. **Example:** at least 18 dB, $n=3.5$, six interferers, choose from 3, 4, 7, 12.
1. $r=10^{18/10}=\mathbf{63.1}$ *The formula divides two powers in watts. dB is a logarithm, so it cannot go in.*
2. $63.1=\dfrac{(\sqrt{3N})^{3.5}}6$ *Your signal travels R, six interferers travel D, and D/R is √(3N).*
3. $(3N)^{1.75}=6(63.1)=378.6$ *Move the 6 to get N alone. A square root to the power 3.5 is the power 1.75.*
4. $3N=378.6^{1/1.75}=29.7$ *The opposite power removes the 1.75.*
5. $N\ge\mathbf{9.9}$ *Divide by 3.*
6. $\mathbf{N=12}$ *9.9 is not a cluster. A smaller N is not clean enough, and a larger one loses capacity.*
7. Check: $10\log\dfrac{36^{1.75}}6=\mathbf{19.45}$ dB, more than 18 ✓ *It shows that your N passes, and it finds calculator mistakes.*

**Shortcut for $n=4$:** $N=\sqrt{6r/9}$. AMPS at 18 dB gives 6.49, so 7. GSM at 12 dB gives 3.25, so 4.
:::
::: type 7. Test the values of a list
**Seen in:** Quiz 1 question 3, lecture example 8. **Example:** 15 dB, $n=3$, N from 3, 7, 12, largest capacity.
1. Start with the smaller values *The largest capacity means the smallest N that passes.*
2. N = 3: $\dfrac{3^3}6=4.5=\mathbf{6.5}$ dB, no *$Q=\sqrt9=3$. Below 15 dB, so it fails.*
3. N = 7: $\dfrac{4.583^3}6=16.04=\mathbf{12.05}$ dB, no *Still below 15 dB.*
4. N = 12: $\dfrac{6^3}6=36=\mathbf{15.56}$ dB, yes *The first value above 15 dB is the answer.*
5. $\mathbf{N=12}$ *With $n=4$ the answer is 7. A smaller n lets the interference travel further, so the cells must be further apart.*
:::
::: type 8. N is given: is the signal good enough?
**Seen in:** Sheet 1.7 and 1.8. **Example:** $i=1$, $j=2$, $n=2.5$, 15 dB needed.
1. $N=1+2+4=\mathbf7$ *The formula needs N, and the drawing gives only the steps.*
2. $Q=\sqrt{21}=4.58$ *How many times further the interferer is than your tower.*
3. $\dfrac SI=\dfrac{4.58^{2.5}}6=\mathbf{7.49}$ *The advantage of distance, divided by the six interferers.*
4. $10\log7.49=\mathbf{8.75}$ dB *The target is in dB, so compare in dB.*
5. $8.75<15$: **not enough** *Always write yes or no with the two numbers.*
6. What to do: go to type 6 with 15 dB. $N\ge22.15$, so $\mathbf{N=25}$ *Move the interferers further away. The sheet takes 27, but 25 ($i=5$, $j=0$) also passes with 15.66 dB.*
:::
::: type 9. What do sectors change?
**Seen in:** the lecture explains it. It is not in Sheets 1 and 2. **Example:** N = 4, $n=4$.
1. $(\sqrt{12})^4=144$ *The distances do not change, so this part is the same for all antennas.*
2. Omnidirectional: $\dfrac{144}6=24=\mathbf{13.8}$ dB *All six co-channel cells reach you.*
3. 120°: $\dfrac{144}2=72=\mathbf{18.6}$ dB *Only two of them point at you.*
4. 60°: $\dfrac{144}1=\mathbf{21.6}$ dB *Only one points at you.*
5. New N for 18 dB with 120°: $\sqrt{\dfrac{2(63.1)}9}=3.74$, so $\mathbf{N=4}$ and not 7 *Use the same rule with 2 in place of 6.*
6. Each cell gets $\dfrac74=1.75$ times more channels *K = S/N, so a smaller N is the gain in capacity.*
7. Price: each sector has $K/3$ channels *Small groups carry less traffic. This is the loss of trunking efficiency.*
:::
::: type 10. Minimum cell radius
**Seen in:** lecture example 9, Sheet 1.9 and 1.10. **Example:** N = 12, own cell $n_1=2$, one interferer $n_2=3.5$, 30 dB, $d_0=1$ km.
1. $D=\sqrt{36}R=6R$ *N gives the distance to the co-channel cell.*
2. Interferer at $D-R=\mathbf{5R}$ *You stand on the edge nearest to it. This is the worst place.*
3. $S=P_0-20\log R$ *Your signal travels R and loses $10n_1$ for every 10 times the distance.*
4. $I=P_0-35\log(5R)=P_0-24.46-35\log R$ *The interferer travels 5R with its own exponent. Split the log to take R out.*
5. $S-I=24.46+15\log R$ *In dB, dividing becomes subtracting. $P_0$ cancels, so power, gains and frequency are not needed.*
6. $24.46+15\log R=30$, so $\log R=0.369$ *At the minimum radius the S/I is exactly the target.*
7. $R=10^{0.369}=\mathbf{2.34}$ km *$10^x$ removes the log. It is in km because $d_0$ is 1 km.*

**Why not the short formula?** It needs the same exponent for the signal and the interference.
:::
::: type 11. Received power at another distance
**Seen in:** Sheet 1.5 and 1.6. **Example:** 1 µW at 0.5 km, $n=3$. Power at 1 km and at 10 km?
1. $P_0=10\log10^{-6}=\mathbf{-60}$ dBW *The law is a subtraction in dB, so the known power must be in dB.*
2. $P_r(d)=-60-30\log\dfrac d{0.5}$ *One known point is enough. Frequency and gains are already inside it.*
3. 1 km: $-60-30\log2=\mathbf{-69.03}$ dBW *Only the ratio of the distances counts.*
4. 10 km: $-60-30\log20=\mathbf{-99.03}$ dBW *The same line with the ratio 20.*
5. In dBm add 30: $-39.03$ and $-69.03$ dBm *1 W is 1000 mW, and $10\log1000=30$.*
:::
::: type 12. The cell is split
**Seen in:** the lecture gives the rule. It is not in Sheets 1 and 2. **Example:** R from 2 km to 1 km, $P_{t1}=20$ W, $n=4$.
1. $P_{t2}=20\left(\dfrac12\right)^4=\mathbf{1.25}$ W *The edge is nearer, and it must receive the same power as before.*
2. In dB: $10\log16=\mathbf{12}$ dB less *16 is $2^4$.*
3. Cells: $\left(\dfrac21\right)^2=\mathbf4$ times more *The area goes with R², so four small cells fill one large cell.*
4. Capacity: about **4 times** *Each new cell uses its K channels again.*
5. S/I: **no change** *D gets smaller together with R, so D/R stays.*
:::
## Questions on handoff (1b)
::: type 13. How long does the MSC have?
**Seen in:** Midterm 5, lecture example 10, Sheet 2.1. **Example:** $P_0=5$ dBm at 1 m, $n=3$, $P_{HO}=-85$, $P_{min}=-90$ dBm, 60 km/h. What changes at 100 km/h?
1. Law: $P_r=5-30\log d$ *The levels are powers, but you need distances. This law joins them.*
2. Start: $30\log d_{HO}=5-(-85)=90$, $d_{HO}=\mathbf{1000}$ m *The MSC starts to work at this level. Minus a minus is plus.*
3. Limit: $30\log d_{max}=95$, $d_{max}=\mathbf{1468}$ m *Below $P_{min}$ the call is lost, so this is the last point.*
4. $\Delta d=1468-1000=468$ m *The phone drives this way while the MSC works.*
5. $v=\dfrac{60}{3.6}=16.67$ m/s *The distance is in metres, so the speed must be in m/s.*
6. $\Delta t=\dfrac{468}{16.67}=\mathbf{28.1}$ s *Time is distance over speed.*
7. At 100 km/h: $\dfrac{468}{27.78}=16.8$ s, so **ΔP must increase** *The MSC needs a fixed time. A faster phone needs a longer way, so the handoff must start earlier.*
:::
::: type 14. The time is given, find the margin
**Seen in:** Sheet 2.2. **Example:** $P_0=0$ dBm at 1 m, $n=3$, $P_{min}=-90$ dBm, 108 km/h, the handoff needs 5 s.
1. $30\log d_{max}=90$, $d_{max}=\mathbf{1000}$ m *Start from the end: the handoff must be finished here.*
2. $v=\dfrac{108}{3.6}=30$ m/s, way $=30(5)=150$ m *The phone drives this way during the handoff.*
3. $d_{HO}=1000-150=\mathbf{850}$ m *Subtract, because the start is nearer to the tower.*
4. $P_{HO}=0-30\log850=\mathbf{-87.9}$ dBm *Change the distance back to a level.*
5. $\Delta P=-87.9-(-90)=\mathbf{2.1}$ dB *The margin is the difference of the two levels.*
:::
## Questions on traffic (1b)
::: type 15. Users of one system
**Seen in:** Midterm 4, lecture example 11, Sheet 2.3 and 2.4. **Example:** 200 cells of 24 channels, 3 calls per hour of 2 minutes, GoS 1%, 800 000 people.
1. $A_u=3\left(\dfrac2{60}\right)=\mathbf{0.1}$ Erlang *Erlang is hours of talking in one hour, so the minutes must become hours.*
2. Row 24, column 0.01: $A=\mathbf{15.3}$ Erlang *This is the most traffic that 24 channels carry when 1 call in 100 may be refused. Use the channels of one cell, because a user can only use his own cell.*
3. $\dfrac{15.3}{0.1}=\mathbf{153}$ users per cell *Traffic of the cell over traffic of one user. Round down, because one more user breaks the GoS.*
4. $153(200)=\mathbf{30\,600}$ users *All cells are equal, and each has its own channels.*
5. $\dfrac{30\,600}{800\,000}=\mathbf{3.8}$% *Market share is your users over all the people.*
:::
::: type 16. Two or three operators
**Seen in:** Midterm 4, lecture example 12, Sheet 2.5 and 2.6. **Example:** one million people, GoS 0.5%, 2 calls per hour of 3 minutes.
1. $A_u=2\left(\dfrac3{60}\right)=\mathbf{0.1}$ Erlang *The users behave the same for all operators, so do this once.*
2. Make a table, column 0.005 *The steps are the same for each operator, and the examiner sees all of them.*

| | A | B | C |
|---|---|---|---|
| Cells | 350 | 90 | 35 |
| Channels | 24 | 40 | 70 |
| $A$ from the table | 14.2 | 27.3 | 53.7 |
| Users per cell | 142 | 273 | 537 |
| All users | 49 700 | 24 570 | 18 795 |
| Share | 4.97% | 2.46% | 1.88% |

- Round the users per cell **before** you multiply by the cells. Otherwise you count parts of a user in every cell.
- Together: $\mathbf{93\,065}$ users, $\mathbf{9.31}$%. Add the users, then divide once.
:::
::: type 17. The whole city with Erlang B
**Seen in:** Quiz 2 question 1, lecture example 13, Sheet 2.7 and 2.8. **Example:** 1300 km², N = 7, R = 2 km, 40 MHz, duplex channel 60 kHz, GoS 1%, 0.03 Erlang per user.
1. Cluster: $7(2.6)(2)^2=72.8$ km², $M=\dfrac{1300}{72.8}=17.9$, so $\mathbf{18}$ *You need the number of cells, and the area gives it. Round up to cover the city.*
2. $S=\dfrac{40\,000}{60}=\mathbf{666}$ *The channel is already duplex, so no × 2.*
3. $K=\dfrac{666}7=\mathbf{95}$ *The Erlang table needs the channels of one cell.*
4. $A=\mathbf{84.1}$ Erlang *95 is not in the table, so the lecture reads the row 100. Write that you did this. The exact value for 95 is 79.4.*
5. Total: $84.1(7)(18)=\mathbf{10\,596.6}$ Erlang *There are N × M cells, and each carries A.*
6. Users: $\dfrac{10\,596.6}{0.03}=\mathbf{353\,220}$ *Total traffic over the traffic of one user.*
7. Users per channel: $\dfrac{353\,220}{666}=\mathbf{530}$ *Divide by all the channels S, not by K, because the users are of the whole city.*
:::
::: type 18. Interference first, then capacity
**Seen in:** Sheet 1.7 and 1.8 in parts. This one is a practice question of this site. **Example:** 18 MHz per direction, 200 kHz, 8 slots, 15 dB, $n=4$, 900 km², R = 2 km.
1. $r=10^{1.5}=31.62$, $N=\sqrt{\dfrac{6(31.62)}9}=4.59$, so $\mathbf{N=7}$ *N is not given, and every other step needs it. So interference comes first.*
2. $S=\dfrac{18}{0.2}=90$ *"Per direction" means the pair has its own 18 MHz, so no × 2.*
3. $K=\dfrac{90}7=12.9$, so $\mathbf{12}$ *Round down, there is no part of a channel.*
4. Users of a cell: $12(8)=\mathbf{96}$ *8 time slots.*
5. $M=\dfrac{900}{7(10.4)}=12.4$, so $\mathbf{13}$ *City over cluster area, round up.*
:::
## The same rules backwards
The exam can give the answer and ask for a number of the question. Most of these are practice ideas of this site, not from the sheets.

| You have | You want | Do this |
|---|---|---|
| cell area 8 km² | $R$ | $\sqrt{8/2.6}=1.75$ km |
| $D=15.1$, $R=2$ | $N$ | $(D/R)^2/3=19$ |
| $D=12$ km, N = 7 | $R$ | $D/\sqrt{3N}=2.62$ km |
| capacity 30 240, 840 channels | $M$ | $C/S=36$ |
| 90 channels per cell, N = 4, duplex 60 kHz | band | $90(4)(60)=21\,600$ kHz |
| N = 7, S/I = 18.66 dB | $n$ | $\dfrac{2\log(6r)}{\log(3N)}=4$ |
| $d_{HO}$, $d_{max}$ and the time | largest speed | $v=\Delta d/\Delta t$, then × 3.6 |
| 150 users of 0.1 Erlang, GoS 1% | channels | 15 Erlang: first row with $A\ge15$ is **24** |
| $A_u=0.1$, 3 calls per hour | call length | $H=0.1/3$ h = 2 min |
| 2 channels, $A=1$ Erlang | $P_b$ | $\dfrac{1/2}{1+1+1/2}=0.2$ |
## Theory questions and what to write
**Why do we use cells?** The band is limited. Low power and small cells let us use the same frequencies many times, so more users get service without more bandwidth.

**Why can more power not cure co-channel interference?** All cells send the same power, so it cancels in S/I. Only $N$ and $n$ are left in the formula.

**Derive the S/I formula.** $S\propto R^{-n}$. One interferer gives $D^{-n}$, and six give $6D^{-n}$. Divide: $\dfrac SI=\dfrac{(D/R)^n}6$. Then put $D/R=\sqrt{3N}$.

**What happens in a handoff?** The phone and the tower measure the signal. It falls to $P_{HO}$. The MSC finds a better cell and reserves a channel. The phone changes to it. This must end before $P_{min}$.

**Why do handoffs get priority?** A dropped call annoys people more than a blocked one. So the network keeps guard channels or puts handoffs in a queue.

**What is one Erlang?** One channel that is busy for a whole hour.

**What does Erlang B assume?** Random (Poisson) calls, very many users, a finite number of channels, every free channel open to everybody, exponential call length, and a blocked user may try again.

**What must the MSC know for dynamic assignment?** Which channels are busy, where the traffic is, and the RSSI.

**Compare, in a table:** small and large N, fixed and dynamic assignment, hard and soft handoff, splitting and sectoring, repeater and relay, Erlang B and C. All are in the first two parts of this sheet.

**Draw from memory:** the cluster of 7 with $D$, the first ring, the handoff curve with $P_{HO}$, $P_{min}$ and $\Delta P$, and the 120° sectors.
## Check before you hand it in
::: watch Marks people lose
- S/I left in dB inside the formula.
- An N that is not valid, like 8 or 10.
- Simplex not multiplied by 2, or duplex multiplied by 2.
- Control channels: in the system, subtract **before** ÷ N. Per cell, subtract **after**.
- Minutes not changed to hours, or km/h not changed to m/s.
- dBm mixed with dBW: the difference is 30.
- Clusters rounded down, or users rounded up.
- The Erlang table read with all channels and not with the channels of one cell.
- "Compare" or "is it enough?" answered with a number only.
:::
=== sum2 | rules | Chapter 2 summary | Everything in Chapter 2 on one sheet | The propagation lecture, Chapter 2, Sheet 3, Midterm 2, Quiz 1 (1)
This chapter answers one question again and again: **how much power arrives?** Choose the right model, then it is plus and minus in dB.
## Chapter 2 explained
**Why the signal gets weak.** Three things act together. Each one changes at its own speed.

| Reason | How fast | Cause |
|---|---|---|
| **Free space loss** | smooth, you can calculate it | the energy spreads over a larger and larger ball |
| **Large-scale fading** (shadowing) | slow, over tens of metres | buildings, hills and trees stand in the way |
| **Small-scale fading** | very fast, within half a wavelength | copies of the signal (multipath) add or cancel, and Doppler |

!fig fading | The straight line is distance, the slow waves are buildings, the fast shaking is multipath.

| What makes the paths | The object is | Example |
|---|---|---|
| **Reflection** | much larger than the wavelength | wall, ground |
| **Diffraction** | a sharp edge, the wave bends into the shadow | edge of a roof |
| **Scattering** | small, about a wavelength or less | lamp post, leaves |
| **Refraction** | another material, the wave changes direction inside it | glass, brick |

**Two results of multipath.** The copies come at different times, so one symbol runs into the next: **ISI**. And when you move, the frequency changes a little: **Doppler**.

**Three cures.** *Diversity*: use two copies that do not fade together (two times, two frequencies or two antennas). *Equalisation*: learn the channel from known bits and undo it. *Channel coding*: extra bits repair the errors that are left.

| A wave travels | Frequency | Example |
|---|---|---|
| along the ground | below 2 MHz | AM radio |
| back from the sky (ionosphere) | 2 to 30 MHz | short wave |
| in a straight line (line of sight) | above 30 MHz | satellite, microwave, mobile |

**Why does the phone get the lower band?** A lower frequency loses less power on the way, so the phone needs less power and the battery lives longer.

**Choose the model first**

| The question gives you | Use |
|---|---|
| "free space", "isotropic", "line of sight" | FSPL |
| the size of a horn or a dish | gain from the area, then FSPL |
| a power at one distance, and $n$ | log-distance law |
| a city, antenna heights, up to 1500 MHz | Okumura-Hata |
| a city, antenna heights, above 1500 MHz | COST 231 |
| a list of distances and powers | find $n$ first |

**Multiple access: how the users share the air**

| | Separated by | Price | Used in |
|---|---|---|---|
| **FDMA** | frequency | guard band | 1G |
| **TDMA** | time slot | guard time | 2G, together with FDMA |
| **CDMA** | code | power control | 3G |
| **OFDMA** | subcarriers and time | exact frequency and timing | 4G |
| **NOMA** | power | a complex receiver | after 4G |

Multiple access is about **who** shares. Duplex is about **up and down**: FDD uses two frequencies, TDD uses two times.

| Generation | Year | What is new |
|---|---|---|
| 1G | 1979 | analog voice, FDMA, 30 kHz channels: AMPS, NMT, TACS |
| 2G | 1992 | digital voice, SMS, circuit switched: GSM |
| 2.5G, 2.75G | 1994 to 1998 | packets: HSCSD, GPRS, EDGE |
| 3G | 1999 | codes, 2 Mb/s: UMTS, CDMA2000 |
| 4G | after 2006 | only IP packets, OFDMA: LTE |
| 5G | 2021 | 1 to 10 Gb/s, very small delay, many devices |

AMPS: 824 to 849 MHz up, 869 to 894 MHz down, 832 channels (790 voice, 42 control). **Circuit switching** keeps a line for you even when you are silent. **Packet switching** sends only when there is something to send.

**Operators** sell the service (Orange, Vodafone, Etisalat, WE). **Vendors** sell the equipment (Huawei, Ericsson, Nokia, Samsung, ZTE). **Contractors** build the sites. A site has a base station, antennas, GPS for the time, batteries or a generator, and the **backhaul** to the core network.
## Symbols and their names
| Symbol | Name | Unit |
|---|---|---|
| $P_t,\ P_r$ | transmitted power, received power | W, dBW or dBm |
| $G_t,\ G_r$ | gain of the transmitting and of the receiving antenna | ratio or dBi |
| $d$ | distance between the antennas | km in the loss formulas |
| $f$ | frequency | MHz in the loss formulas |
| $c$ | speed of light, $3\times10^8$ | m/s |
| $\lambda$ | wavelength | m |
| $A_e$ | effective area, the area that catches the wave | m² |
| $e_a$ | efficiency of the antenna, 1 if not given | none |
| FSPL, $L$ | free space path loss, path loss | dB |
| $d_0$ | reference distance, where the power was measured | m or km |
| $P_0=P_r(d_0)$ | power at the reference distance | dBW or dBm |
| $n$ | path loss exponent | none |
| $h_b,\ h_m$ | height of the base station, height of the mobile | m |
| $a(h_m)$ | correction for the height of the mobile | dB |
| $C_M$ | correction for the centre of a big city: 0 or 3 | dB |
| $x_i$ | short name for $\log(d_i/d_0)$ | none |
| $P_i$ | measured power at the distance $d_i$ | dBm |
| $f_d$ | Doppler shift | Hz |
| $v$ | speed of the phone | m/s |
| $\theta$ | angle between your direction and the wave | degrees |

| Short | Full name |
|---|---|
| LOS | line of sight |
| ISI | inter-symbol interference |
| EIRP | effective isotropic radiated power, $P_t+G_t$ |
| dBi | gain against an isotropic antenna, which sends equally in all directions |
| FDMA, TDMA, CDMA | frequency, time, code division multiple access |
| OFDMA, NOMA | orthogonal frequency division, non-orthogonal multiple access |
| MMSE | minimum mean square error |
## All the rules
::: rule Free space
$$\lambda=\frac cf\qquad FSPL=32.4+20\log f+20\log d\qquad P_r=P_t+G_t+G_r-FSPL$$
$f$ in **MHz**, $d$ in **km**. In watts it is Friis: $P_r=\dfrac{P_tG_tG_r\lambda^2}{(4\pi d)^2}$, with gains as ratios and $d$ in metres.
:::
::: rule Gain of a horn or a dish
$$A_e=e_a\times\text{width}\times\text{height}\qquad G=\frac{4\pi A_e}{\lambda^2}\qquad G_{dBi}=10\log G$$
Everything in **metres**.
:::
::: rule Log-distance law
$$P_r(d)=P_0-10n\log\frac d{d_0}\qquad d=d_0\,10^{(P_0-P_r)/10n}$$
:::
::: rule Okumura-Hata, 150 to 1500 MHz
$$L=69.55+26.16\log f-13.82\log h_b-a(h_m)+(44.9-6.55\log h_b)\log d$$
:::
::: rule COST 231, 1500 to 2000 MHz (the sheet also uses it for 2100)
$$L=46.3+33.9\log f-13.82\log h_b-a(h_m)+(44.9-6.55\log h_b)\log d+C_M$$
$C_M=0$ in a medium city and a suburb, **3 dB** in the centre of a big city.
:::
::: rule The height term a(hm)
| City | Formula |
|---|---|
| small or medium | $a=(1.11\log f-0.7)h_m-(1.56\log f-0.8)$ |
| large, up to 1500 MHz | $a=8.29(\log1.54h_m)^2-1.1$ |
| large, above 1500 MHz | $a=3.2(\log11.75h_m)^2-4.97$ |
| suburb | $L=L_{urban}-2\left(\log\frac f{28}\right)^2-5.4$ |
| open land | $L=L_{urban}-4.78(\log f)^2+18.33\log f-40.94$ |

Limits: 1 to 20 km, $h_b$ 30 to 200 m, $h_m$ 1 to 10 m.
:::
::: rule n from measurements, when P(d0) = 0 dBm
$$n=-\frac{\sum P_ix_i}{10\sum x_i^2}\qquad x_i=\log\frac{d_i}{d_0}$$
If $P(d_0)$ is not 0, first subtract it from every $P_i$.
:::
::: rule Doppler
$$f_d=\frac v\lambda\cos\theta$$
Towards the tower: the frequency is higher. Away: lower. At 90°: no change.
:::
**Fast changes, to check yourself**

| The distance becomes | Free space | Exponent $n$ |
|---|---|---|
| × 2 | 6 dB less | $3n$ dB less |
| × 10 | 20 dB less | $10n$ dB less |

| Environment | $n$ |
|---|---|
| free space | 2 |
| city | 2.7 to 3.5 |
| city with shadowing | 3 to 5 |
| inside a building, line of sight | 1.6 to 1.8 |
| inside a building, obstructed | 3 to 6 |
| factory, obstructed | 4 to 6 |
## Units that decide the marks
| You have | The formula needs | Do this |
|---|---|---|
| 500 m | km | 0.5 |
| 2.1 GHz | MHz | 2100 |
| 4.6 cm × 3.5 cm | m | 0.046 × 0.035 |
| 1 µW | dBW, dBm | −60 dBW = −30 dBm |
| 10 µW | dBW, dBm | −50 dBW = −20 dBm |
| 1 W, 2 W | dBW | 0, 3.01 |
| −53.4 dBm | W | $10^{-5.34}$ mW = 4.6 nW |
## Questions on free space
::: type 19. Free space: how much power arrives?
**Seen in:** propagation lecture. **Example:** 40 dBm, antenna gain 15 dBi, isotropic receiver, 2100 MHz, 3 km.
1. $20\log2100=66.44$ and $20\log3=9.54$ *Two short numbers first. The 32.4 already holds MHz and km, so use exactly these units.*
2. $FSPL=32.4+66.44+9.54=\mathbf{108.4}$ dB *This is all that the way takes.*
3. $P_r=40+15+0-108.4=\mathbf{-53.4}$ dBm *Like a bank account: start with the power, add the gains, subtract the loss. Isotropic means gain 0 dBi.*
4. $10^{-5.34}$ mW $=\mathbf{4.6}$ nW *Only if the question wants watts.*
:::
::: type 20. One power is known: find the others
**Seen in:** Midterm 2. **Example:** 900 MHz, isotropic antennas, 10 µW at 500 m. Find $P_t$ and the power at 1, 5 and 30 km.
1. $P_r=10\log10^{-5}=\mathbf{-50}$ dBW *All the rules are in dB, so change the known power first.*
2. $FSPL(0.5)=32.4+59.08-6.02=\mathbf{85.46}$ dB *500 m is 0.5 km, and the log of a number below 1 is negative.*
3. $P_t=-50+85.46=\mathbf{35.46}$ dBW *Go backwards: what arrived plus what was lost is what was sent.*
4. 1 km: $-50-20\log\dfrac1{0.5}=\mathbf{-56.02}$ dBW *From a known point you need only the ratio of the distances.*
5. 5 km: $-50-20\log10=\mathbf{-70}$ dBW, 30 km: $-50-20\log60=\mathbf{-85.56}$ dBW *The same line with the ratios 10 and 60.*
:::
::: type 21. Horn or dish: the gain from its size
**Seen in:** Sheet 3.1 and 3.2. **Example:** 1 W at 60 GHz, a horn of 4.6 × 3.5 cm at both ends, 100 m.
1. $\lambda=\dfrac{3\times10^8}{60\times10^9}=\mathbf{0.005}$ m *The gain compares the area with the wavelength.*
2. $A_e=0.046(0.035)=\mathbf{1.61\times10^{-3}}$ m² *In metres, because λ is in metres. No efficiency is given, so take 1.*
3. $G=\dfrac{4\pi(1.61\times10^{-3})}{0.005^2}=809=\mathbf{29.08}$ dBi *This is a ratio, so take 10 log.*
4. $FSPL=32.4+95.56-20=\mathbf{107.96}$ dB *60 GHz is 60 000 MHz and 100 m is 0.1 km.*
5. $P_r=0+2(29.08)-107.96=\mathbf{-49.8}$ dBW *1 W is 0 dBW. The gain counts twice, once at each end.*
:::
## Questions on real environments
::: type 22. Compare exponents, or find the distance
**Seen in:** propagation lecture, Sheet 1.5 and 1.6. **Example:** 1 µW at 1 km. Power at 5 km for $n=2$, 3 and 4? For $n=4$, where is it −100 dBW?
1. $P_0=10\log10^{-6}=\mathbf{-60}$ dBW *One measured point holds the power, the gains and the frequency.*
2. $n=2$: $-60-20\log5=\mathbf{-73.98}$ dBW *Free space is the same law with n = 2.*
3. $n=3$: $-60-30\log5=\mathbf{-80.97}$ dBW *Only the number in front of the log changes: 10n.*
4. $n=4$: $-60-40\log5=\mathbf{-87.96}$ dBW *A larger n is a harder environment, so less power arrives.*
5. Distance: $40\log d=-60-(-100)=40$, so $d=10^{1}=\mathbf{10}$ km *Now the distance is unknown. Put the log alone, then 10 to the power removes it.*
:::
::: type 23. City loss with Hata or COST 231
**Seen in:** lecture example 1.5, Sheet 3.3. **Example:** 1800 MHz, large city, $h_b=40$ m, $h_m=3$ m, $P_t=37.5$ dBW, 2 km.
1. 1800 is above 1500: **COST 231**, and $C_M=3$ dB *The frequency chooses the model, the city chooses $C_M$.*
2. $a=3.2(\log35.25)^2-4.97=\mathbf{2.69}$ dB *Large city above 1500 MHz. 11.75 × 3 = 35.25. Square the log, not the number.*
3. $33.9\log1800=110.35$ and $13.82\log40=22.14$ *Short lines. If one is wrong you keep the marks of the others.*
4. Slope: $44.9-6.55\log40=\mathbf{34.41}$, and $34.41\log2=10.36$ *The slope is 10n, so here n is about 3.4.*
5. $L=46.3+110.35-22.14-2.69+10.36+3=\mathbf{145.2}$ dB *Add the pieces. Look at the signs of $h_b$ and $a$.*
6. $P_r=37.5-145.2=\mathbf{-107.7}$ dBW *The link budget again.*

**Other distances:** only the last term changes. 5 km: −121.4. 10 km: −131.7. 20 km: −142.1 dBW. The slide forgets to add $C_M$, so its values are 3 dB better.
:::
::: type 24. A new system: how much more power?
**Seen in:** Sheet 3.3. **Example:** from 940 MHz at 2 km to 2100 MHz at 4 km, downtown, $h_b=35$, $h_m=1$ m.
1. Same received power, so extra power = $L_{new}-L_{old}$ *The gains and the needed power did not change, so only the loss decides.*
2. Free space: $20\log\dfrac{2100}{940}+20\log\dfrac42=6.98+6.02=\mathbf{13}$ dB *The constants cancel, so use the two ratios.*
3. Old, Okumura-Hata: $L=69.55+77.78-21.34+1.24+10.47=\mathbf{137.7}$ dB *940 is below 1500. $a(h_m)$ is −1.24, and minus minus is plus.*
4. New, COST 231: $L=46.3+112.62-21.34+1.39+20.95+3=\mathbf{162.9}$ dB *2100 is above 1500, and downtown adds 3 dB.*
5. $162.9-137.7=\mathbf{25.2}$ dB *The city needs 12 dB more than free space says.*
:::
::: type 25. A new system: how large is the new cell?
**Seen in:** Sheet 3.4. **Example:** 1800 MHz reaches 2.5 km. Same power at 2100 MHz, $h_b=40$, $h_m=1.5$ m, downtown.
1. Same power at both ends, so $L_{new}(R)=L_{old}(2.5)$ *The edge of the cell is where the loss is the largest allowed.*
2. Free space: $R=\dfrac{1800(2.5)}{2100}=\mathbf{2.14}$ km *The product f × d must stay the same.*
3. COST 231, old: $L=46.3+110.35-22.14-0.09+13.69+3=\mathbf{151.1}$ dB *This is the loss that the system can take.*
4. New at 1 km: $46.3+112.62-22.14-0.10+0+3=\mathbf{139.7}$ dB *At 1 km the log is 0, so the distance term disappears.*
5. $139.7+34.41\log R=151.1$, so $\log R=0.332$ and $R=\mathbf{2.15}$ km *The distance term is the only unknown. Solve it like type 22.*
:::
::: type 26. Find n from measurements
**Seen in:** lecture example 1.6, Sheet 3.5 and 3.6. **Example:** 100, 200, 1000, 2000 m: 0, −25, −35, −39 dBm. Power at 4 km?

| $d_i$ | $P_i$ | $x_i=\log\frac{d_i}{100}$ | $P_ix_i$ | $x_i^2$ |
|---|---|---|---|---|
| 100 | 0 | 0 | 0 | 0 |
| 200 | −25 | 0.301 | −7.53 | 0.0906 |
| 1000 | −35 | 1 | −35 | 1 |
| 2000 | −39 | 1.301 | −50.74 | 1.693 |
| | | **Sum** | **−93.27** | **2.783** |

1. Make the table *The law is a straight line in x, and n is its slope. The points do not lie on one line, so you need the best line.*
2. $n=\dfrac{93.27}{10(2.783)}=\mathbf{3.35}$ *This formula comes from making the sum of the squared errors as small as possible.*
3. 4 km: $P=0-33.5\log40=\mathbf{-53.7}$ dBm *Now it is type 22. 4000 over 100 is 40.*
:::
::: type 27. How far does one tower reach, and how many cells?
**Practice question of this site.** **Example:** 30 dBm, gains 10 dBi, 1800 MHz, free space up to 1 km, then $n=4$. The phone needs −80 dBm. The city has 1000 km².
1. Loss at 1 km: $32.4+65.11+0=\mathbf{97.51}$ dB *Free space up to the reference distance.*
2. $P_0=30+10-97.51=\mathbf{-57.51}$ dBm *This is the starting point of the log-distance law.*
3. $40\log R=-57.51-(-80)=22.49$ *These dB may still be lost before the phone is too weak.*
4. $R=10^{22.49/40}=\mathbf{3.65}$ km *10n is 40. The edge of the cell is where the power is just enough.*
5. $A_{cell}=2.6(3.65)^2=\mathbf{34.6}$ km², $\dfrac{1000}{34.6}=28.9$, so $\mathbf{29}$ cells *Round up to cover the city.*
:::
::: type 28. Doppler shift
**Seen in:** propagation lecture. **Example:** 90 km/h straight towards a 900 MHz tower.
1. $v=\dfrac{90}{3.6}=25$ m/s *The wavelength is in metres, so the speed must be in m/s.*
2. $\lambda=\dfrac{3\times10^8}{900\times10^6}=0.333$ m *You meet one more wave for each wavelength that you drive.*
3. $f_d=\dfrac{25}{0.333}\cos0=\mathbf{75}$ Hz higher *cos 0 = 1. Away from the tower it is 75 Hz lower, and at 90° it is 0.*
:::
## The question backwards
| Given | Asked | Line |
|---|---|---|
| $P_r,\ P_t$, gains, $f$ | distance | $20\log d=P_t+G_t+G_r-P_r-32.4-20\log f$ |
| two powers at two distances | $n$ | $n=\dfrac{P_1-P_2}{10\log(d_2/d_1)}$ |
| needed gain in dBi, $f$ | area of the dish | $A_e=\dfrac{G\lambda^2}{4\pi}$, $G$ as a ratio |
| $f_d$ and $f$ | speed | $v=f_d\lambda$, then × 3.6 |
| new frequency, same power | new radius | free space: $R_2=R_1\dfrac{f_1}{f_2}$ |
## Theory questions and what to write
**Discuss the channel impairments (Quiz 1).** Free space loss: the energy spreads (inverse square law). Large-scale fading: buildings block the path, slow. Small-scale fading: multipath copies add or cancel, very fast.

**Why does a higher frequency lose more?** The wavelength is smaller, so an antenna with the same gain has a smaller area and catches less.

**Why is Hata better than free space?** It was made from measurements in a city, and it uses the heights of the antennas.

**Derive the n formula.** Error at each point: $P_i+10nx_i$. Add the squares, take the derivative by $n$, and make it zero: $\sum2(P_i+10nx_i)10x_i=0$. Solve for $n$.
## Check before you hand it in
::: watch Marks people lose
- Metres in the FSPL, or GHz in place of MHz.
- cm² not changed to m²: divide by 10 000.
- The gain of the second antenna forgotten.
- $a(h_m)$ taken with the wrong sign, or $C_M=3$ dB forgotten downtown.
- $(\log x)^2$ and $\log x^2$ are not the same.
- dBm and dBW mixed in one line.
:::
=== sum3 | rules | Chapter 3 summary | Everything in Chapter 3 on one sheet | Chapter 3, Sheet 4, Quiz 2 (2 and 3)
GSM questions are made of a few fixed numbers. Learn the numbers, then every calculation is two or three lines.
## Chapter 3 explained
**How GSM shares the air.** The band is cut into carriers of **200 kHz** (FDMA). Each carrier is cut in time into **8 slots** (TDMA). One user has one slot on one carrier, so one carrier serves 8 users. Up and down use two bands (FDD).

| | P-GSM 900 | E-GSM 900 | DCS 1800 | PCS 1900 |
|---|---|---|---|---|
| Uplink, MHz | 890 to 915 | 880 to 915 | 1710 to 1785 | 1850 to 1910 |
| Downlink, MHz | 935 to 960 | 925 to 960 | 1805 to 1880 | 1930 to 1990 |
| Bandwidth, MHz | 25 | 35 | 75 | 60 |
| Duplex distance, MHz | 45 | 45 | 95 | 80 |
| Carriers | **124** | 174 | 374 | 299 |

**Why 124 and not 125?** One carrier stays empty as a guard to the neighbour systems. **Why GMSK?** The amplitude is constant, so the amplifier works at full efficiency and saves the battery.

!fig burst | The normal burst: 156.25 bits in 577 µs.

| Part of the burst | Bits | Job |
|---|---|---|
| Data | 2 × 57 | encrypted speech or data |
| Training sequence | 26 | known bits: the receiver learns the channel and removes multipath |
| Stealing flag | 2 × 1 | says if this half was taken for an urgent message |
| Tail | 2 × 3 | zeros at the start and at the end |
| Guard period | 8.25 | about 30 µs of silence, so two phones do not overlap |

**Timing advance:** a far phone must send earlier, so its burst arrives in its own slot.

| From your voice to the air | Rate after it |
|---|---|
| 1. Speech encoder | 13 kb/s |
| 2. Channel encoder (protection) | 22.8 kb/s |
| 3. Interleaver (spreads neighbour bits), 4. Ciphering | 22.8 kb/s |
| 5. Burst assembly | 33.85 kb/s |
| 6. Modulator, 8 users on one carrier | 270.83 kb/s |

**The network.** Learn the path first: MS → BTS → BSC → MSC → GMSC → PSTN. Then hang the databases on the MSC.

!fig gsm | RSS, NSS and OSS. Um is the air, Abis joins BTS and BSC, A joins BSC and MSC.

| Block | Job |
|---|---|
| **MS** = ME + SIM | the phone. The device has the IMEI, the SIM has the IMSI |
| **BTS** | radio of one cell: coding, ciphering, burst, modulation, power, timing advance |
| **BSC** | manages many BTSs: channels, power, handover between its cells |
| **TRAU** | changes speech between 64 and 13 kb/s |
| **MSC** | switching, routing, paging, handover between BSCs, billing |
| **GMSC** | the gate to other networks |
| **HLR** | permanent file of every subscriber, one per network |
| **VLR** | temporary copy for the phones in this area, one per MSC |
| **AuC** | secret key Ki, algorithms A3 and A8 |
| **EIR** | IMEI lists: white (valid), grey (watched), black (stolen) |
| **OMC** | faults, settings, software, statistics |

**Security.** The network sends RAND. The SIM and the AuC both calculate SRES from RAND and Ki with A3. If the two are equal, you are real. A8 makes the key Kc, and A5 encrypts the call. Ki never goes over the air. RAND, SRES and Kc are the **triplet**. The TMSI hides your IMSI.

!fig areas | From large to small: country, PLMN (operator), MSC/VLR area, location area, cell.

**Location update:** you enter a new location area, and the phone reports it. **Paging:** a call comes, and all cells of your location area call you. Large areas mean more paging, small areas mean more updates.

!fig gsmch | The logical channels. A physical channel is one slot on one carrier. A logical channel is what it carries.

| Channel | Direction | Job |
|---|---|---|
| **TCH** | both | speech. Full rate 22.8 kb/s (13 net), half rate 11.4 (6.5 net) |
| **FCCH, SCH, BCCH** | down | frequency, time, information about the cell |
| **PCH** | down | the network looks for a phone |
| **RACH** | **up** | the phone asks for a channel. Two phones can collide |
| **AGCH** | down | the answer: take this channel |
| **SDCCH** | both | before the call: authentication, SMS, location update |
| **SACCH** | both | during the call: slow reports, power, timing |
| **FACCH** | both | urgent: handover. It steals slots from the TCH |

**A call in order:** FCCH → SCH → BCCH → RACH → AGCH → SDCCH → TCH with SACCH → FACCH if you move.

**Landline to mobile:** PSTN → GMSC. The GMSC asks the HLR, the HLR asks the VLR, and the VLR gives a roaming number (MSRN). The GMSC sends the call to the right MSC. The MSC pages the location area. The phone answers on RACH, gets a channel on AGCH, and is checked on SDCCH. It rings, gets a TCH, and you talk.

**Mobile to mobile:** the same, but MSC-A asks the HLR. **Mobile to landline:** no search is needed, because a landline does not move.

| Faster data | How | Added to the network |
|---|---|---|
| **HSCSD** | several slots, circuit switched | software |
| **GPRS** | packets, slots only when there is data | SGSN, GGSN |
| **EDGE** | 8-PSK, 3 bits per symbol | new radio hardware |
## Symbols and their names
| Symbol | Name | Value or unit |
|---|---|---|
| $R$ | bit rate of one carrier | 270.833 kb/s |
| slot | time of one burst | 0.577 ms (exact 0.5769) |
| frame | 8 slots | 4.615 ms, 1250 bits |
| multiframe | 26 frames | 120 ms |
| $n$ | number of the carrier, 1 to 124 | none |
| $f_{up},\ f_{down}$ | uplink and downlink frequency | MHz |
| $N$ | cluster size | cells |
| $S$ | carriers of the operator | carriers |

| Identity | Full name | Build it from |
|---|---|---|
| **IMSI** | international mobile subscriber identity (SIM) | MCC + MNC + MSIN, 3 + 2 + 10 digits |
| **MSISDN** | the number people dial | CC + NDC + SN |
| **LAI** | location area identity | MCC + MNC + LAC |
| **CGI** | cell global identity | LAI + CI |
| **IMEI** | serial number of the device | TAC + SN + CD, 8 + 6 + 1 digits |
| **TMSI** | temporary identity, sent over the air | given by the VLR |
| **MSRN** | roaming number, routes one call | given by the VLR |

| Part | Name | Egypt |
|---|---|---|
| MCC | mobile country code | 602 (Germany 262) |
| MNC | mobile network code | Orange 01, Vodafone 02, Etisalat 03 |
| CC | country code for telephone calls | 20 (Germany 49) |
| NDC | national destination code | Orange 12, Vodafone 10, Etisalat 11 |
| MSIN, SN | subscriber number | |
| LAC, CI | location area code, cell identity | |
| TAC, CD | type code of the phone, check digit | |

| Short | Full name |
|---|---|
| BTS, BSC | base transceiver station, base station controller |
| MSC, GMSC | mobile switching centre, gateway MSC |
| HLR, VLR | home location register, visitor location register |
| AuC, EIR, OMC | authentication centre, equipment identity register, operation and maintenance centre |
| RSS, BSS, NSS, OSS | radio, base station, network and switching, operation subsystem |
| GMSK | Gaussian minimum shift keying |
| HSCSD, GPRS, EDGE | high-speed circuit-switched data, general packet radio service, enhanced data rates for GSM evolution |
| SGSN, GGSN | serving and gateway GPRS support node |
## All the rules
::: rule Timing
$$R=\frac{156.25\text{ bits}}{0.5769\text{ ms}}=270.833\text{ kb/s}\qquad\text{one user}=\frac{270.833}8=33.85\text{ kb/s}$$
Frame = 8 slots = 1250 bits = 4.615 ms. Multiframe = 26 frames = 120 ms.
:::
::: rule Carriers
$$\text{carriers}=\frac{\text{band}}{200\text{ kHz}}-1\qquad f_{up}=890+0.2n\qquad f_{down}=f_{up}+45$$
:::
::: rule Users and sites
$$K=\frac{\text{carriers}}N\ \text{(round down)}\qquad\text{users per cell}=K\times\text{slots}$$
$$\text{cells}=\frac{\text{customers}}{\text{users per cell}}\ \text{(round up)}\qquad\text{sites}=\frac{\text{cells}}3\text{ with 3 sectors}$$
7 slots if one slot is for control, otherwise 8.
:::
::: rule Data rate
$$\text{rate}=\text{number of slots}\times\text{rate of one slot}$$
| System | kb/s in one slot | 8 slots |
|---|---|---|
| HSCSD | 14.4 | 115.2 |
| GPRS CS-1, 2, 3, 4 | 9.05, 13.4, 15.6, 21.4 | 171.2 |
| EDGE MCS-1 to 4 (GMSK) | 8.4, 11.2, 14.8, 17.6 | |
| EDGE MCS-5 to 9 (8-PSK) | 22.4, 29.6, 44.8, 54.4, 59.2 | 473.6 |

CS-1 has the most protection (bad channel), CS-4 has none (good channel).
:::
| Class of the phone | GSM 900 | GSM 1800 and 1900 |
|---|---|---|
| 1 | 2 W (33 dBm) | 1 W (30 dBm) |
| 2 | 0.8 W (29 dBm) | 0.25 W (24 dBm) |
| 3 | 0.25 W (24 dBm) | |
| 4 | 0.13 W (21 dBm) | |
## Questions on GSM
::: type 29. Bit rate and frame
**Seen in:** Sheet 4, question 1. **Example:** 148 bits, 8.25 guard bits, slot 577 µs.
1. $148+8.25=\mathbf{156.25}$ bits *The guard time belongs to the slot, so count it as bits too.*
2. $R=\dfrac{156.25}{0.5769}=\mathbf{270.83}$ kb/s *Bits over time. Bits over milliseconds gives kb/s.*
3. Frame: $156.25(8)=\mathbf{1250}$ bits *Eight users take turns in one frame.*
4. $0.5769(8)=\mathbf{4.615}$ ms *Eight slots long.*
5. One user: $\dfrac{270.83}8=\mathbf{33.85}$ kb/s *He has one slot of eight.*
:::
::: type 30. Carriers, frequencies and users of a network
**Seen in:** Chapter 2 example 1.1. **Example:** GSM 900, 25 MHz, N = 7, 2000 clusters. Also the frequencies of carrier 50.
1. $\dfrac{25}{0.2}-1=\mathbf{124}$ carriers *200 kHz is 0.2 MHz. One carrier is the guard. If the question does not speak of a guard, as in Sheet 4, use 125.*
2. Cell: $\dfrac{124}7=17.7$, so $\mathbf{17}$ *The cells of a cluster share the carriers. Round down.*
3. $17(8)=\mathbf{136}$ users per cell, $136(7)=\mathbf{952}$ per cluster *8 slots, then N cells.*
4. $952(2000)=\mathbf{1\,904\,000}$ users *Every cluster uses all the carriers again.*
5. Carrier 50: $f_{up}=890+0.2(50)=\mathbf{900}$ MHz, $f_{down}=900+45=\mathbf{945}$ MHz *Each carrier is 0.2 MHz further, and the pair is 45 MHz above.*
:::
::: type 31. Build the identities
**Seen in:** Sheet 4, question 2. **Example:** Vodafone Egypt, MSIN 1234567890, subscriber number 12345678, LAC 25, cell 7.
1. IMSI = 602 02 1234567890 = **602021234567890** *For the network, so it begins with MCC and MNC.*
2. MSISDN = 20 10 12345678 = **201012345678** *For dialling, so it begins with CC and NDC.*
3. LAI = 602 02 25 = **6020225** *A place of the network, so MCC and MNC again.*
4. CGI = **6020225 7** *The cell is inside the location area, so add the cell number.*
:::
::: type 32. Customers of one operator
**Seen in:** Chapter 3 example 3.3. **Example:** two operators share 25 MHz, 200 kHz, N = 7, 3 sectors, 7 traffic channels per carrier, 1000 sites.
1. $\dfrac{25}2=12.5$ MHz *Each operator has his own half.*
2. $\dfrac{12.5}{0.2}=62.5$, the slide takes $\mathbf{63}$ *How many carriers fit. With 62 the next step gives 8.86. The slide takes 63 so that it divides by 7.*
3. Site: $\dfrac{63}7=\mathbf9$, sector: $\dfrac93=\mathbf3$ carriers *First the cluster, then the three sectors of the site.*
4. Sector: $3(7)=\mathbf{21}$ users, site: $21(3)=\mathbf{63}$ *One slot of eight is for control, so 7 carry calls.*
5. $63(1000)=\mathbf{63\,000}$ users *All sites together, at one time.*
:::
::: type 33. How many sites for a country?
**Seen in:** Sheet 4, question 3. **Example:** 10 million customers, 10 MHz, 14 dB, $n=3.5$, 8 users per carrier, 3 sectors.
1. $r=10^{1.4}=25.1$, $(3N)^{1.75}=6(25.1)=150.7$ *N is not given, so the interference gives it. This is type 6.*
2. $3N=150.7^{1/1.75}=17.57$, $N\ge5.86$, so $\mathbf{N=7}$ *The next valid size.*
3. $\dfrac{10}{0.2}=50$, $\dfrac{50}7=7.1$, so $\mathbf7$ carriers per cell *Round down.*
4. $7(8)=\mathbf{56}$ users per cell *Users = carriers × slots.*
5. $\dfrac{10^7}{56}=\mathbf{178\,572}$ cells *Round up: every customer needs a place.*
6. $\dfrac{178\,572}3=\mathbf{59\,524}$ sites *Three sectors are three cells on one tower.*
:::
::: type 34. Data rate with several slots
**Seen in:** Chapter 3, evolution. **Example:** (a) GPRS, 4 slots of CS-3 (b) EDGE, 5 slots of MCS-9 (c) HSCSD, 3 slots.
1. (a) $4(15.6)=\mathbf{62.4}$ kb/s *Each slot carries its own rate, so multiply.*
2. (b) $5(59.2)=\mathbf{296}$ kb/s *8-PSK carries 3 bits per symbol, so one slot is much faster.*
3. (c) $3(14.4)=\mathbf{43.2}$ kb/s *HSCSD keeps the slots for you all the time.*
:::
## Theory questions and what to write
**Draw the GSM architecture (Quiz 2).** MS, BTS, BSC with Um and Abis. MSC with A. GMSC and PSTN. HLR, VLR, AuC, EIR at the MSC. OMC below. Write RSS, NSS, OSS above.

**Describe the logical channels (Quiz 2).** TCH carries speech. BCH (FCCH, SCH, BCCH) goes down to all phones. CCCH (PCH, RACH, AGCH) starts a contact. DCCH (SDCCH, SACCH, FACCH) is for one phone.

**HLR or VLR?** HLR: one per network, permanent. VLR: one per MSC area, a temporary copy, deleted when you leave.

**Why interleaving?** If one burst is lost, each word loses only a few bits, and the code repairs them.

**Why IMSI and MSISDN?** You can change the SIM and keep your phone number. Only the link in the HLR changes.

**Why a BSC?** Handovers between its own cells do not disturb the MSC.
## Check before you hand it in
::: watch Marks people lose
- 148 bits used without the 8.25 guard bits.
- MCC (602) and CC (20) mixed.
- Carriers per cell rounded up, or cells rounded down.
- 8 slots used when the question says 7 traffic channels.
- A drawing without the names Um, Abis and A.
:::
=== sum4 | rules | Chapter 4 summary | Everything in Chapter 4 on one sheet | Chapter 4, Sheet 5, Quiz 2 (4)
The chapter with the most calculation types. Three ideas carry all of them: **SF = 3840 ÷ rate**, **multiply by the code and add**, and **take the smaller limit**.
## Chapter 4 explained
**Why 3G.** A GSM channel of 200 kHz is too narrow for fast Internet. UMTS uses a wide channel of **5 MHz** that all users share at the same time. Each user has a **code** (WCDMA).

| | UMTS |
|---|---|
| Uplink, downlink | 1920 to 1980, 2110 to 2170 MHz, duplex distance 190 MHz |
| Channel | 5 MHz |
| Chip rate | **3.84 Mcps** = 3840 kcps |
| Frame | 10 ms = 15 slots = 38 400 chips. One slot = 2560 chips |
| Spreading factor | 4 to 256 up, 4 to 512 down |
| Modulation | QPSK down (2 bits), BPSK up (1 bit) |
| Speed | 2 Mb/s indoors, 384 kb/s in a car |
| Security | 128 bits, mutual: the phone checks the network too |

**Spreading.** Each bit is multiplied by a fast row of +1 and −1, the code. One piece of it is a **chip**. The signal becomes wide and weak. The receiver multiplies by the same code again, the code disappears and the bit is left. Other users stay spread, like noise.

!fig dsss | Multiply by the code: narrow and tall becomes wide and low. Multiply again: back to narrow.

**Orthogonal codes:** multiply two codes chip by chip and add. If you get 0, they do not disturb each other. They must start together.

!fig ovsf | The OVSF tree. From C you make (C, C) and (C, −C). If a code is used, nothing above or below it can be used.

**Two codes, one after the other**

| | Channelization (OVSF) | Scrambling |
|---|---|---|
| Changes the bandwidth? | **yes**, it spreads | **no** |
| Downlink | separates **users in one cell** | separates **cells** |
| Uplink | separates **services of one user** | separates **users** |
| Length | the SF | 38 400 chips |
| How many | as many as the SF | 512 primary down, $2^{24}$ up |

**In a handoff:** downlink, the cell is new, so its **scrambling code changes**, and you get free channelization codes there. Uplink, the phone is the same source, so **nothing changes**.

**Capacity.** There is no last channel. Each new user is noise for the others. The cell is full when the noise is too high (**soft capacity**) or when the codes are used up. More users fit with a lower $E_b/I_0$, a slower service, silence in the speech, sectors and good power control. **Cell breathing:** many users, more noise, so the cell gets smaller.

**Reuse factor 1:** cells are separated by codes, so every cell uses the same 5 MHz.

!fig umts | UE, UTRAN and core. Uu is the air, Iub joins Node B and RNC, Iur joins two RNCs, Iu goes to the core.

| Block | Job |
|---|---|
| **UE** = ME + USIM | the phone |
| **Node B** | sends and receives, spreading, **inner loop** power control |
| **RNC** | admission, channels, handover, ciphering, **outer loop** power control |
| **MSC, GMSC** | calls |
| **SGSN, GGSN** | data |

**Iur is new:** in a soft handover a phone can be connected to two Node Bs under two RNCs. Softer handover: two sectors of one Node B.

!fig pc | Outer loop sets the target, inner loop follows it, open loop starts it.

| Power control | Who | How often |
|---|---|---|
| **Open loop** | the phone alone, from the pilot | only at the start |
| **Inner loop** | Node B compares the SIR and sends TPC bits | **1500 times per second** |
| **Outer loop** | RNC looks at the block errors (BLER) and moves the SIR target | every 10 ms or more |

Uplink: near-far effect, capacity, battery. Downlink: less interference to other cells.

| Layer | Question | Names |
|---|---|---|
| **Logical** | what is it? | DTCH, CTCH (traffic), BCCH, PCCH, DCCH, CCCH (control) |
| **Transport** | how is it sent? | DCH (one user), DSCH (shared), BCH, PCH, FACH down. **RACH, CPCH up** |
| **Physical** | where is it? | a frequency and a code |

**HSDPA.** Before, the speed was fixed and the **power** followed the channel. HSDPA keeps the power and changes the **speed**. Six ideas: adaptive modulation and coding, fast scheduling in the Node B, H-ARQ (a wrong packet is kept and joined with the second copy), TTI of **2 ms**, up to **15 shared codes of SF 16**, and a new layer MAC-hs in the Node B.

| Scheduler | Gives the channel to | Result |
|---|---|---|
| Round Robin | each in turn | fair, slow |
| Max SIR | the best channel | fast, not fair |
| Proportional Fair | the best against its own average | both, the usual choice |

| Release | Name | Speed |
|---|---|---|
| R99, R4 | UMTS, 3G | 2 Mb/s |
| R5 | HSDPA, 3.5G | 14.4 Mb/s down |
| R6 | HSUPA, 3.75G | 5.76 Mb/s up |
| R7 | HSPA+ with 64-QAM and MIMO | 21 to 28 down, 12 up |
| R8 | two carriers | 42 Mb/s |
## Symbols and their names
| Symbol | Name | Unit |
|---|---|---|
| $R_{chip}$ | chip rate, always 3840 | kcps |
| $R_b$ | bit rate of the user | kb/s |
| $SF$ | spreading factor, chips in one bit | none |
| $G_p$ | processing gain, the same number as SF | ratio or dB |
| $P_s$ | power of one user at the receiver | W |
| $N$ (noise) | noise power | W |
| $S/N$, SNR | signal to noise ratio | ratio or dB |
| $E_b/I_0$ | quality that the service needs | ratio or dB |
| $rif$ | interference from other cells, 0 for one cell | none |
| $N$ (users) | users of the cell | users |
| $R_{code}$ | rate of one code, the Walsh rate | kb/s |
| $N_{Walsh}$ | number of codes | codes |
| $C_{SF,k}$ | code of length SF, number $k$ from 0 to SF − 1 | none |
| $b$ | bits per symbol: QPSK 2, 16-QAM 4, 64-QAM 6 | bits |
| $r$ | code rate, the part that is real data | none |
| $n_c$ | number of HSDPA codes, 1 to 15 | codes |

| Short | Full name |
|---|---|
| UMTS, WCDMA | universal mobile telecommunications system, wideband CDMA |
| OVSF | orthogonal variable spreading factor |
| RNC, UTRAN | radio network controller, UMTS terrestrial radio access network |
| SIR, BLER, TPC | signal to interference ratio, block error rate, transmit power control |
| HSDPA, HSUPA | high-speed downlink and uplink packet access |
| AMC, CQI | adaptive modulation and coding, channel quality indicator |
| H-ARQ, TTI | hybrid automatic repeat request, transmission time interval |
| UARFCN | channel number, $5f$ with $f$ in MHz |
## All the rules
::: rule Spreading
$$SF=G_p=\frac{3840}{R_b}\qquad\left(\frac SN\right)_{out}=\left(\frac SN\right)_{in}G_p\qquad\text{in dB: add }10\log G_p$$
$R_b$ in kb/s. A fast user has a **small** SF.
:::
::: rule Send and receive
Row of a user = bit × code. Signal in the air = add the **columns**. Receiver = signal × code, add, divide by the code length. Positive: +1. Negative: −1. Zero: nobody uses this code.
:::
::: rule The code tree
$$C\to(C,\ C)\text{ and }(C,\ -C)\qquad\text{share of a user}=\frac1{SF}$$
$$\text{codes left}=\left(1-\sum\frac1{SF}\right)SF_{voice}$$
Children of $C_{SF,k}$: $C_{2SF,2k}$ and $C_{2SF,2k+1}$. Parent: halve $k$ and drop the remainder.
:::
::: rule Users of a cell
$$N=\frac{G_p}{(E_b/I_0)(1+rif)}+1\qquad N_{Walsh}=\frac{3840}{R_{code}}\qquad\text{answer}=\text{the smaller one}$$
$E_b/I_0$ as a **ratio**. Round **down**.
:::
::: rule HSDPA
$$R=\frac{3.84\times b\times r\times n_c}{16}\ \text{Mb/s}$$
:::
| Rate, kb/s | 960 | 480 | 240 | 120 | 60 | 30 | 15 |
|---|---|---|---|---|---|---|---|
| SF | 4 | 8 | 16 | 32 | 64 | 128 | 256 |

**The four codes of SF 4**

| | Code |
|---|---|
| $C_{4,0}$ | $(1,1,1,1)$ |
| $C_{4,1}$ | $(1,1,-1,-1)$ |
| $C_{4,2}$ | $(1,-1,1,-1)$ |
| $C_{4,3}$ | $(1,-1,-1,1)$ |

**The eight codes of SF 8**

| | Code | | Code |
|---|---|---|---|
| $C_{8,0}$ | $(1,1,1,1,1,1,1,1)$ | $C_{8,4}$ | $(1,-1,1,-1,1,-1,1,-1)$ |
| $C_{8,1}$ | $(1,1,1,1,-1,-1,-1,-1)$ | $C_{8,5}$ | $(1,-1,1,-1,-1,1,-1,1)$ |
| $C_{8,2}$ | $(1,1,-1,-1,1,1,-1,-1)$ | $C_{8,6}$ | $(1,-1,-1,1,1,-1,-1,1)$ |
| $C_{8,3}$ | $(1,1,-1,-1,-1,-1,1,1)$ | $C_{8,7}$ | $(1,-1,-1,1,-1,1,1,-1)$ |

| HSDPA, Mb/s | 1 code | 5 | 10 | 15 |
|---|---|---|---|---|
| QPSK, rate ½ | 0.24 | 1.2 | 2.4 | 3.6 |
| QPSK, rate ¾ | 0.36 | 1.8 | 3.6 | 5.4 |
| 16-QAM, rate ½ | 0.48 | 2.4 | 4.8 | 7.2 |
| 16-QAM, rate ¾ | 0.72 | 3.6 | 7.2 | 10.8 |
| 16-QAM, rate 1 | 0.96 | 4.8 | 9.6 | 14.4 |

| $E_b/I_0$ in dB | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| ratio | 3.16 | 3.98 | 5.01 | 6.31 | 7.94 | 10 |
## Questions on codes
::: type 35. Build the signal and get the bits back
**Seen in:** Sheet 5 (4.1, 4.2), the figures of the lecture. **Example:** $C_1=(1,1,1,1)$ sends −1, $C_2=(1,-1,1,-1)$ sends +1, $C_3=(1,1,-1,-1)$ sends +1. Bit of user 3? Is $C_4=(1,-1,-1,1)$ used?
1. User 1: $(-1,-1,-1,-1)$ *Bit times code. A bit of −1 changes every sign.*
2. User 2: $(1,-1,1,-1)$. User 3: $(1,1,-1,-1)$ *A bit of +1 leaves the code as it is.*
3. Add the columns: $-1+1+1=1$, $-1-1+1=-1$, $-1+1-1=-1$, $-1-1-1=-3$. In the air: $\mathbf{(1,-1,-1,-3)}$ *All users send at the same time, so the chips add in the air. Add down, not across.*
4. × $C_3$: $1-1+1+3=4$, $\dfrac44=\mathbf{+1}$ *Your own chips become equal and add up. The others cancel, because the codes are orthogonal.*
5. × $C_4$: $1+1+1-3=\mathbf0$ *Zero means that nobody sends with this code. It does not mean bit 0.*
:::
::: type 36. Two mobiles with different spreading factors
**Seen in:** Sheet 5 (4.3, 4.4). **Example:** MS1 sends +1 with $C_{8,7}$. MS2 sends +1, −1 with $C_{4,2}$.
1. SF: **8** and **4** *The first number of the code name is the SF.*
2. MS1: $(1,-1,-1,1,-1,1,1,-1)$ *One bit fills 8 chips.*
3. MS2: $(1,-1,1,-1,\ -1,1,-1,1)$ *All users have the same chip rate, so in 8 chips MS2 sends two bits.*
4. Sum: $\mathbf{(2,-2,0,0,-2,2,0,0)}$ *Add chip by chip.*
5. MS2, chips 1 to 4 × $C_{4,2}$: $2+2+0+0=4$, $\dfrac44=\mathbf{+1}$ *Each receiver adds over its own code length, here 4.*
6. Chips 5 to 8: $-2-2+0+0=-4$, $\dfrac{-4}4=\mathbf{-1}$ *The next four chips are the next bit.*
:::
::: type 37. How many codes are left?
**Seen in:** Sheet 5 (4.5, 4.6). **Example:** data users of 960, 240, 240 and 120 kb/s. Voice needs 30 kb/s.
1. SF: $\dfrac{3840}{960}=4$, 16, 16, 32 *The rate gives the place in the tree.*
2. Used: $\dfrac14+\dfrac2{16}+\dfrac1{32}=\dfrac{13}{32}$ *A code of SF 4 blocks a quarter of the tree, SF 16 one sixteenth.*
3. Voice: $\dfrac{3840}{30}=\mathbf{128}$ *The rest is cut into pieces of this size.*
4. $\left(1-\dfrac{13}{32}\right)128=\mathbf{76}$ codes *Free part times all codes of this length.*

**If 3840 ÷ rate is not a power of 2** (voice 50 kb/s gives 76.8): take the next **lower** SF, 64, because a larger SF would be too slow.
:::
::: type 38. Which codes before and after the handoff?
**Seen in:** Sheet 5 (4.11, 4.12). **Example:** downlink to MS2: 960, 480 and 240 kb/s. In NB1 (SC1) the codes $C_{8,0},C_{8,2},C_{8,6}$ are used.
1. SF: $\mathbf4$, $\mathbf8$, $\mathbf{16}$ *3840 over each rate.*
2. Downlink scrambling code: **SC1** *In the downlink the source is the cell.*
3. Parents of the used codes: $C_{4,0}$, $C_{4,1}$, $C_{4,3}$ are blocked. Free: $\mathbf{C_{4,2}}$ *Halve the number: 0 → 0, 2 → 1, 6 → 3. A parent of a used code cannot be used.*
4. Then $\mathbf{C_{8,1}}$ for SF 8, and $\mathbf{C_{16,6}}$ for SF 16 *$C_{8,1}$ is free. $C_{16,6}$ is a child of $C_{8,3}$, which is free too.*
5. Uplink: a new scrambling code of the phone, and any codes of its empty tree *In the uplink the source is the phone.*
6. After the handoff: downlink gets the scrambling code of NB2 and free codes there. Uplink: **no change** *Ask only: who is the source? The cell changed, the phone did not.*
:::
## Questions on quality and capacity
::: type 39. Processing gain and SNR
**Seen in:** Sheet 5 (4.7, 4.8), lecture examples 4.2 and 4.3. **Example:** 4.8 kb/s, signal 25 mW, noise 2 W.
1. $G_p=\dfrac{3840}{4.8}=\mathbf{800}$, $10\log800=\mathbf{29.03}$ dB *How many chips carry one bit. The receiver adds them all.*
2. In: $\dfrac{0.025}2=0.0125$, $10\log0.0125=\mathbf{-19.03}$ dB *Both powers in watts. The signal is hidden under the noise.*
3. Out: $-19.03+29.03=\mathbf{10}$ dB *In dB the gain is added. As ratios: 0.0125 × 800 = 10.*
:::
::: type 40. Users of a WCDMA cell
**Seen in:** Quiz 2 question 4, Sheet 5 (4.9, 4.10), lecture examples 4.1 and 4.5. **Example:** 7.5 kb/s, Walsh rate 30 kb/s. (a) 10 dB, rif 0.6 (b) 5 dB, rif 0.2.
1. $G_p=\dfrac{3840}{7.5}=\mathbf{512}$ *From the **bit** rate.*
2. $N_{Walsh}=\dfrac{3840}{30}=\mathbf{128}$ *From the **code** rate. This is the second limit.*
3. (a) $10\text{ dB}=10$: $N=\dfrac{512}{10(1.6)}+1=\mathbf{33}$ *The needed quality must be a ratio. Other cells add 60% more noise, so 1.6. The +1 is the user himself.*
4. (b) $5\text{ dB}=3.16$: $N=\dfrac{512}{3.16(1.2)}+1=135.9$ *Less quality needed and less noise, so more users.*
5. $135.9>128$, so $\mathbf{128}$ users *Every user needs a code. Take the smaller limit, and write which one it is.*
:::
::: type 41. The user formula turned around
**Seen in:** lecture example 4.4. **Example:** 10 dB, 3.84 kb/s, 101 users in one cell. Find the chip rate.
1. $N-1=\dfrac{G_p}{E_b/I_0}$ *Move the +1 first, then the unknown stands alone.*
2. $G_p=(101-1)(10)=\mathbf{1000}$ *10 dB is the ratio 10.*
3. $R_{chip}=1000(3.84)=3840$ kcps $=\mathbf{3.84}$ Mcps *The gain is chip rate over bit rate.*
:::
## Questions on HSPA
::: type 42. HSDPA throughput
**Seen in:** Sheet 5 (4.13). **Example:** 16-QAM, rate ¾. A user gets 11, 8, 5, 10, 11, 2, 0, 0 codes in eight intervals.
1. One code: $\dfrac{3.84(4)(0.75)}{16}=\mathbf{0.72}$ Mb/s *SF 16 gives 3.84/16 million symbols per second. 4 bits each, and ¾ of them are data.*
2. Average: $\dfrac{11+8+5+10+11+2+0+0}8=\dfrac{47}8=\mathbf{5.875}$ codes *Divide by all eight intervals, the empty ones too.*
3. $5.875(0.72)=\mathbf{4.23}$ Mb/s *The rate grows with the number of codes.*
4. Check: all users together use at most 15 codes, $15(0.72)=10.8$ Mb/s *If your sum is larger, something is wrong.*
:::
::: type 43. HSUPA channel rates
**Seen in:** Sheet 5 (4.14). **Example:** one code of SF 4, 2 × SF 4, 2 × SF 2, and both together.
1. SF 4: $\dfrac{3840}4=\mathbf{960}$ kb/s *The same rule backwards: rate = 3840 over SF.*
2. 2 × SF 4: $2(0.96)=\mathbf{1.92}$ Mb/s *Two codes carry twice as much.*
3. 2 × SF 2: $2(1.92)=\mathbf{3.84}$ Mb/s *Half the SF is double the rate.*
4. Together: $1.92+3.84=\mathbf{5.76}$ Mb/s *This is the top speed of HSUPA.*
:::
## The question backwards
| Given | Asked | Line |
|---|---|---|
| $G_p$ = 26.02 dB, 9.6 kb/s | chip rate | $10^{2.602}(9.6)=3840$ kcps |
| SNR out 6 dB, $G_p$ 400 | SNR in | $6-26.02=-20.02$ dB |
| 50 users, $G_p$ 256, one cell | $E_b/I_0$ | $\dfrac{256}{49}=5.22=7.2$ dB |
| 33 users, $G_p$ 512, 10 dB | rif | $\dfrac{512}{32(10)}-1=0.6$ |
| 7.2 Mb/s, 10 codes, 16-QAM | code rate | $\dfrac{7.2(16)}{3.84(4)(10)}=0.75$ |
## Theory questions and what to write
**Derive the user formula.** One cell, equal powers $P_s$. Interference: $I=(N-1)P_s$. Density: $I_0=I/R_{chip}$. Energy of a bit: $E_b=P_s/R_b$. Divide: $\dfrac{E_b}{I_0}=\dfrac{G_p}{N-1}$. Other cells multiply the interference by $(1+rif)$.

**Why two codes?** OVSF codes are few and must start together. A scrambling code for each source lets every cell and every phone use the whole tree again.

**What is soft capacity?** No fixed number of channels. Each new user makes the noise a little higher.

**Why power control?** All users share one frequency, and a phone that is too loud hides the others.

**What does voice activity do?** A silent user makes no interference, so the capacity increases.

**Release 99 or HSDPA?** R99: fixed rate, the power follows the channel. HSDPA: constant power, the rate follows the channel (16-QAM near, QPSK far).
## Check before you hand it in
::: watch Marks people lose
- $E_b/I_0$ left in dB in the user formula.
- The code limit not checked.
- Rows added in place of columns.
- mW divided by W.
- The parent or the child of a used code given to another user.
- The average of the codes taken only over the intervals that are not zero.
:::
=== sum5 | rules | Chapter 5 summary | Everything in Chapter 5 on one sheet | Chapter 5 and its older version
LTE has two kinds of calculation: **count the tiles** (blocks, guard band, Mb/s) and **the IFFT by hand**.
## Chapter 5 explained
**Why 4G.** Everything is an IP packet, even speech. The network is flat and fast. LTE is Release 8, LTE-Advanced is Release 10.

| Target of LTE | Value |
|---|---|
| Peak speed in 20 MHz | 300 Mb/s down, 75 Mb/s up |
| Delay | below 5 ms |
| Bandwidth | 1.4, 3, 5, 10, 15, 20 MHz |
| Access | **OFDMA** down, **SC-FDMA** up |
| Antennas | MIMO up to 4×4 |
| Duplex | FDD and TDD |

**Why SC-FDMA in the uplink?** OFDMA has high power peaks (PAPR), and they need a large amplifier. SC-FDMA has lower peaks, so the battery of the phone lives longer.

!fig lte | Only two parts: E-UTRAN (the eNBs) and the EPC. Data goes eNB, S-GW, P-GW. Control goes eNB, MME, HSS.

| Block | Job |
|---|---|
| **eNB** | all the radio work: resources, handover, ciphering. It took over the job of the RNC |
| **MME** | control only: authentication, connections, where the phone is |
| **HSS** | the data of all subscribers, like the HLR |
| **S-GW** | routes your data, the fixed point when you move between eNBs |
| **P-GW** | the door to the Internet, gives you the **IP address** |

| Interface | Between |
|---|---|
| **LTE-Uu** | phone and eNB |
| **X2** | eNB and eNB |
| **S1** | eNB and core (S1-MME for control, S1-U for data) |
| S6a, S11 | MME and HSS, MME and S-GW |
| S5, SGi | S-GW and P-GW, P-GW and Internet |

**Handover in LTE is hard**, but it is prepared over X2, so it is very fast.

| State of the phone | IP address | Who knows where it is |
|---|---|---|
| Detached | no | nobody |
| Idle | yes | the network knows a tracking area |
| Active | yes | the eNB knows the cell |

**Why OFDM.** In a fast system with one carrier a symbol is shorter than the delay of the copies (2 to 3 µs), so symbols run into each other (ISI). OFDM sends many slow streams on many **subcarriers**. Each symbol is now 66.7 µs long, so a short delay does not hurt.

**Orthogonal:** at the peak of one subcarrier all the others are zero. So they may overlap, and almost half of the band is saved.

**Cyclic prefix:** a copy of the end of the symbol, put before it. Late copies fall into it, so there is no ISI, and the subcarriers stay orthogonal.

!fig ofdm | Transmitter: bits, mapping, S/P, IFFT, P/S, add CP. Receiver: remove CP, S/P, FFT, P/S, bits.

**OFDM or OFDMA?** OFDM gives users different times. OFDMA gives them different times and frequencies. **Weak points:** high PAPR, and a small frequency error destroys the orthogonality (ICI).

!fig grid | Time to the right, frequency up. One small square is a resource element.

| LTE-Advanced adds | What it does |
|---|---|
| Carrier aggregation | up to 5 × 20 = 100 MHz |
| MIMO 8×8 down, 4×4 up | more streams |
| Relay nodes | signal at the edge of the cell |
| CoMP | several base stations serve one user together |
| HetNet with ICIC | small cells inside large ones, without disturbing each other |

Speed of LTE-Advanced: 1 Gb/s down, 500 Mb/s up. **Security:** EPS-AKA (mutual), AES and SNOW 3G (encryption), EIA (integrity), GUTI (hides the IMSI), IPsec inside the network.

**Compare the three systems**

| | GSM, 2G | UMTS, 3G | LTE, 4G |
|---|---|---|---|
| Access | FDMA + TDMA | WCDMA | OFDMA down, SC-FDMA up |
| Channel | 200 kHz | 5 MHz | 1.4 to 20 MHz |
| Switching | circuit | circuit and packet | packet only (IP) |
| Base station | BTS | Node B | eNB |
| Controller | BSC | RNC | none |
| Core | MSC, HLR | MSC, SGSN, GGSN | MME, S-GW, P-GW, HSS |
| Interfaces | Um, Abis, A | Uu, Iub, Iur, Iu | Uu, X2, S1 |
| Handover | hard | soft | hard, prepared over X2 |
| Peak | 9.6 kb/s | 2 Mb/s | 300 Mb/s |

| System | GSM | GPRS | EDGE | UMTS | HSDPA | HSPA+ | LTE | LTE-A |
|---|---|---|---|---|---|---|---|---|
| Peak | 9.6 kb/s | 171.2 kb/s | 384 kb/s | 2 Mb/s | 14.4 Mb/s | 42 to 84 | 300 | 1 Gb/s |
## Symbols and their names
| Symbol | Name | Value or unit |
|---|---|---|
| $\Delta f$ | distance between two subcarriers | 15 kHz |
| $T_b$ | useful length of one OFDM symbol | 66.7 µs |
| CP | cyclic prefix | 4.68 µs (first 5.2), extended 16.67 µs |
| RE | resource element: one subcarrier, one symbol | 2, 4 or 6 bits |
| RB | resource block: 12 subcarriers, one slot | 180 kHz × 0.5 ms |
| $BW$ | bandwidth of the carrier | MHz |
| $BW_{occ}$ | occupied bandwidth | MHz |
| guard | empty band on **each** side | MHz |
| $b$ | bits per symbol: QPSK 2, 16-QAM 4, 64-QAM 6 | bits |
| overhead | part that is not data: pilots and control | % |
| layers | streams at the same time with MIMO: 1, 2 or 4 | none |
| $X_k$ | symbol on subcarrier $k$ (frequency side) | none |
| $x(n)$ | time sample $n$ (time side) | none |
| $j$ | imaginary unit, $j^2=-1$ | none |
| $N_{ref}$ | helper number for 1.4 MHz | none |

| Short | Full name |
|---|---|
| LTE, E-UTRAN | long term evolution, evolved UMTS terrestrial radio access network |
| EPC, MME | evolved packet core, mobility management entity |
| S-GW, P-GW, HSS | serving gateway, packet data network gateway, home subscriber server |
| OFDMA, SC-FDMA | orthogonal frequency division, single-carrier frequency division multiple access |
| FFT, IFFT | fast Fourier transform (time to frequency), and its inverse |
| PAPR, ICI, ISI | peak to average power ratio, inter-carrier and inter-symbol interference |
| MIMO, CoMP, ICIC | multiple input multiple output, coordinated multipoint, inter-cell interference coordination |
| DRX, GUTI | discontinuous reception, globally unique temporary identity |
## All the rules
::: rule Blocks and guard band (all except 1.4 MHz)
$$RB=\frac{BW}{200\text{ kHz}}\qquad\text{subcarriers}=12\,RB\qquad BW_{occ}=\text{subcarriers}\times15\text{ kHz}$$
$$\text{guard on each side}=\frac{BW-BW_{occ}}2$$
:::
::: rule 1.4 MHz
$$N_{ref}=\left\lfloor\frac{1400}{180}\right\rfloor=7\qquad\text{guard}=\frac{1400-(7-1)180}2=160\text{ kHz}\qquad RB=6$$
:::
::: rule Time and tiles
Slot 0.5 ms = 7 symbols (6 with extended CP). Subframe 1 ms = 14 symbols. Frame 10 ms.
In one second: **14 000** symbols (12 000 with extended CP). One RB = 12 × 7 = **84** RE (72 extended).
:::
::: rule Data rate
$$R=\text{subcarriers}\times b\times14\,000\times(1-\text{overhead})\times\text{layers}$$
:::
::: rule OFDM
$$\Delta f=\frac1{T_b}\qquad\text{sampling rate}=\text{FFT size}\times15\text{ kHz}$$
:::
::: rule 4-point IFFT
$$x(0)=\frac{X_0+X_1+X_2+X_3}4\qquad x(1)=\frac{(X_0-X_2)+j(X_1-X_3)}4$$
$$x(2)=\frac{X_0-X_1+X_2-X_3}4\qquad x(3)=\frac{(X_0-X_2)-j(X_1-X_3)}4$$
FFT, back to the symbols: no ÷ 4, and $-j$ in place of $+j$.
:::
| MHz | 1.4 | 3 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|---|
| RB | 6 | 15 | 25 | 50 | 75 | 100 |
| Subcarriers | 72 | 180 | 300 | 600 | 900 | 1200 |
| Occupied, MHz | 1.08 | 2.7 | 4.5 | 9 | 13.5 | 18 |
| Guard, MHz | 0.16 | 0.15 | 0.25 | 0.5 | 0.75 | 1 |
| FFT size | 128 | 256 | 512 | 1024 | 1024 | 2048 |
## Questions on the resource grid
::: type 44. Blocks, subcarriers and guard band
**Seen in:** Chapter 5, resource grid. **Example:** 10 MHz.
1. $RB=\dfrac{10\,000}{200}=\mathbf{50}$ *A block is 180 kHz. The 20 kHz more is its share of the guard bands.*
2. $50(12)=\mathbf{600}$ subcarriers *Each block has 12.*
3. $600(15)=9000$ kHz $=\mathbf9$ MHz occupied *Each subcarrier is 15 kHz wide.*
4. Guard: $\dfrac{10-9}2=\mathbf{0.5}$ MHz on each side *What is left is divided between the two edges.*
:::
::: type 45. The special case 1.4 MHz
**Seen in:** Chapter 5, resource grid. **Example:** guard, blocks and subcarriers of 1.4 MHz.
1. $N_{ref}=\dfrac{1400}{180}=7.78$, down to $\mathbf7$ *The ÷ 200 rule gives 7 blocks here, and this leaves too little guard. So LTE has its own rule.*
2. Guard: $\dfrac{1400-(7-1)180}2=\mathbf{160}$ kHz on each side *One block is given up for the guard bands.*
3. Occupied: $1400-2(160)=\mathbf{1080}$ kHz *Take away both guards.*
4. $\dfrac{1080}{180}=\mathbf6$ RB, $6(12)=\mathbf{72}$ subcarriers *Now divide by the real width, 180 kHz.*
:::
::: type 46. Data rate from MHz to Mb/s
**Seen in:** last slide of the older Chapter 5. **Example:** 20 MHz, 16-QAM, normal CP, 25% overhead, with 1, 2×2 and 4×4 antennas. And 64-QAM with 4×4.
1. $\dfrac{20\,000}{200}=100$ RB, $100(12)=\mathbf{1200}$ subcarriers *The bandwidth gives the number of streams.*
2. $1200(4)=\mathbf{4800}$ bits in one symbol *16-QAM puts 4 bits on each subcarrier, because $2^4=16$.*
3. $4800(14\,000)=\mathbf{67.2}$ Mb/s raw *14 symbols in 1 ms are 14 000 in one second.*
4. $67.2(0.75)=\mathbf{50.4}$ Mb/s *25% is pilots and control, so 75% is left.*
5. 2×2: $50.4(2)=\mathbf{100.8}$, 4×4: $50.4(4)=\mathbf{201.6}$ Mb/s *MIMO sends 2 or 4 streams at the same time.*
6. 64-QAM, 4×4: $1200(6)(14\,000)(0.75)(4)=\mathbf{302.4}$ Mb/s *6 bits in place of 4. This is the 300 Mb/s of LTE.*
:::
## Questions on OFDM
::: type 47. IFFT by hand, BPSK
**Seen in:** Chapter 5 example 5.1. **Example:** the bits 1100 1110 1000 on 4 subcarriers.
1. Symbols: $(1,1,-1,-1)$, $(1,1,1,-1)$, $(1,-1,-1,-1)$ *Four bits are one OFDM symbol. Bit 1 is +1 and bit 0 is −1.*
2. First symbol: $x(0)=\dfrac{1+1-1-1}4=\mathbf0$, $x(2)=\dfrac{1-1-1+1}4=\mathbf0$ *These two have only plus and minus signs, no j.*
3. $x(1)=\dfrac{(1+1)+j(1+1)}4=\mathbf{0.5+0.5j}$ *$X_0-X_2=2$ and $X_1-X_3=2$.*
4. $x(3)=\mathbf{0.5-0.5j}$ *With real symbols x(3) is x(1) with the other sign of j. This saves one calculation.*
5. Second symbol: $\mathbf{0.5,\ 0.5j,\ 0.5,\ -0.5j}$. Third: $\mathbf{-0.5,\ 0.5,\ 0.5,\ 0.5}$ *The same four formulas.*
6. Check: the four samples add up to $X_0=1$ *If not, one sign is wrong.*
:::
::: type 48. IFFT with QPSK phases
**Seen in:** Chapter 5 example 5.2. **Example:** bits 11 00 11 10, with 11 = π/4, 01 = 3π/4, 00 = 5π/4, 10 = 7π/4. The slide puts the **phases** into the IFFT.
1. $X=\dfrac\pi4,\ \dfrac{5\pi}4,\ \dfrac\pi4,\ \dfrac{7\pi}4$ *QPSK takes two bits for one subcarrier.*
2. $x(0)=\dfrac14\cdot\dfrac{14\pi}4=\mathbf{\dfrac{7\pi}8}$ *1 + 5 + 1 + 7 = 14. Keep π/4 outside and calculate with small numbers.*
3. $x(1)=\dfrac14\left(0+j\dfrac{(5-7)\pi}4\right)=\mathbf{-j\dfrac\pi8}$ *$X_0-X_2=0$ and $X_1-X_3=-2$ quarters of π.*
4. $x(2)=\dfrac14\cdot\dfrac{(1-5+1-7)\pi}4=\mathbf{-\dfrac{5\pi}8}$ *The signs change one after the other.*
5. $x(3)=\mathbf{+j\dfrac\pi8}$ *The opposite sign of j.*
:::
::: type 49. OFDM numbers, and the FFT graph
**Seen in:** Chapter 5, why OFDM. **Example:** 15 kHz spacing, 5 MHz carrier, FFT 512.
1. $T_b=\dfrac1{15\,000}=\mathbf{66.7}$ µs *Orthogonal subcarriers need exactly one over the spacing.*
2. Slot: $71.87+6(71.35)=\mathbf{500}$ µs *66.67 + 5.2 for the first symbol, 66.67 + 4.68 for the other six.*
3. Sampling rate: $512(15)=7680$ kHz $=\mathbf{7.68}$ MHz *One sample for each point of the FFT in each symbol.*

!fig fft4 | The 4-point FFT graph. Input order 0, 2, 1, 3. For the IFFT take the conjugate of X, divide by 4, go through the graph, and take the conjugate again.
For 8 points the input order is 0, 4, 2, 6, 1, 5, 3, 7, with three stages.
:::
## The question backwards
| Given | Asked | Line |
|---|---|---|
| 75 RB | bandwidth | $75(200)=15\,000$ kHz = 15 MHz |
| 100.8 Mb/s raw in 20 MHz | bits per symbol | $\dfrac{100.8\times10^6}{1200(14\,000)}=6$, so 64-QAM |
| 53.76 Mb/s, 10 MHz, 16-QAM, 20% overhead | layers | $\dfrac{53.76}{33.6(0.8)}=2$ |
| samples $0,\ 0.5+0.5j,\ 0,\ 0.5-0.5j$ | $X_0$ | add them: $1$ |
## Theory questions and what to write
**Why does LTE have no RNC?** Its work moved into the eNB. Fewer nodes mean less delay and less cost.

**What does the cyclic prefix do?** It removes ISI and keeps the subcarriers orthogonal. Empty guard time would only remove the ISI.

**Why the IFFT?** It makes the sum of all subcarriers in one step. Nobody builds 1200 oscillators.

**Why does OFDM need almost no equaliser?** Each subcarrier is so narrow that the channel looks flat on it.

**MME or S-GW?** The MME does only control and never touches your data. The S-GW carries the data.

**What is link adaptation?** A good channel gets 64-QAM, a bad one QPSK. The scheduler chooses for every pair of blocks.
## Check before you hand it in
::: watch Marks people lose
- The guard band not divided by 2.
- × 0.25 in place of × 0.75 for 25% overhead.
- 14 symbols per ms forgotten, or 14 000 used with extended CP.
- The ÷ 200 rule used for 1.4 MHz.
- $+j$ and $-j$ changed between x(1) and x(3).
- The ÷ 4 of the IFFT forgotten.
:::
