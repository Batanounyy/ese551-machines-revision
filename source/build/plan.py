"""Exam dates, roadmaps, day plan and videos. build.py checks that every page is planned or skipped on purpose."""
EXAMS={'discrete':'2026-12-30','mobile':'2027-01-04','energy':'2027-01-09','cv':'2027-01-18'}
# subjects that get the most hours, marked Focus on the site
FOCUS={'mobile','cv'}
SKIP={'energy':{'lec3','sheet3'},'cv':{'oldai'},'discrete':{'method','proofs'},'mobile':{'sum2','sum3','sum4','sum5'}}
# step: title, Arabic, priority 1 must / 2 important / 3 last, hours, pages, why
ROAD={
'discrete':('Lectures in order, 1 to 7, each with its sheet on the same day. Graphs and machines (Lectures 4 to 7) were more than half of the last final, so they get the most time.','المحاضرات بالترتيب من 1 لـ 7، وكل محاضرة معاها الشيت بتاعها في نفس اليوم. الـ graphs والـ machines (محاضرات 4 لـ 7) كانوا أكتر من نص الفاينال اللي فات، فواخدين أكبر وقت.',[
 ('Logic','جداول الصدق والترجمة وتشخيص الأعطال',2,2.75,['lec1','sheet1','prac2'],'True or false and choices. It was heavy in the midterm.'),
 ('Proofs and induction','الـ induction عليه 6 والـ proof عليه 4',1,2.5,['lec2','sheet2'],'Induction 6 marks, proof 4 marks. Learn the template by heart.'),
 ('Sets and relations','المجموعات والعلاقات',2,1.75,['lec3','sheet3'],'Short questions with a reason.'),
 ('Graph basics','يعني إيه graph و degree و bipartite و isomorphism',1,2,['lec4','sheet4'],'You need these words for every graph question.'),
 ('Paths, connectivity, trees','المسارات والاتصال والأشجار',1,1.5,['lec5','sheet5'],'The directed graph question was 6 marks.'),
 ('Kruskal, Prim, Dijkstra','أهم 6 درجات سهلين: جدول وخطوات ثابتة',1,2,['lec6','sheet6'],'One weighted graph gave 6 marks. Same steps every time.'),
 ('Machines and Turing','10 درجات في سؤال واحد',1,2.5,['lec7','sheet7'],'State table, trace and tape: 10 marks in the last final.'),
 ('Past exams','حل الفاينال القديم بالوقت كأنك في اللجنة',1,5,['final25','mids','quizzes','suggest'],'Solve the final in 3 hours without looking, then correct it.'),
 ('Last night','ورقة المراجعة بس، ونام بدري',1,1.75,['proofs','method','ideas','rules'],'Every proof, how to solve any question, the revision sheet and one quiz.')]),
'mobile':('Two days, solving first. Saturday: Chapters 1, 2 and 3 with Questions 1 to 4. Sunday: Chapters 4 and 5 with Questions 5 and 6, then the mock finals.','يومين والحل أهم حاجة. السبت: Chapter 1 و 2 و 3 مع الأسئلة من 1 لـ 4. الأحد: Chapter 4 و 5 مع سؤال 5 و 6، وبعدهم امتحان تجريبي.',[
 ('How to solve anything','الست خطوات بتوع أي مسألة، وجدول الكلمات',1,.25,['method','solve','ideas'],'The same six moves work in every question. Read this first.'),
 ('Group 1: cells and capacity','الخلايا والـ cluster والسعة',1,1.75,['lec1','q1','sheet1'],'Midterm question 1. Easy marks when the steps are fixed.'),
 ('Group 2: interference and handoff','التداخل والـ handoff',1,2,['lec1b','q2'],'Two of the five midterm questions came from here.'),
 ('Group 3: Erlang','الـ trunking وجدول Erlang',1,1,['q3','sheet2'],'It came in the midterm and in Quiz 2.'),
 ('Group 4: path loss','ضعف الإشارة: free space و Hata',1,2,['lec2','q4','sheet3'],'Mostly substitution. Watch the units.'),
 ('Group 6, first half: GSM','الرسمة والقنوات والأرقام',1,1.75,['lec3','sheet4'],'Not in the midterm, so expect it. The drawing came in Quiz 2.'),
 ('Group 5: UMTS','الأكواد وعدد المستخدمين، أكتر جزء فيه مسائل',1,3.25,['lec4','q5','sheet5'],'The chapter with the most calculation questions, and it was not in the midterm.'),
 ('Group 6, second half: LTE','الـ resource block والسرعات و IFFT',1,2,['lec5','q6'],'There is no sheet for it, so solve every type on the page.'),
 ('Mock final and real exams','امتحان تجريبي، وبعده الميدتيرم والكويزات',1,2.75,['midterm','quiz1','quiz2','suggest'],'<a href="#exams">Mock 1</a> first: 40 marks, four large questions. Then the real papers: the lecturer repeats lecture examples with the same numbers.'),
 ('Last night and the morning','ورقة المراجعة والرسومات التلاتة',1,.75,['rules','sum1','sum2','sum3','sum4','sum5','morning'],'Draw GSM, UMTS and LTE once from memory, then sleep.')]),
'energy':('Lectures in order, skipping transformers. Follow the published marks: induction 14, magnetism 10, synchronous 8, DC 8.','المحاضرات بالترتيب من غير الـ transformers. وامشي على توزيع الدرجات: induction 14، magnetism 10، synchronous 8، DC 8.',[
 ('Magnetic circuits','الدواير المغناطيسية: 10 درجات بخطوات ثابتة',1,2.5,['lec1','sheet1'],'10 marks with hysteresis and Faraday, and the same six steps.'),
 ('Hysteresis and Faraday only','من المحاضرة دي الجزئين دول بس',1,.5,['lec2'],'Stop when the ideal transformer starts.'),
 ('Induction machine','أكبر جزء في الامتحان',1,4,['lec4','sheet6'],'14 marks. The full question and two drawings.'),
 ('IM tests and starting','اختبارات الموتور والـ starting',1,1.5,['lec5'],'Part of the same 14 marks.'),
 ('Synchronous machine','نفس السؤال كل سنة',1,2.5,['lec6','sheet9'],'8 marks: the same four steps every year.'),
 ('DC machine','رسمة + معادلة تربيعية',1,2,['lec7'],'8 marks, some of them for a drawing.'),
 ('Quizzes and midterms','تدريب سريع على كل فكرة',2,2.75,['quizzes','mids'],'Three models of each quiz: quick practice.'),
 ('Three past finals','حل كل فاينال بالوقت',1,7.25,['final23','final24','final25'],'The best preparation: the pattern hardly changes.'),
 ('Last night','الرسومات والقوانين',1,2.25,['suggest','plan','ideas','rules'],'One practice final, then the drawings from memory.')]),
'cv':('Lectures in order, 1 to 7, then the sheets and past exams. Vision has nine days, so Lectures 5, 6 and 7, which have the calculations, get a second round.','المحاضرات بالترتيب من 1 لـ 7، وبعدين الشيتات والامتحانات القديمة. Vision واخدة 9 أيام، فالمحاضرات 5 و 6 و 7 اللي فيهم الحسابات ليهم مراجعة تانية.',[
 ('Image basics','أساسيات الصورة',2,1,['lec1'],'Short questions.'),
 ('Filters','الفلاتر والـ convolution بالإيد',2,2,['lec2'],'Convolution by hand and which filter for which noise.'),
 ('Pyramids and Fourier','الأهرامات والـ Fourier والـ aliasing',2,1.75,['lec3'],'Aliasing and the two pyramids.'),
 ('Edges, Hough, Harris','الحواف والخطوط والأركان',1,3.5,['lec4'],'Sobel, Canny, Hough and Harris were all in the midterm.'),
 ('SIFT, ORB, matching','إزاي نلاقي نفس النقطة في صورتين',1,1.5,['lec5'],'Ratio test and Hamming distance are quick marks.'),
 ('Homography and camera','مصفوفة H والكاميرا والألوان',1,2.5,['lec6'],'Apply H, count DoF, RANSAC, white balance.'),
 ('CNNs and evaluation','حساب الـ parameters والـ output والـ precision',1,3,['lec7'],'Output size, parameters, softmax, precision and recall.'),
 ('Sheets 7 and 8','أهم شيتات للفاينال',1,4,['sheet78'],'The two sheets for the lectures after the midterm.'),
 ('All sheets','باقي الشيتات والتصميم',2,10.25,['weeks','sheet1b','sheet1a','sheet1c','oldsheets'],'Calculations first, then the design scenarios.'),
 ('Past exams','الميدتيرم والكويزات والأسئلة المقترحة',1,6,['past','spring25','suggest'],'The pipeline design question came this semester.'),
 ('Last night','القوانين والأفكار',1,3,['extra','ideas','rules'],'Rules, one quiz, and the short page on optical flow.')])}
# day: date, kind (full, short, exam, light), sessions (course, what, minutes, pages), Arabic note
S=lambda c,w,h,*p:(c,w,int(h*60),p)
# starts on Saturday 26 December; lessons in lecture order; Mobile and Vision get the most hours
DAYS=[
('2026-12-26','full',[S('discrete','Lecture 1: logic + Sheet 1',2.25,'lec1','sheet1'),S('discrete','Fault diagnosis sheet',.5,'prac2'),S('discrete','Lecture 2: proofs and induction',1.5,'lec2'),S('discrete','Sheet 2: proofs and induction',1,'sheet2'),S('mobile','Chapter 1a: cells and clusters',1.25,'lec1')],'أول يوم: المحاضرة 1 و 2 بالترتيب. احفظ شكل الـ induction كلمة كلمة، وابدأ Mobile بهدوء.'),
('2026-12-27','full',[S('discrete','Lecture 3: sets and relations + Sheet 3',1.75,'lec3','sheet3'),S('discrete','Lecture 4: graph basics + Sheet 4',2,'lec4','sheet4'),S('discrete','Lecture 5: paths and trees + Sheet 5',1.5,'lec5','sheet5'),S('mobile','Sheet 1: cells and capacity',1.25,'sheet1')],'النهارده بداية الـ graphs. حل بإيدك على ورق.'),
('2026-12-28','full',[S('discrete','Lecture 6: Kruskal, Prim, Dijkstra + Sheet 6',2,'lec6','sheet6'),S('discrete','Lecture 7: machines and Turing + Sheet 7',2.5,'lec7','sheet7'),S('mobile','Chapter 1b: interference, handoff, trunking',1.25,'lec1b'),S('discrete','Question ideas: keywords and steps',.75,'ideas')],'كده خلصت منهج Discrete كله. سؤال الـ machines عليه 10 درجات: اتمرن لحد ما تعمله من غير غلط.'),
('2026-12-29','full',[S('discrete','Fall 2025 final with a timer, then correct it',2.5,'final25'),S('discrete','Midterms and quizzes',1.75,'mids','quizzes'),S('discrete','Suggested questions',.75,'suggest'),S('discrete','Revision sheet, question ideas, one quiz',1,'rules','ideas','quiz')],'حل الفاينال بالوقت كأنك في اللجنة، والموبايل بعيد عنك النهارده. ونام بدري.'),
('2026-12-30','exam',[S('mobile','Sheet 2: handoff and Erlang',1.5,'sheet2')],'بعد الامتحان ارتاح كام ساعة، وبعدين كمل Mobile بهدوء.'),
('2026-12-31','light',[],'يوم راحة.'),
('2027-01-01','light',[],'يوم راحة.'),
('2027-01-02','full',[S('mobile','How to solve any question: six moves and key words',.25,'method','solve','ideas'),S('mobile','Chapter 1a: cells and clusters, the Must parts first',.75,'lec1'),S('mobile','Group 1, then Sheet 1: 1.1 and 1.3',1,'q1','sheet1'),S('mobile','Chapter 1b: interference, handoff, trunking',1,'lec1b'),S('mobile','Group 2, then Sheet 1: 1.7 and 1.9',1,'q2','sheet1'),S('mobile','Group 3: Erlang, then Sheet 2: 2.5 and 2.7',1,'q3','sheet2','sum1'),S('mobile','Chapter 2: free space, log-distance, Hata',.75,'lec2'),S('mobile','Group 4, then Sheet 3: 3.1, 3.3 and 3.5',1.25,'q4','sheet3'),S('mobile','Chapter 3: GSM, the drawing and the numbers',1.25,'lec3'),S('mobile','Sheet 4, then draw GSM from memory',.5,'sheet4')],'النهارده Chapter 1 و 2 و 3. ابدأ بالأجزاء اللي عليها Must، وحل على ورق. المواعيد مفيهاش وقت الأكل، فزود ساعة. لو اتأخرت سيب Sheet 4 لبكرة.'),
('2027-01-03','full',[S('mobile','Chapter 4: UMTS and WCDMA',1.5,'lec4'),S('mobile','Group 5, then Sheet 5: 4.1, 4.3, 4.5, 4.9 and 4.13',1.75,'q5','sheet5'),S('mobile','Chapter 5: LTE',1,'lec5'),S('mobile','Group 6: GSM and LTE numbers',1,'q6'),S('mobile','Mock final 1: 40 marks, then read why each wrong part is wrong',1.5,'exams','mock'),S('mobile','Correct it and solve the types you missed',.5,'solver'),S('mobile','Midterm, both quizzes and suggested questions',.75,'midterm','quiz1','quiz2','suggest'),S('mobile','Draw GSM, UMTS and LTE, read the revision sheet, then sleep',.75,'rules','morning')],'أهم يوم: Chapter 4 و 5 مدخلوش الميدتيرم، فمتوقع ييجوا في الفاينال. ابدأ 9 الصبح عشان تنام بدري. لو الوقت ضاق شيل الأسئلة المقترحة، بس متشيلش Group 5.'),
('2027-01-04','exam',[S('energy','Lecture 1: magnetic circuits',1.25,'lec1'),S('energy','Lecture 2: hysteresis and Faraday only',.5,'lec2')],'ارتاح بعد الامتحان، وبعدين ابدأ Energy بهدوء.'),
('2027-01-05','full',[S('energy','Sheets 1 and 2: magnetism',1.25,'sheet1'),S('energy','Lecture 4: induction machine',1.75,'lec4'),S('energy','Sheets 6, 7 and 8: induction machine',2.25,'sheet6')],'الـ induction عليه 14 درجة. اكتب خطوات السؤال على ورقة.'),
('2027-01-06','full',[S('energy','Lecture 5: IM tests and starting',1.5,'lec5'),S('energy','Lecture 6: synchronous machine',1.5,'lec6'),S('energy','Sheet 9: synchronous machine',1,'sheet9'),S('energy','Lecture 7: DC machine',2,'lec7')],'كده قفلت المنهج كله. بكرة الفاينالات.'),
('2027-01-07','full',[S('energy','Quizzes, all models',1.5,'quizzes'),S('energy','Fall 2023 final, rules open',2.25,'final23'),S('energy','Fall 2024 final with a timer',2.5,'final24')],'تاني فاينال بالوقت ومن غير مساعدة.'),
('2027-01-08','full',[S('energy','Fall 2025 final with a timer, then correct it',2.5,'final25'),S('energy','Midterms',1.25,'mids'),S('energy','Suggested practice final',1.25,'suggest'),S('energy','Marks plan, revision sheet, all drawings',1,'plan','rules','ideas')],'ارسم كل الرسومات مرة أخيرة وبالأسماء، ونام بدري.'),
('2027-01-09','exam',[S('cv','Lecture 1: image basics',.75,'lec1'),S('cv','Lecture 2: filters',1.75,'lec2')],'فاضل مادة واحدة. ارتاح شوية وابدأ.'),
('2027-01-10','full',[S('cv','Lecture 3: pyramids and Fourier',1.75,'lec3'),S('cv','Weekly sheets 1 to 3',1.25,'weeks'),S('cv','Lecture 4: edges and Canny',2,'lec4'),S('cv','Lecture 4: Hough and Harris by hand',1.5,'lec4')],'دول دخلوا الميدتيرم، فهتلاقيهم أسهل. احسب كل مثال بإيدك.'),
('2027-01-11','full',[S('cv','Lecture 5: SIFT, ORB and matching',1.5,'lec5'),S('cv','Weekly sheets 4 to 6',1.75,'weeks'),S('cv','Lecture 6: homography, camera and light',2.5,'lec6')],'لو سؤال وقف معاك ارجع للمحاضرة على طول.'),
('2027-01-12','full',[S('cv','Lecture 7: CNNs and evaluation',3,'lec7'),S('cv','Sheet 7',2,'sheet78'),S('cv','Older sheets',1.5,'oldsheets')],'أهم محاضرة في الفاينال. احسب كل مثال بإيدك.'),
('2027-01-13','full',[S('cv','Sheet 8',2,'sheet78'),S('cv','Practice Sheet 1: calculations',2.25,'sheet1b'),S('cv','Practice Sheet 1: 40 choices',1.5,'sheet1a')],'كده خلصت كل المحاضرات. النهارده شيتات بس.'),
('2027-01-14','full',[S('cv','Pipeline design scenarios',2,'sheet1c'),S('cv','This semester: midterm and quizzes',2,'past'),S('cv','Optical flow and segmentation, short read',.5,'extra'),S('cv','Number drills',1,'drill')],'حل الأول وبعدين افتح الإجابة.'),
('2027-01-15','full',[S('cv','Spring 2025: midterm and quizzes',2,'spring25'),S('cv','Second round: Lectures 5, 6 and 7 calculations',2,'lec5','lec6','lec7'),S('cv','Question ideas: keywords and steps',1,'ideas')],'المراجعة التانية للحسابات: من غير ما تبص على الحل.'),
('2027-01-16','full',[S('cv','Suggested questions with a timer',2,'suggest'),S('cv','Second round: filters, edges, Hough and Harris',1.5,'lec2','lec4'),S('cv','Redo what you got wrong in Sheets 7 and 8',1.5,'sheet78','sheet1b')],'ركز على اللي غلطت فيه بس.'),
('2027-01-17','light',[S('cv','Revision sheet and one quiz',1.5,'rules','quiz'),S('cv','Formulas and steps from memory',1,'rules','ideas')],'آخر مراجعة. ورقة المراجعة قبل النوم وبس.'),
('2027-01-18','exam',[],'آخر امتحان. بالتوفيق!')]
# lecture: priority of each ## part in order (1 must, 2 important, 3 extra), then what you must be able to do
PRIO={
'discrete':{'lec1':('3311121322323','Build a truth table and read tautology or equivalent from it|Write converse, inverse and contrapositive|Turn an English sentence into symbols|Find the broken part from the observations'),
'lec2':('2211','Write a full induction proof, five lines|Prove by contraposition and by contradiction|Simplify with the laws, reach DNF or CNF'),
'lec3':('3221221','Test reflexive, symmetric, antisymmetric, transitive|Union, intersection, difference, complement|Size of a power set and of a product'),
'lec4':('2231121311','Handshake theorem|Adjacency and incidence matrix|Isomorphic or not, with the reason|Bipartite or not, with the two sets'),
'lec5':('2121','Strongly or weakly connected, with the reason|Full m-ary tree formulas|Count paths with the power of the matrix'),
'lec6':('221121332','Kruskal table with the rejected edges|Prim table|Dijkstra table with the paths'),
'lec7':('3131122','State table and state diagram, both ways|Trace an input and write the output|Run a Turing machine on a tape')},
'mobile':{'lec1':('3112','N, D and the frequency reuse [[N و D وإعادة استخدام التردد]]|Capacity of a city from start to end [[سعة مدينة من الأول للآخر]]|Channels in each cell [[القنوات في كل خلية]]'),
'lec1b':('1121','Smallest N from S/I in dB [[أصغر حجم مجموعة N من S/I بالـ dB]]|Handoff time and margin [[وقت النقل والهامش]]|Number of users with Erlang B [[عدد المستخدمين بـ Erlang B]]|Sectoring against splitting [[الفرق بين القطاعات وتقسيم الخلايا]]'),
'lec2':('2311223','Free space loss and received power in dBm [[فقد الفراغ الحر والقدرة المستقبَلة بالـ dBm]]|Log-distance model, find n or d [[نموذج لوغاريتم المسافة: هات n أو d]]|FDMA, TDMA, CDMA in a table [[الفرق بين FDMA و TDMA و CDMA في جدول]]'),
'lec3':('1112213','Draw GSM with the interfaces [[ارسم GSM بالوصلات]]|Slot, frame and rate numbers [[أرقام الفترة والإطار والسرعة]]|Channel types: what each one does [[أنواع القنوات وشغل كل واحدة]]|IMSI, MSISDN, LAI parts [[أجزاء IMSI و MSISDN و LAI]]'),
'lec4':('21111222','Processing gain and number of users [[كسب المعالجة وعدد المستخدمين]]|Spread, add and despread by hand [[انشر واجمع وفك بإيدك]]|OVSF code tree [[شجرة أكواد OVSF]]|Draw UMTS with the interfaces [[ارسم UMTS بالوصلات]]|HSDPA throughput [[سرعة HSDPA]]'),
'lec5':('3111','Draw LTE with X2 and S1 [[ارسم LTE بـ X2 و S1]]|Resource blocks and the peak rate [[كتل الموارد وأقصى سرعة]]|OFDM blocks and the job of the cyclic prefix [[مربعات OFDM وفايدة الـ cyclic prefix]]')},
'energy':{'lec1':('2111','The table l, A, B, H, Hl|Fringing and stacking factor|Two loops with the flux divided'),
'lec2':('113','Draw the hysteresis loop and name the three points|Induced voltage from a flux graph'),
'lec3':('','Not in the final. Skip it unless you have free time'),
'lec4':('211','The full question: from slip to efficiency and torque|Draw the equivalent circuit with names|Draw the power flow'),
'lec5':('1','Parameters from the blocked rotor and no-load tests|Starting: slip is 1|All losses equal'),
'lec6':('','Excitation voltage and power angle|Same excitation, new power angle|Generator against motor signs|Maximum power and torque'),
'lec7':('1','Shunt motor with the quadratic|Draw shunt and series with every name|Lap and wave constants')},
'cv':{'lec1':('31222333','Size in the image from the pinhole rule|Sampling against quantization|Which colour space and why'),
'lec2':('2112213','One output pixel by hand|Median against Gaussian: which noise|Cost of a separable filter|Unsharp masking'),
'lec3':('311323133','Aliasing and the Nyquist rule|Gaussian and Laplacian pyramid|What the Fourier picture shows'),
'lec4':('231113','Sobel size and direction|Canny steps on numbers|Hough votes|Harris R and its sign'),
'lec5':('22121223','The four SIFT ideas and 128|Hamming distance|Ratio test, accept or reject'),
'lec6':('112113221323','Apply H to a point|When one homography is valid|RANSAC steps|Focal length and field of view|Gamma: average in light'),
'lec7':('32221211131123','Output size and parameters|Softmax and cross-entropy|Read the train and validation curves|Precision and recall, and which matters')}}
# which part of the lecture each question at its end asks about
QPART={'cv':{'lec1':'1 6 6 5','lec2':'2 4 6 1 6','lec3':'2 3 5 7 5','lec4':'3 4 3 1 5 5','lec5':'2 4 3 5','lec6':'1 3 1 5 7 9 6','lec7':'2 9 9 11 11 11 13'},'energy':{'lec1':'1 2 1 3 2','lec2':'1 1 2 2','lec4':'1 1 3 1 1','lec5':'1 1 1 1','lec7':'1 1 1 1 1'}}
# the plan of a subject was made again on this day: older sessions that were not done are not missed ones
RENEWED={'mobile':'2027-01-02'}
# days that do not start at the usual time of their kind (FROM in app.js)
START={'2027-01-03':'09:00'}
KIND={'full':'Full day','short':'Short day','light':'Light day','exam':'Exam day'}
# lesson: [(lang, id, title, channel)...]. First Arabic and first English are the main pair
A,E='ar','en';HG='Dr. Ahmed Hagag';MH='Mayada Hadhoud';SF='SawFin Mathematics';FP='First Principles of Computer Vision';MF='MAFarooqi';SR='Electricity And Energy, Mohamed Serry';PE='Electrical PE Review'
VID={
'cv':{'lec1':[(A,'oahfP8JH_hE','Image Processing Lecture 1, part 2',MH),(E,'_EhY31MSbNM','Pinhole and Perspective Projection',FP),(A,'A7TAIe-O_KQ','Image Processing Lecture 1, part 1',MH)],
'lec2':[(E,'C_zFhWdM4ic','How Blurs and Filters Work','Computerphile'),(A,'8-bTUZ4EM-0','Image Processing Lecture 3: Smoothing',MH),(E,'tJ7KsR98BLY','Lecture 3.4: Image Filtering','UCF CRCV'),(A,'03RjuOeUOkU','Lecture 2: Basic Concepts (convolution)',MH),(A,'4lGDQPY_Sos','Lecture 2: Pixel Brightness Transformation',MH)],
'lec3':[(E,'YFZsxY_2_l4','Sampling Theory and Aliasing',FP),(A,'EceZJDutel0','Image Filtering in the Frequency Domain','Mechatronics Engineering'),(E,'6GeNyXedmTA','Fourier Transform in Image Processing','Coursesteach')],
'lec4':[(E,'sRFM5IEqR2w','Canny Edge Detector','Computerphile'),(E,'Z_HwkG90Yvw','Corner Detection',FP),(A,'sVPXQAlxKVw','Harris Corner Detector',MH),(E,'4zHbI-fFIlI','How Hough Transform works','Thales Sehn Körting'),(A,'XbMwMQN6qus','Hough Transform',MH),(A,'n_0Sq28tSks','Edge Detection, part 2',MH),(A,'WE5lt0pwvA8','Edge Detection, part 3',MH)],
'lec5':[(A,'90uMWr68yTk','SIFT Descriptor',MH),(E,'KgsHoJYJ4S8','Overview, SIFT Detector',FP)],
'lec6':[(A,'xMy8ebs1Cg0','Panorama, stitching, RANSAC, homography','Ahmed ibrahim'),(E,'l_qjO4cM74o','Computing Homography',FP),(E,'9D5rrtCC_E0','RANSAC in 5 minutes','Cyrill Stachniss')],
'lec7':[(E,'dNrzArD6lQs','CNN numericals: output size and parameters','Learn with Dr. Jyoti'),(E,'8d3JbbSj-I8','Precision, Recall and F1 Score Intuitively Explained',"Scarlett's Log"),(A,'dvR_W3hyLZQ','CNN Introduction, part 1',MH),(E,'7pK6agdVnuA','Convolutional Networks (CNNs) Explained','Just-Known'),(A,'rFpaIXclMGU','CNN Introduction, part 2',MH),(A,'Rw6T6cI6xII','KNN Classifier',MH)]},
'discrete':{'lec1':[(A,'dOZ6Bam4Bks','Propositional Logic, basic concepts',HG),(E,'AVl3wK2yTEc','Propositional Logic: The Complete Crash Course','TrevTutor'),(A,'-BxvBFJaN6E','Compound Propositions',HG),(A,'xCDQHgDQEUk','Applications of Propositional Logic',HG)],
'lec2':[(A,'E8KWOSBQSuE','Mathematical Induction, part 1',HG),(E,'ZJeBDVMbhJE','Proof Using Mathematical Induction','SawFin Mathematics'),(A,'MipjqNYp3T4','Propositional Equivalences',HG),(A,'BAfbs5N4uC8','Proof Techniques',HG)],
'lec3':[(A,'jXHDsYVrhlY','Relations, part 1',HG),(E,'uGxPGT6boYQ','Properties of Relations',SF),(A,'1FEEjRCWo6E','Sets, part 1',HG),(A,'iSuD96uQ2zU','Set Operations',HG)],
'lec4':[(A,'WK4idVI5cEY','Graph Isomorphism, part 1',HG),(E,'Ymb2qaVgN58','Graph Isomorphisms',SF),(A,'UCzM5h7lHEM','Graph Terminology',HG),(A,'5xwZvKpX-Ig','Special Simple Graphs',HG),(A,'Z0hrHEw-eNg','Representing Graphs',HG)],
'lec5':[(A,'hlkqcMGhpRA','Connectivity, part 1',HG),(E,'KU6eIhrxM4A','Trees',SF),(A,'NxAVSHl9eNo','Connectivity, part 2',HG)],
'lec6':[(A,'QJ_MJm92XsQ','Kruskal algorithm','Rasmi Bakkar'),(E,'5Zq_Is25vf8',"Prim's and Kruskal's Algorithms",'MarbyMaths'),(E,'IdJpOaY99Hs',"Dijkstra's Algorithm",'TrevTutor')],
'lec7':[(A,'YzNMt0zpzWU','Theory of Computation 1: Intro to DFA','AbuFatimah Alali'),(E,'njzrUYrCK0w','Finite State Machines','TrevTutor'),(E,'PvLaPKPzq2I','Turing Machine, Introduction','Neso Academy')]},
'energy':{'lec1':[(A,'8KK2nCsbuqM','Magnetic circuit, part 1','studyU'),(E,'JtQIpy0n4TA','mmf, field strength, flux density, reluctance',MF)],
'lec2':[(A,'Zzo5W2r_BO8','Machines, chapters 1 and 2','MUST TEAM'),(E,'6MrybyV0K5c','B-H Curve and Magnetic Hysteresis','Engineering Devotion')],
'lec3':[(A,'8h3qVMZ5TfY','Transformer equivalent circuit','Ahmed Bassam Aziz'),(E,'xA6eMm1DLb4','Equivalent circuit of a real transformer',MF)],
'lec4':[(A,'VbOkwLYcCDU','Three phase induction motor equivalent circuit',SR),(E,'q7wcFOKD7Yg','Equivalent Circuit of Induction Motor','Future of EEE'),(A,'NVuWu_XGO8E','Solved problems on 3 phase induction motors',SR)],
'lec5':[(A,'kUi5OE0kTXQ','Losses and efficiency of the 3 phase motor',SR),(E,'DQbOOeCtSlo','No Load and Locked Rotor Test with Examples',PE)],
'lec6':[(A,'86t5OlgD150','Synchronous generator equivalent circuit','عالم القوى الكهربية والجر الكهربى'),(E,'hfsfhsMyTss','How to solve a Synchronous Motor or Generator',PE)],
'lec7':[(A,'VtpgMO__azM','DC motor types and connections','Automation Work Time'),(E,'pnIWA7jJS9U','Separately excited DC generators',MF)]},
'mobile':{'lec1':[(E,'z5pb8MaoB7g','Numerical example: find S/I and the cluster size','ECIT Engineering'),(A,'x7wi4TQXKlU','Cellular Concepts, Frequency Reuse, Co-channel Interference','Fatma Alzahraa Alagery'),(E,'kilN06O7mwA','Cell Shape and Frequency Reuse','ECIT Engineering')],
'lec1b':[(E,'pzVTTSCFmEg','Trunking and Grade of Service','Ekeeda'),(A,'zVvlPtOPMhI','Handoff / Handover','د. عامر توفيق المرسومي'),(E,'9dLDP_RttHg','Grade of Service and trunking','Dr. Samy S. Soliman')],
'lec2':[(E,'serB4I59bC0','Okumura and Hata models, solved problems',"Prof. Barapate's Tutorials"),(A,'vXv3RqAa6LY','Mobile communication revision: propagation models','Mohamed hamdy'),(E,'SFIRXrvvXBQ','Large and small scale fading, path loss','Prof. Bruno Clerckx')],
'lec3':[(E,'XY8aKR9mdgU','GSM frame structure: slot, TDMA frame, hyperframe','Engineering Basics'),(A,'Rczu-zObvfw','GSM architecture','Telecom Tech'),(E,'y6GbB9Sp7xw','GSM','TELCOMA Global')],
'lec4':[(E,'XJ81CuujwYE','CDMA signal spreading: the very basics','Carl Oliver'),(A,'dI-cVnqhDJw','CDMA and 3G Explained','Mustafa S. Aljumaily'),(E,'dnPQySnSWN0','3G UMTS Network Architecture','Commsbrief')],
'lec5':[(E,'MaBkkiHvwUs','How to calculate LTE throughput and resource blocks','Sunil Kashyap'),(A,'aWSKQxJjo8c','LTE 4G Network Architecture','Omar abdelrahman'),(E,'dBwSoJH6Njk','4G LTE Network Architecture','Commsbrief')]}}

# the note of each day in English; the Arabic one is in DAYS
NOTE={
'2026-12-26':'First day: Lectures 1 and 2 in order. Learn the shape of an induction proof word by word.',
'2026-12-27':'Graphs start today. Solve by hand on paper.',
'2026-12-28':'This finishes Discrete. The machines question has 10 marks, so practise it until it is easy.',
'2026-12-29':'Solve the final with the timer as if you were in the hall, with the phone away. Sleep early.',
'2026-12-30':'Rest for a few hours after the exam, then go on with Mobile calmly.',
'2026-12-31':'A free day.',
'2027-01-01':'A free day.',
'2027-01-02':'Chapters 1, 2 and 3 today. Do the Must parts first and solve on paper. The times have no meals in them, so add about an hour. If you are late, leave Sheet 4 for tomorrow.',
'2027-01-03':'The most important day: Chapters 4 and 5 were not in the midterm, so expect them in the final. Start at 9 so you can sleep early. If time is short, drop the suggested questions, never Group 5.',
'2027-01-04':'Rest after the exam, then start Energy calmly.',
'2027-01-05':'The induction machine has 14 marks. Write its steps on one sheet of paper.',
'2027-01-06':'This finishes the Energy lectures. Tomorrow is for past finals.',
'2027-01-07':'The second final is with the timer and without help.',
'2027-01-08':'Draw every diagram one last time with its labels, and sleep early.',
'2027-01-09':'One subject is left. Rest a little, then start.',
'2027-01-10':'These topics were in the midterm, so they are easier. Calculate every example by hand.',
'2027-01-11':'If a question stops you, go back to the lecture at once.',
'2027-01-12':'The most important lecture for the final. Calculate every example by hand.',
'2027-01-13':'All lectures are finished. Today is only for sheets.',
'2027-01-14':'Solve first, then open the answer.',
'2027-01-15':'Second round of the calculations, without looking at the solution.',
'2027-01-16':'Work only on what you got wrong.',
'2027-01-17':'Last revision. Only the revision sheet before you sleep.',
'2027-01-18':'The last exam. Good luck!'}
