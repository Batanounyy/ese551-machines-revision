=== cv lec1
الكاميرا بتاخد عالم 3D وتطلعه صورة 2D، فالعمق $Z$ بيضيع. عشان كده الـ vision صعب: صورة واحدة ممكن تيجي من مشاهد كتير مختلفة (ill-posed).
- **Projection:** $x=\dfrac{fX}{Z}$. كل ما الجسم يبعد يصغر. ضعف المسافة يعني نص الحجم.
- **Sampling** = كام بيكسل في الصورة. **Quantization** = كام درجة لون لكل بيكسل. الـ 8 bits يعني 256 درجة.
- **حجم الصورة** = العرض × الطول × عدد القنوات × عدد البايتات.
- **الـ Gray** مش متوسط عادي: $0.299R+0.587G+0.114B$، لأن العين بتحس بالأخضر أكتر.
**خد بالك:** OpenCV بيقرا الصورة BGR مش RGB، والـ NumPy بياخد `img[row, col]` يعني $y$ الأول وبعدين $x$.

=== cv lec2
الفلتر عبارة عن شباك صغير (kernel) بيتحرك على الصورة، وعند كل بيكسل بيضرب ويجمع ويكتب رقم جديد.
- **Point operation:** البيكسل بيتغير لوحده: $g=\alpha f+\beta$. الـ $\alpha$ للتباين والـ $\beta$ للإضاءة.
- **Correlation** بتضرب على طول. **Convolution** بتقلب الـ kernel 180° الأول. لو الـ kernel متماثل النتيجة واحدة.
- **Gaussian:** بينعم الصورة. الـ $\sigma$ أكبر يعني blur أكتر. وهو separable: بدل $k^2$ عملية ضرب بتبقى $2k$.
- **Median:** رتب الأرقام وخد اللي في النص. ده الأحسن مع salt and pepper.
- **Sharpening:** الأصل + $\alpha$ × (الأصل − الـ blur).
**خد بالك:** اختار الفلتر حسب نوع الـ noise. الـ Gaussian مع salt and pepper بيوزع النقطة ومش بيشيلها.

=== cv lec3
لو صغرت الصورة بإنك تشيل بيكسل وتسيب بيكسل من غير blur، هتظهر أشكال كدابة اسمها **aliasing**.
- **Nyquist:** لازم $f_s\ge 2f_{max}$. الحل: Gaussian blur الأول وبعدين صغر.
- **Gaussian pyramid:** blur ثم نص الحجم، وكرر. كل المستويات مع بعض حوالي $\frac43$ من حجم الأصل.
- **Laplacian pyramid:** بيخزن الفرق (التفاصيل اللي ضاعت): $L_i=G_i-\text{expand}(G_{i+1})$. ومنه ترجع الأصل بالظبط.
- **Fourier:** الصورة مجموعة موجات. الترددات القليلة = المساحات الناعمة، والعالية = الحواف والتفاصيل.
- الـ **convolution** في الصورة = **ضرب** في الـ frequency.
**خد بالك:** الـ blur لازم يكون **قبل** التصغير. بعده خلاص مفيش فايدة.

=== cv lec4
الـ edge مكان الإضاءة فيه بتتغير فجأة. بنقيسه بالمشتقة (gradient).
- **Sobel:** احسب $G_x$ و $G_y$، وبعدين $|G|=\sqrt{G_x^2+G_y^2}$ و $\theta=\tan^{-1}\dfrac{G_y}{G_x}$. الـ edge نفسه عمودي على اتجاه الـ gradient.
- **Canny بالترتيب:** Gaussian ← gradient ← non-maximum suppression ← double threshold ← hysteresis.
- **Hough:** كل نقطة edge بتصوت لكل الخطوط اللي ممكن تعدي عليها: $\rho=x\cos\theta+y\sin\theta$. أكتر خلية خدت أصوات هي الخط.
- **Harris:** $R=\lambda_1\lambda_2-k(\lambda_1+\lambda_2)^2$. موجب كبير = corner، سالب = edge، قريب من صفر = flat.
**خد بالك:** Harris بيستحمل الدوران بس **مش** بيستحمل الـ zoom.

=== cv lec5
عايزين نلاقي نفس النقطة في صورتين. تلات خطوات: **Detect** (لاقي نقط مميزة)، **Describe** (اعمل لكل نقطة بصمة)، **Match** (قارن البصمات).
- **SIFT:** بيلاقي النقطة ومعاها الـ scale بتاعها، وبعدين يلفها على اتجاهها الأساسي. البصمة $4\times4\times8=128$ رقم. بيستحمل الـ scale والدوران.
- **ORB:** بصمته 256 bit، وأسرع بكتير، وبيتقارن بـ **Hamming**.
- **Lowe's ratio test:** أقرب مسافة ÷ تاني أقرب مسافة. لو أقل من حوالي 0.75 اقبل، لو قريبة من 1 ارفض، لأن النقطتين شبه بعض.
- **RANSAC:** بيشيل الـ matches الغلط.
**خد بالك:** SIFT معاه L2 و ORB معاه Hamming. لو عكستهم الكود هيشتغل عادي والنتيجة هتبقى غلط.

=== cv lec6
الـ homography مصفوفة $3\times3$ بتنقل صورة على صورة تانية. ليها **8 DoF**، وكل match بيدي معادلتين، يبقى محتاج **4 matches**.
- **الحساب:** اضرب $H$ في $(x,y,1)$ وبعدين **اقسم على** $w'$.
- **تنفع إمتى؟** المشهد مسطح، أو الكاميرا بتلف في مكانها. غير كده هيظهر parallax.
- **الدرجات:** translation 2، rigid 3، similarity 4، affine 6، projective 8.
- **RANSAC:** خد 4 عشوائي، احسب $H$، عد الـ inliers، كرر، وفي الآخر احسب من كل الـ inliers.
- **الكاميرا:** $K$ = العدسة والحساس (بتتغير مع الـ zoom). $[R|t]$ = مكان الكاميرا واتجاهها.
- **RAW لـ JPEG:** demosaic ← white balance ← gamma ← ضغط.
**خد بالك:** أول حاجة بتتنسي هي القسمة على $w'$. وكمان الـ white balance لازم **قبل** الـ gamma.

=== cv lec7
بدل ما نكتب قواعد بإيدينا، بنخلي الموديل يتعلم من الأمثلة.
- **Train** عشان الأوزان، **Validation** عشان تختار الإعدادات، **Test** مرة واحدة في الآخر.
- **Softmax:** حول الـ scores لاحتمالات. $\text{Loss}=-\ln P_{true}$ حيث $P_{true}$ احتمال الإجابة الصح.
- **Gradient descent:** $w\leftarrow w-\eta\dfrac{dL}{dw}$. لو $\eta$ كبيرة بيطير، ولو صغيرة بيزحف.
- **Conv output:** $\left\lfloor\dfrac{W-K+2P}{S}\right\rfloor+1$
- **Conv parameters:** $(K\cdot K\cdot C_{in}+1)\,C_{out}$
- **Dense parameters:** $(n_{in}+1)\,n_{out}$ والـ pooling صفر.
- **التقييم:** $\text{Precision}=\dfrac{TP}{TP+FP}$ و $\text{Recall}=\dfrac{TP}{TP+FN}$
**خد بالك:** متنساش الـ $+1$ بتاع الـ bias. ولو train عالي و validation واطي يبقى **overfitting**.

=== discrete lec1
الـ proposition جملة يا صح يا غلط، مفيش تالت. السؤال والأمر زي "Sit down!" والجملة اللي فيها متغير زي $x+1=2$ مش propositions.
- $\neg$ عكس، $\land$ الاتنين لازم صح، $\lor$ (inclusive) واحد على الأقل ويسمح بالاتنين، $\oplus$ (exclusive) واحد بس زي "soup or salad".
- $p\to q$ غلط في حالة **واحدة بس**: $p$ صح و $q$ غلط. لو $p$ غلط يبقى صح على طول (**vacuous truth**). $p$ اسمه hypothesis و $q$ اسمه conclusion.
- **أهم تحويلتين:** $p\to q\equiv\neg p\lor q\equiv\neg(p\land\neg q)$، و $p\leftrightarrow q\equiv(p\to q)\land(q\to p)$.
- **Contrapositive** $\neg q\to\neg p$ بتساوي الأصل. الـ converse والـ inverse **مش** بيساووه، بس بيساووا بعض. اثبتها بجدول وبص على الصفين 2 و 3.
- **Precedence:** $\neg$ ثم $\land$ ثم $\lor$ ثم $\to$ ثم $\leftrightarrow$. يعني $p\lor q\to\neg r$ هي $(p\lor q)\to\neg r$. الجدول فيه $2^n$ صف.
- **Translation:** حدد الـ atomic propositions وادي كل واحدة حرف، بعدين حط الـ connectives.
- **Consistent** يعني فيه assignment واحد على الأقل يخلي كل الشروط صح مع بعض.
- **Logic circuits:** 0 = F و 1 = T، والـ gates هي NOT و AND و OR. ابني الأقواس الجوه الأول.
- **Diagnosis:** افترض كل حاجة ok، لو حصل تناقض مع الـ observations يبقى فيه عطل. الـ diagnosis هو أصغر set من الـ assumables لازم تبقى false. في مثال المحاضرة فيه 7 احتمالات وأولهم CB1 لوحده.
**خد بالك:** "p only if q" معناها $p\to q$، إنما "p if q" معناها $q\to p$. وفي السلايد 55 مكتوب S1 و S2، والصح منطقيا S1 و S3.

=== discrete lec2
هنا بنثبت حاجات من غير ما نرسم الجدول كله.
- **Tautology** دايما صح، **contradiction** دايما غلط، **contingency** مش ده ولا ده. $p\equiv q$ معناها $p\leftrightarrow q$ tautology، يعني الأعمدة متطابقة.
- **أهم قانون:** $p\to q\equiv\neg p\lor q$. ابدأ بيه وشيل كل الأسهم.
- **De Morgan:** الـ $\neg$ بتدخل جوه وتقلب $\land$ لـ $\lor$ والعكس. واحفظ Table 7 و Table 8 بتوع الأسهم والـ biconditional.
- في إثبات الـ laws اكتب قانون واحد في كل سطر واكتب اسمه جنبه، زي مثال $\neg(p\lor(\neg p\land q))\equiv\neg p\land\neg q$.
- **DNF:** OR of ANDs (circuit design). **CNF:** AND of ORs (AI proofs): شيل الأسهم، دخل الـ $\neg$، وزع الـ OR على الـ AND. ومن الجدول: DNF من صفوف الـ T، و CNF من صفوف الـ F واعكس كل حرف.
- **Direct:** افترض $p$ ووصل لـ $q$. **Contraposition:** افترض $\neg q$ ووصل لـ $\neg p$. **Contradiction:** افترض $p$ و $\neg q$ مع بعض ووصل لحاجة مستحيلة. **Counterexample** مثال واحد يكفي ينفي "for all" (زي 3 مع مجموع مربعين).
- في إثبات "1 = 2" الغلطة إننا قسمنا على $a-b=0$.
- **Induction:** (1) Basis عند أول رقم $b$. (2) افترض $P(k)$ لـ $k\ge b$. (3) اثبت $P(k+1)$ **باستخدام** الفرض. (4) اكتب الـ conclusion. زي السلم والدومينو.
- في $2^n<n!$ البداية من $n=4$ لأن الأرقام اللي قبلها غلط.
**خد بالك:** في الـ induction اكتب جملة الفرض بوضوح وقول فين استخدمتها. عليها درجة.

=== discrete lec3
الـ set مجموعة عناصر من غير ترتيب ومن غير تكرار، وبنكتبها **roster** $\{a,b,c\}$ أو **set-builder** $\{x\mid P(x)\}$.
- $\in$ عنصر جوه المجموعة، $\subseteq$ مجموعة جوه مجموعة، و $A=B$ يعني $A\subseteq B$ و $B\subseteq A$. والـ $\emptyset\subseteq S$ دايما، و $\emptyset\ne\{\emptyset\}$.
- **Power set** كل الـ subsets، وعددهم $2^n$. و $A\times B$ أزواج مرتبة عددهم $|A|\cdot|B|$، والترتيب فارق: $(a,b)=(c,d)$ لو $a=c$ و $b=d$.
- العمليات: $\cup$ (or)، $\cap$ (and)، $\overline A$، $A-B=A\cap\overline B$، و $A\oplus B=(A-B)\cup(B-A)$. لو $A\cap B=\emptyset$ يبقوا **disjoint**.
- **Inclusion-exclusion:** $|A\cup B|=|A|+|B|-|A\cap B|$.
- الـ identities زي قوانين الـ logic (commutative, associative, distributive, De Morgan, absorption...). تثبتها بالـ subsets أو بالـ logic أو بـ **membership table** (1 جوه، 0 بره) وتقارن العمودين الأخرانيين.
- **Sequence** دالة من الأعداد الصحيحة، و **recurrence** بتجيب $a_n$ من اللي قبله مع **initial conditions**. Fibonacci: $f_0=0,f_1=1,f_n=f_{n-1}+f_{n-2}$.
- **Summation:** احفظ $\sum k=\frac{n(n+1)}2$، $\sum k^2$، $\sum k^3$، والـ geometric $\frac{ar^{n+1}-a}{r-1}$.
- **Relation** من $A$ لـ $B$ هي subset من $A\times B$، وعدد الـ relations على set فيها $n$ عنصر هو $2^{n^2}$. والـ function نوع خاص منها.
- **Reflexive:** كل $(a,a)$ موجود. **Symmetric:** لو $(a,b)$ يبقى $(b,a)$. **Transitive:** لو $(a,b)$ و $(b,c)$ يبقى $(a,c)$.
- الـ relations بتتجمع بـ $\cup,\cap,-$ عادي لأنها sets من الأزواج.
**خد بالك:** عشان تقول "لأ" كفاية مثال واحد يكسر القاعدة، اكتبه بالأرقام زي $3\le4$ بس $4\not\le3$. والـ empty relation على set مش فاضية مش reflexive.

=== discrete lec4
الـ graph $G=(V,E)$ نقط (vertices) وخطوط بينهم (edges)، والمهم مين متوصل بمين مش شكل الرسمة.
- **نوع الـ graph:** اسأل 3 أسئلة: فيه اتجاه؟ فيه خطوط مكررة (multiplicity)؟ فيه loop؟ والجدول: simple, multigraph, pseudograph, simple directed, directed multigraph, mixed.
- **Models:** الـ friendship والـ collaboration graphs undirected، والـ influence والـ web والـ citation directed، والـ airline directed multigraph، والـ roads: two-way undirected و one-way directed.
- **Degree:** عدد الـ edges عند النقطة، والـ loop بتتحسب 2. و $N(v)$ هي الجيران، و $N(A)=\bigcup_{v\in A}N(v)$.
- **Handshaking:** $\sum\deg(v)=2|E|$. وفي الـ directed: $\sum\deg^-=\sum\deg^+=|E|$، والـ loop بتزود 1 في الـ in و 1 في الـ out.
- **Special graphs:** $K_n$ فيه $\dfrac{n(n-1)}2$ edge، $C_n$ فيه $n$، $W_n$ فيه $2n$، $Q_n$ فيه $2^n$ نقطة (bit strings بتختلف في bit واحد)، و $K_{m,n}$ فيه $m\cdot n$.
- **Bipartite:** لون بلونين. لو مفيش خط بين نقطتين نفس اللون يبقى bipartite ($C_6$ آه، $C_3$ لأ). لو لقيت cycle طولها فردي يبقى لأ.
- **Union:** $G_1\cup G_2$ تاخد كل النقط وكل الـ edges من الاتنين، والـ edge المشترك يتكتب مرة واحدة.
- **Adjacency list** للـ sparse graph، و **adjacency matrix** للـ dense: الخانة $(i,j)$ عدد الـ edges، والـ loop بـ 1 على الـ diagonal، والـ simple graph matrix بتاعته symmetric والـ diagonal صفر.
- **Incidence matrix:** الصفوف vertices والأعمدة edges، وكل عمود فيه 1 مرتين أو 1 مرة واحدة لو loop.
- **Isomorphism:** (1) قارن عدد النقط والخطوط والـ degrees. (2) لو كله متساوي اكتب $f(u_i)=v_j$ واتأكد إن كل خط راح لخط. زي تمرين آخر سلايد: الاتنين $K_{2,3}$ فهما isomorphic و bipartite.
**خد بالك:** تساوي الـ degrees **مش** إثبات. لازم الـ mapping، أو فرق واضح زي طول cycle.

=== discrete lec5
المحاضرة دي عن المشي على الـ graph (paths)، والـ connectivity، والـ trees وقوانينها.
- **Path** مشوار على الـ edges، وطوله عدد الـ edges. **Circuit** يرجع لنفس النقطة. ولو edge اتكرر يبقى **مش simple**، ولو نقطتين ورا بعض مش متوصلين يبقى **مش path** أصلا.
- **Connected:** تقدر توصل من أي نقطة لأي نقطة، وإلا يبقى disconnected.
- في الـ directed: **strongly** لو تقدر تروح وترجع بالأسهم، **weakly** لو متوصل لما تنسى الأسهم. والـ strongly دايما weakly. ولو فيه نقطة مفيش منها سهم طالع يبقى مش strongly.
- **عدد المسارات بطول** $r$ من $v_i$ لـ $v_j$ هو الرقم اللي في الخانة $(i,j)$ من $A^r$، زي مثال $A^2$ اللي طلع فيه 2.
- **Tree:** connected ومفيهوش simple circuit، يعني فيه path واحد بس بين أي نقطتين. ودايما $e=n-1$.
- **Rooted tree:** تختار root وكل الأسهم بعيد عنه. واعرف: parent, child, siblings, ancestors, descendants, internal vertex (ليها أولاد)، leaf (ملهاش أولاد)، subtree.
- **m-ary:** كل internal فيها $m$ أولاد على الأكتر، و **full** لو بالظبط $m$. والـ **binary** فيها left child و right child و left/right subtree.
- في الـ full m-ary tree: $n=mi+1$ و $l=(m-1)i+1$ و $n=i+l$، ومنهم تطلع باقي Theorem 4.
- **Level** طول المسار من الـ root، و **height** أكبر level. و **balanced** لو كل الـ leaves في level $h$ أو $h-1$.
**خد بالك:** الـ height بيبدأ من صفر عند الـ root، والـ leaf هي اللي ملهاش أولاد.

=== discrete lec6
المحاضرة دي عن الـ spanning trees والـ MST وأقصر طريق، وكل خوارزمية ليها جدول خطوات لازم ترسمه.
- **Spanning tree:** شجرة فيها كل النقط، من نفس خطوط الجراف، وفيها $n-1$ خط ومن غير cycle. عشان تطلعها: شيل خط من كل cycle لحد ما يبقى مفيش cycles.
- **Cayley:** الجراف الكامل $K_n$ ليه $n^{n-2}$ spanning tree. لو زودت خط على الشجرة يطلع cycle واحد بالظبط، ولو شيلت خط تتقطع.
- **MST:** أرخص spanning tree. **Kruskal:** رتب الخطوط من الأرخص للأغلى، وخد الأرخص طالما مش بيعمل cycle، لحد ما يبقى معاك $n-1$ خط. اكتب جدول: Edge, YES/NO, Reason, Weight.
- **Prim:** ابدأ من نقطة، وكل مرة اكتب كل الخطوط الخارجة من الشجرة لنقطة برة، وخد أرخص واحد. Kruskal أحسن للـ sparse و Prim أحسن للـ dense.
- في مثال المحاضرة الاتنين طلعوا MST وزنها **10**: CD 1, BD 2, AD 3, BE 4.
- **Dijkstra:** المصدر 0 والباقي $\infty$. كل خطوة: ثبت أقرب نقطة مش visited، وحسن جيرانها: $d(v)=\min(d(v),\ d(u)+w)$. شغال بس مع أوزان موجبة.
- **Bellman-Ford:** بيعدي على كل الخطوط $V-1$ مرة، وبيشتغل مع الأوزان السالبة، ولو لفة زيادة حسنت أي مسافة يبقى فيه **negative cycle**. التعقيد $O(VE)$.
- في مثال Dijkstra من A: B=3, C=2, D=5, E=4، وترتيب الزيارة A, C, B, E, D.
**خد بالك:** الـ MST **مش** أقصر طريق. وسلايد 8 ناسية الخط (B,E,4) في الليستة بس هو مرسوم، فاستخدمه دايمًا.

=== discrete lec7
الـ finite-state machine جهاز ليه عدد محدود من الحالات. بيقرا حرف، ويتنقل لحالة تانية.
- **Formal language:** مجموعة strings من alphabet. الـ **syntax** هو شكل الجملة، والـ **semantics** هو معناها، زي $x=4\div0$ شكلها صح ومعناها غلط.
- **مع output:** على السهم مكتوب input/output. كل state مع كل input تعمل سهم واحد، يعني $n$ states و inputs اتنين يبقى $2n$ سهم.
- **الحل:** اعمل جدول Step, State, Input, Next, Output، وامشي حرف حرف، والـ output يتقري من فوق لتحت. مثال 1(a) على 01110 بيطلع **01010**.
- **من غير output (recogniser):** لو وقفت على حالة بدايرتين بعد آخر حرف يبقى الكلمة **accepted**، زي password checker: "a1b" صح و "ab" و "1ab" غلط.
- **Turing machine** عندها شريط ممكن تكتب عليه وتتحرك يمين وشمال. القاعدة $(s,x,s',x',d)$: أنا في $s$ وقريت $x$، أروح $s'$ وأكتب $x'$ وأتحرك $d$.
- بتقف (halt) لما متلاقيش قاعدة تنفع. مثال المحاضرة بيقلب أول 11 ورا بعض لـ 00.
- **الجمع بالـ unary:** 1101 تبقى 1111 يعني 4 مش 3، ودي الـ limitation. في الـ binary الـ carry بيتحفظ في الـ states.
- **FSA مينفعش تجمع:** مفيش memory غير الـ state، وبتقرا بس ومبتكتبش.
**خد بالك:** في كل خطوة اكتب الحالة والشريط ومكان الـ head. الـ B يعني خانة فاضية.

=== energy lec1
الدايرة المغناطيسية زي الكهربية بالظبط: الـ mmf ($NI$) هو الجهد، والـ flux ($\varphi$) هو التيار، والـ reluctance هي المقاومة.
- $B=\dfrac{\varphi}{A}$ و $B=\mu_0\mu_rH$ و $NI=\sum Hl$
- **خطوات أي مسألة core:** المساحة ← $B$ ← $H$ ← اضرب في الطول المتوسط ← اجمع ← هات $I$ أو $N$.
- **الـ air gap:** مساحته أكبر $1.1A_c$ إلا لو قال neglect fringing، و $H_g=\dfrac{B}{\mu_0}$ ودايما رقم كبير جدا.
- **لو فيه فرعين:** الـ flux بيتقسم، و mmf الفرعين متساوي. اكتب معادلة لكل loop.
**خد بالك:** حول السنتيمتر لمتر من الأول. $1\text{ cm}^2=10^{-4}\text{ m}^2$. ده أكتر غلط بيضيع المسألة.

=== energy lec2
من المحاضرة دي عليك حاجتين بس في الفاينال: **hysteresis** و **Faraday**. الـ transformer ملغي.
- **Hysteresis loop:** $B$ بيتأخر ورا $H$. ارسمها واكتب **saturation** فوق، و **residual flux** ($B$ لما $H=0$)، و **coercive force** ($H$ اللي بترجع $B$ لصفر).
- مساحة الـ loop = الطاقة اللي بتضيع حرارة في كل دورة.
- **Faraday:** $e=N\dfrac{\Delta\varphi}{\Delta t}$. الجهد بيتولد بس لما الـ flux **يتغير**.
- لو طلب الزمن: $\Delta t=\dfrac{N\,\Delta\varphi}{e}$
**خد بالك:** الـ flux لو اتعكس من $+\varphi$ لـ $-\varphi$ يبقى التغير $2\varphi$ مش صفر.

=== energy lec3
**المحاضرة دي مش في الفاينال.** سيبها للآخر، واقراها بس لو فاضي.
- الـ practical transformer = ideal + مقاومات وملفات تمثل الفقد: $R$ للنحاس، $X$ للـ leakage، و $R_c$ و $X_m$ للحديد.
- عشان تنقل قيمة لناحية الـ primary: المقاومة × $a^2$، الجهد × $a$، التيار ÷ $a$.
- **Open circuit test** بيجيب $R_c$ و $X_m$. **Short circuit test** بيجيب $R_{eq}$ و $X_{eq}$.
الفايدة الوحيدة ليك: نفس الفكرة بالظبط هتستخدمها في الـ induction machine.

=== energy lec4
الـ induction motor transformer بس الـ secondary بتاعه بيلف. **أهم محاضرة: 14 درجة.**
- $n_s=\dfrac{120f}{p}$ و $s=\dfrac{n_s-n_r}{n_s}$ وتردد الـ rotor $f_r=s f$.
- لازم الـ rotor يكون أبطأ شوية من المجال، عشان لو نفس السرعة مفيش flux بيقطع ومفيش عزم.
- **Power flow احفظه:** من $P_{in}$ اطرح stator copper و core تطلع $P_g$، واطرح rotor copper تطلع $P_m$، واطرح rotational تطلع $P_{out}$.
- $P_{cu,r}=sP_g$ و $P_m=(1-s)P_g$. دول بيختصروا نص المسألة.
- **الترتيب:** السرعات ← $I_2'$ ← الـ powers ← العزم ← الـ efficiency.
**خد بالك:** اقسم الجهد على $\sqrt3$ في الـ Y، واضرب كل power في 3.

=== energy lec5
عشان نعرف قيم الدايرة بنعمل اختبارين:
- **No-load test** (الموتور فاضي): الـ slip تقريبا صفر، فبيجيب فرع المغناطيس $R_c$ و $X_m$ والـ rotational losses.
- **Locked rotor test** (الـ rotor ممسوك): $s=1$، فبيجيب $R_{eq}$ و $X_{eq}$.
- القدرة المقاسة لـ 3 phases، فاقسم على 3 لما تجيب المقاومة: $R_{eq}=\dfrac{P}{3I^2}$
- وبعدها كمل الحل زي المحاضرة 4 بالظبط.
- **DOL starting:** عند البداية $s=1$ فالتيار كبير جدا.
**خد بالك:** لو الموتور Y الجهد ÷ $\sqrt3$، ولو Δ استخدمه زي ما هو.

=== energy lec6
الـ synchronous machine بتلف بسرعة المجال **بالظبط**، مفيش slip. **8 درجات بخطوات ثابتة.**
- **الخطوات:** $I_a=\dfrac{S}{\sqrt3V_L}$ وزاويته من الـ power factor ← $E_f=V_t\pm jI_aX_s$ ← $P$ ← العزم.
- **+ للمولد و − للموتور.**
- الـ leading زاويته موجبة، والـ lagging سالبة، والـ unity صفر.
- $P=\dfrac{3E_fV_t}{X_s}\sin\delta$ وأكبر قدرة لما $\delta=90^\circ$.
- لو اتغير الحمل والـ excitation ثابتة: $|E_f|$ ثابت، وهات $\delta$ الجديدة وبعدها التيار.
**خد بالك:** في $E_f$ الجهد **phase** (÷ $\sqrt3$)، إنما في $I_a$ استخدم الـ line. واكتب الأرقام complex على الآلة.

=== energy lec7
الـ DC machine: **8 درجات، ورسمة عليها درجات سهلة.**
- $E_a=K\varphi\omega$ و $T=K\varphi I_a$ و $P_d=E_aI_a$
- **موتور:** $V_t=E_a+I_aR_a$. **مولد:** $E_a=V_t+I_aR_a$.
- عدد المسارات: **lap** يعني $a=p$، و **wave** يعني $a=2$.
- **Separately excited:** المجال من مصدر لوحده. **Series:** نفس التيار بيعدي في المجال. **Shunt:** المجال على التوازي.
- الـ shunt: في الموتور $I_t=I_a+I_f$، وفي المولد $I_t=I_a-I_f$.
- لو التيار مجهول هتطلع معادلة تربيعية. حلها وخد الحل **الصغير** المنطقي.
**خد بالك:** اكتب كل الأسماء على الرسمة. كل اسم عليه نص درجة.

=== mobile lec1
الفكرة: الترددات قليلة والناس كتير. فنقسم المدينة خلايا (cells)، ونكرر نفس الترددات في خلايا بعيدة عن بعض.
- **المجموعة (cluster):** $N$ خلية مع بعض بياخدوا كل القنوات مرة واحدة. و $N=i^2+ij+j^2$.
- **مساحة الخلية:** $2.6R^2$. **مسافة إعادة الاستخدام:** $D=\sqrt{3N}\,R$.
- **القنوات في الخلية:** $K=S/N$. **عدد المجموعات:** $M$ = مساحة المدينة ÷ مساحة المجموعة. **السعة:** $C=MS$.
- $N$ **صغيرة:** سعة أكتر وتداخل أكتر. $N$ **كبيرة:** العكس.
- **الـ dB:** $10\log$ النسبة. و dBm = dBW + 30.
- **توزيع القنوات:** ثابت (FCA)، وديناميكي (DCA)، ومختلط (HCA).
**خد بالك:** شوف القناة simplex ولا duplex. لو قال 25 kHz simplex يبقى المزدوجة 50 kHz.

=== mobile lec1b
- **تداخل نفس القناة (co-channel):** من خلايا بنفس التردد. $\dfrac SI=\dfrac{(D/R)^n}{n_0}=\dfrac{(\sqrt{3N})^n}{n_0}$، و $n_0=6$ مع الهوائي العادي. حوّل الـ dB لنسبة الأول، وخد أول $N$ مسموح بعد الناتج.
- **القناة المجاورة (adjacent channel):** من تردد جنبك. الحل فلاتر كويسة ونباعد بين قنوات الخلية.
- **القريب والبعيد (near-far):** موبايل قريب بيغطي على البعيد. الحل التحكم في القدرة (power control).
- **نقل المكالمة (handoff):** وانت ماشي المكالمة بتتنقل لخلية تانية. الهامش $\Delta P=P_{HO}-P_{min}$: كبير زيادة يعمل نقل ملوش لازمة، وصغير زيادة يقطع المكالمة.
- **زيادة السعة:** تقسيم الخلايا (splitting) بيصغر $R$ ويسيب $D/R$ ثابتة. القطاعات (sectoring) بتقلل التداخل فـ $N$ تصغر.
- **المشاركة (trunking):** ناس كتير على قنوات قليلة. حركة المستخدم $A_u=\lambda H$، وحركة الخلية $A$ من جدول Erlang B، وعدد المستخدمين $A/A_u$ مقرب لتحت.
**خد بالك:** في $A_u=\lambda H$ لازم نفس وحدة الزمن. مكالمتين في الساعة كل واحدة 3 دقايق = $2\times\frac{3}{60}=0.1$ Erlang.

=== mobile lec2
الإشارة بتضعف وهي ماشية. الشابتر ده كله بيجاوب على سؤال: هتضعف كام؟
- **3 أسباب:** المسافة (free space)، والعوائق الكبيرة (shadowing)، وتعدد المسارات (multipath).
- **الآليات:** انعكاس من جسم كبير (reflection)، وحيود حوالين حافة (diffraction)، وتشتت من جسم صغير (scattering)، وانكسار في مادة تانية (refraction).
- **الفراغ الحر:** $FSPL=32.4+20\log f+20\log d$، والتردد بالـ MHz والمسافة بالـ km. المسافة × 10 تخسر 20 dB.
- **لوغاريتم المسافة:** $P_r(d)=P_r(d_0)-10n\log\dfrac{d}{d_0}$. الـ $n$ بتقول البيئة صعبة قد إيه.
- **Hata:** لحد 1500 MHz استخدم Okumura-Hata، وفوقها COST 231.
- **الوصول المتعدد:** FDMA بيقسم التردد، و TDMA بيقسم الزمن، و CDMA بيقسم بالأكواد، و OFDMA تردد وزمن مع بعض.
**خد بالك:** في الـ dB الضرب بيبقى جمع. وفي Hata التردد بالـ MHz والمسافة بالـ km والارتفاعات بالمتر.

=== mobile lec3
الـ GSM هو الجيل التاني. كل حامل (carrier) عرضه 200 kHz ومتقسم **8 فترات زمنية (time slots)**.
- **احفظ الأرقام:** الصاعد من 890 لـ 915، والنازل من 935 لـ 960 MHz، و 124 حامل، والسرعة 270.833 kb/s، والإطار 4.615 ms.
- **الرسمة (بتيجي):** الموبايل ← BTS ← BSC ← MSC ← GMSC ← PSTN. والوصلات Um و Abis و A.
- **HLR:** ملفك الدايم، وواحد للشبكة. **VLR:** نسخة مؤقتة لكل منطقة MSC. **AuC:** التحقق. **EIR:** الأجهزة المسروقة.
- **الأرقام:** IMSI للشريحة، و MSISDN اللي بتطلبه، و TMSI مؤقت للخصوصية، و IMEI للجهاز، و LAI لمنطقة الموقع.
- **القنوات:** TCH للكلام، و BCH إذاعة، و CCCH لبداية الاتصال، و DCCH ليك لوحدك.
**خد بالك:** متلخبطش HLR بـ VLR. الـ H يعني Home ودايم، والـ V يعني Visitor ومؤقت.

=== mobile lec4
الـ 3G: كل الناس على نفس التردد وفي نفس الوقت، وبنفرق بينهم **بالأكواد** (WCDMA).
- **معامل النشر:** $SF=\dfrac{3840}{R_{bit}}$ والسرعة بالـ kb/s. سرعة أعلى يعني SF أصغر.
- **الإرسال:** اضرب الـ bit في الكود واجمع كل المستخدمين. **الاستقبال:** اضرب في كودك واجمع واقسم على طول الكود.
- الأكواد لازم تكون **متعامدة (orthogonal)**: ضربهم وجمعهم يطلع صفر.
- **كود القناة (channelization)** بينشر الإشارة. **كود الخلط (scrambling)** بيقول مين المصدر: الخلية في النازل، والموبايل في الصاعد.
- **عدد المستخدمين:** $N=\dfrac{G_p}{(E_b/I_0)(1+rif)}+1$. لو طلع أكبر من عدد الأكواد خد عدد الأكواد.
- **الرسمة:** UE ← Node B ← RNC ← قلب الشبكة. والوصلات Uu و Iub و Iu، و Iur بين الـ RNCs.
- **التحكم في القدرة:** المفتوحة بتبدأ، والداخلية 1500 مرة في الثانية، والخارجية بتحدد المطلوب.
**خد بالك:** حوّل $E_b/I_0$ من dB لنسبة عادية قبل ما تعوض.

=== mobile lec5
الـ 4G شبكة IP كلها، حتى الصوت. مفيش RNC: الـ **eNB** بيعمل شغل الراديو كله.
- **الرسمة:** البيانات: UE ← eNB ← S-GW ← P-GW ← الإنترنت. والتحكم: eNB ← MME ← HSS. والوصلات X2 بين الأبراج و S1 للقلب.
- **OFDM:** بدل موجة واحدة سريعة، موجات كتير بطيئة متعامدة. فتعدد المسارات مش بيأثر.
- المسافة بين الحوامل الفرعية **15 kHz**، وطول الرمز 66.7 µs.
- **Resource block** = 12 حامل فرعي = 180 kHz في 0.5 ms = 84 عنصر.
- **عدد الكتل** = عرض النطاق ÷ 200 kHz. يعني 20 MHz = 100 RB.
- **السرعة** = الحوامل × bits × 14000 × (1 − overhead) × MIMO.
- **OFDMA** في النازل و **SC-FDMA** في الصاعد عشان بطارية الموبايل.
**خد بالك:** الـ 1.4 MHz حالة خاصة = 6 RB.
