#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""听力题型策略 S15 数据生成器 → s15_listening.json"""
import json, io

def js(v): return json.dumps(v, ensure_ascii=False, separators=(',',':'))

R = lambda a,b,c:[a,b,c]
Q = lambda q,o,a,e:{"t":"c","q":q,"o":o,"a":a,"e":e}
B = lambda q,a,e:{"t":"b","q":q,"a":a,"e":e}

data = []

def L(n,tag,title,goal,why,rules,ex,pit,quiz,extra=None):
    d={"id":"L%02d"%n,"n":n,"tag":tag,"title":title,"goal":goal,"why":why,
       "rules":rules,"ex":ex,"pit":pit,"quiz":quiz}
    if extra:d["extra"]=extra
    data.append(d)

# 1 结构
L(1,"判据与定位","考试结构与 30 分钟节奏","说出听力硬约束，按 4 个 part 分配注意力。",
  "官方：4 parts、40 题、约 30 分钟、每题 1 分；答案只按顺序出现，录音只播一遍，题间留读题时间 `[S2 §Summary]`。配额 B 听力 6.5，训练线 23/40 来自官方 band 6.5 附近推断，半档线未公布。",
  [R("硬约束","4 parts / 40 题 / 约 30 分钟，每题 1 分；第一部分为日常对话，第四部分为学术独白 `[S2 §What's in the IELTS Academic Listening paper?]`","Part 1 两人对话 → Part 4 单人学术讲座"),
   R("只按顺序","题目答案按录音顺序出现，错过一题跟丢后面；题间停顿用来预读下一组 `[S2 §Types of question]`","Q5 没跟上，先放弃盯 Q6"),
   R("只播一遍","录音不重放；所有修补靠读题预判与上下文，不留空等重听","预读空格判断词性与单复数"),
   R("拼写与语法","答案须拼写正确；字数限制按各题型要求，超词判错 `[S2 §Types of question]`","NO MORE THAN TWO WORDS 超出即错")],
  [["The recording is played once only.","录音只播放一次 `[S2 §Summary]`；因此预读比事后补救重要。"],
   ["Answers must follow the order of the questions.","答案按题目顺序出现 `[S2 §Types of question]`；跟丢一题要立刻回到当前题号。"]],
  [R("边听边纠结上一题，结果连丢三题","听到不确定就放行，眼睛锁下一题题干","录音不重放，滞留会造成连锁失分（通识/推断）"),
   R("把推断的 band 线当作官方精确及格线","23/40 只作训练目标，官方仅公布整档平均值 `[S6 §Section band scores]`","半档线未公布，不外推（通识/推断）")],
  [Q("Academic Listening 的 part 数、题数与时长组合正确的是？",["4 parts / 40 题 / 约 30 分钟","3 parts / 40 题 / 约 30 分钟","4 parts / 30 题 / 约 25 分钟","5 parts / 40 题 / 约 40 分钟"],0,"官方 Summary：4 parts、40 题、约 30 分钟 `[S2 §Summary]`。"),
   Q("关于答案顺序与重放，正确的是？",["答案可能乱序，可重放一次","答案按顺序出现，录音只播一遍","答案按顺序出现，可重放一次","答案乱序且不重放"],1,"答案按题目顺序出现、录音只播一遍 `[S2 §Summary / §Types of question]`。")],
  extra="qtypes")

# 2 六类题型
L(2,"六类题型","听力 6 类官方题型速查","按官方题型名识别作答动作，不再混用策略。",
  "官方听力题型分为 Form/note/table/sentence completion、Multiple choice、Labelling a map/diagram/plan、Matching、Short-answer、Diagram/flow-chart completion 等 `[S2 §Types of question]`；本页按作答动作归类。",
  [R("填空类","Form / note / table / sentence completion：按字数限制写词或数字，须拼写正确 `[S2 §Question type 1]`","NO MORE THAN ONE WORD AND/OR A NUMBER"),
   R("选择类","Multiple choice：听前有选项，注意题干限定与偷换 `[S2 §Question type 2]`","3 选 1 / 题干含 NOT / EXCEPT"),
   R("配对类","Matching：把 speaker 与 statement / place 与 feature 对应，选项可复用 `[S2 §Question type 3]`","Who said what"),
   R("标签类","Labelling a map / diagram / plan：按方位或部件贴标签，答案顺序不一定同题序 `[S2 §Question type 4]`","map 题的 left / opposite to"),
   R("简答类","Short-answer questions：限词数内简答，通常为单词或短语 `[S2 §Question type 5]`","NO MORE THAN THREE WORDS"),
   R("流程图","Diagram / flow-chart completion：填流程节点，注意先后与被动 `[S2 §Question type 6]`","stage 2 → stage 3 的动词")],
  [["Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.","补全笔记，每空不超过两个词和/或一个数字 `[S2 §Question type 1]`。"],
   ["Label the diagram below.","给图表贴标签 `[S2 §Question type 4]`；先看方位参照。"]],
  [R("所有填空都按同一字数处理","每空单独核对 NO MORE THAN … 与 AND/OR 措辞","字数与数字限制按题面，不是通用规则（通识/推断）"),
   R("配对题默认选项只能用一次","按题面判断是否可复用，Matching 常见可复用","复用规则要看 instruction（通识/推断）")],
  [Q("题干写 NO MORE THAN TWO WORDS AND/OR A NUMBER，哪个答案最可能判错？",["12 King Street","twelve pounds","a large green backpack","both A and C"],2,"a large green backpack 超两词；AND/OR 结构下数字与词可组合 `[S2 §Question type 1]`，超词判错。"),
   Q("哪类题型最依赖方位词（left / opposite / next to）？",["Form completion","Labelling a map / plan","Matching","Short answer"],1,"地图/平面图标签题依赖方位表达 `[S2 §Question type 4]`。")],
  extra="qtypes")

# 3 预读
L(3,"判据与定位","预读三件事：字数、词性、关键词","把录前停顿变成定位优势。",
  "官方在每段录音前给出读题时间 `[S2 §Summary]`；预读不是翻译题干，而是确定答案形态与定位锚点。",
  [R("看字数","圈出 NO MORE THAN …，确认能否含数字、是否要求 AND/OR","TWO WORDS AND/OR A NUMBER"),
   R("判词性","空格前后决定填名词、形容词、动词还是数字；单复数要与前后一致","a ___ of water → 量词名词"),
   R("划锚点","专有名词、数字、年份、大写词通常原样读出，作定位锚；但题干同义改写仍会发生","Dr Smith / 15 May / Tuesday"),
   R("备改写","题干词与录音常不同义替换，预读时列 1–2 个同义候选","cost → fee / price / charge")],
  [["You will hear a conversation between a student and a librarian.","你将听到学生与图书管理员的对话；预读先锁定说话人身份。"],
   ["Write ONE WORD ONLY for each answer.","每空只写一个词 `[S2 §Question type 1]`；带连字符的词算一词（推断）。"]],
  [R("预读时逐字翻译题干，来不及看下一题","只做三件事：字数、词性、锚点，然后盯下一题","读题时间有限，翻译低效（通识/推断）"),
   R("听到题干原词就立刻写答案","等限定语（but / however / actually）出现再定","原词复现常是干扰，后面转折才是答案（通识/推断）")],
  [Q("预读时判断空格词性主要为了什么？",["凑字数","确保答案形式与录音一致、避免单复数错","翻译题干","背单词"],1,"词性/单复数判断帮助锁定答案形态（通识/推断）。"),
   B("官方听力每段录音前给出的时间，主要用来做什么？（填一个动词短语，如「预读题目」）",["预读题目"],"读题时间用于预读题目与预判，不是作答时间 `[S2 §Summary]`。")])

# 4 选择
L(4,"题型精讲","Multiple choice：题干限定与干扰项","识别偷换、范围错与先提后改。",
  "官方 Multiple choice 给出选项，考查对具体信息或整体理解的选择 `[S2 §Question type 2]`；干扰项常由原词复现 + 错误限定构成。",
  [R("先读题干","圈限定词：NOT / EXCEPT / mainly / purpose，决定选错还是选对","Which is NOT mentioned?"),
   R("原词陷阱","选项含录音原词但限定错（时间、人数、地点），不成立","booked Monday 但录音说 rescheduled to Friday"),
   R("先提后改","录音常先给一个答案再纠正；以最后修正为准","initially 20, actually 30"),
   R("整体题","main purpose / what do they agree 类要听完整段，不靠单词命中","主旨题放最后定")],
  [["Actually, it's been moved to the following Monday.","其实已改到下周一；先提日期被 actually 修正。"],
   ["Neither of them supports the proposal.","两人都不支持该提议；题干若问 who supports 则为 none。"]],
  [R("选项有原词就选","核对限定语与最后修正，再决定","原词复现是最常见干扰（通识/推断）"),
   R("看到 NOT 还按正向选","把 NOT/EXCEPT 圈出来，逐项排除","否定题干漏看直接选反（通识/推断）")],
  [Q("录音说 initially 20 participants, but we ended up with 30，问最终人数应选？",["20","30","20 或 30","无法判断"],1,"ended up with 为最终修正，选 30；先提后改是常见考点（通识/推断）。"),
   Q("题干含 NOT mentioned，正确选项是？",["录音明确提到的","录音未提到的","最长的选项","含原词的选项"],1," NOT 题要找未提及项，含原词多为干扰（通识/推断）。")])

# 5 配对
L(5,"题型精讲","Matching： speaker 与观点、地点与特征","先听后配，别在第一个词就下笔。",
  "官方 Matching 要求把说话人或地点与陈述配对 `[S2 §Question type 3]`；答案常分散在不同话轮，且表述经过改写。",
  [R("先扫选项","录音前读全部匹配项，抓每个项的独特词与限定","statement A mentions cost"),
   R("边听边记","每个 speaker 用缩写记 1–2 个关键词，不求写全","S1: cheap but far"),
   R("等话轮结束","说话人常自我修正或补充，配对应以完整话轮为准","first says convenient, then admits crowded"),
   R("复用规则","按 instruction 判断是否可重复；不确定就先填最确定的","每题只出现一次 vs 可用两次")],
  [["I was going to say the bus, but the train's far more reliable.","本想说公交，但火车可靠得多；修正后配 train。"],
   ["That was Mark's view, not Sarah's.","那是 Mark 的观点，不是 Sarah 的；归属题要听清人名。"]],
  [R("听到关键词立刻配对，后面不改","记关键词，等话轮结束再定","自我修正在配对题常见（通识/推断）"),
   R("把 speaker 的观点张冠李戴","紧盯人名与指代（he / she / they）","指代错位是高频错因（通识/推断）")],
  [Q("录音说 I was going to say the bus, but the train's far more reliable，最终倾向？",["bus","train","both","neither"],1,"but 后为修正，倾向 train（通识/推断）。"),
   Q("Matching 题中判断某观点归属，最关键的是？",["选项长度","人名与指代","用词难度","题目编号"],1,"归属题要听清人名与 he/she/they 指代（通识/推断）。")])

# 6 地图
L(6,"题型精讲","Labelling a map / plan：方位与参照物","用路线句法把方位词翻译成落点。",
  "官方 Labelling a map/diagram/plan 要求按录音给图标注 `[S2 §Question type 4]`；答案顺序可能与题号不同，须靠方位与参照物定位。",
  [R("先定朝向","看清图上 north 箭头与入口位置，统一左右基准","facing north → your left = west"),
   R("抓参照物","方位句 = 参照物 + 关系 + 目标；先定位已知建筑","opposite the library"),
   R("常见关系","next to / opposite / between / behind / at the end of / on your right","two doors down on the left"),
   R("拼写核对","落点后按题目词数写名称，专有名词注意拼写","Supermarket 拼错判错")],
  [["Go past the bank and it's on your right, just before the post office.","走过银行后在右手边、邮局前；用 before 定位。"],
   ["The car park is behind the building, not in front.","停车场在建筑后方而非前方；not in front 排除干扰。"]],
  [R("按自己习惯定左右，忽略图上朝向","先读 north 箭头和 facing 方向再判左右","左右基准错会整题反向（通识/推断）"),
   R("听到第一个地名就填","跟完整句，确认关系词与目标","先提的是参照物，目标是后面的名词（通识/推断）")],
  [Q("opposite the library 表示目标在？",["图书馆旁边","图书馆对面","图书馆后面","图书馆里面"],1,"opposite = 对面（通识/推断）。"),
   Q("地图题开始听前最先要确认的是？",["选项颜色","图上朝向与入口基准","字数限制","录音口音"],1,"先定朝向与参照基准，否则左右会反（通识/推断）。")])

# 7 填空与简答
L(7,"题型精讲","Completion 与 Short answer：字数、拼写、语法一致","把答案写成形，而不只是听对。",
  "官方填空与简答题均要求按字数限制作答且拼写正确 `[S2 §Question type 1 / 5]`；听对但超词或错形式同样失分。",
  [R("字数","逐空核对 NO MORE THAN ONE / TWO / THREE WORDS，注意 AND/OR A NUMBER","THREE WORDS 不含数字则需拼数词"),
   R("单复数","空格前 a / the / 动词决定单复数；录音常读清或靠上下文","a key → 单数 key"),
   R("拼写","专有名词、学科词、地址按常规拼写；不确定用最简正确形式","Restaurant 双音节易错"),
   R("简答","Short answer 多为实词短语，回答要能直接填入问句","What is the fee? → ￡20 / twenty pounds")],
  [["The deposit is two hundred and fifty pounds.","押金 250 镑；若限 ONE WORD AND/OR A NUMBER 可写 250。"],
   ["It's not the main library — it's the science library.","不是主图书馆而是科学图书馆；限定词 not 排除干扰。"]],
  [R("听对词就写，忽略词数","提交前数词数、看单复数","超词与形式错是失分大头（通识/推断）"),
   R("把数字写成超长短语","按 AND/OR A NUMBER 用阿拉伯数字最稳","数字形式按题面（通识/推断）")],
  [Q("题干 NO MORE THAN ONE WORD AND/OR A NUMBER，录音说 two hundred and fifty pounds，最稳妥写法？",["two hundred and fifty pounds","250","￡250 pounds","twenty-five pounds"],1,"数字与词可组合，用 250 最简稳妥（通识/推断）。"),
   Q("空格前是 a …，录音说 keys，正确写法更可能是？",["keys","key","the keys","key's"],1,"冠词 a 后接单数名词（通识/推断）。")])

# 8 数字日期
L(8,"专项技能","数字、日期与姓名拼写","高频失分点：连读、双写、口音。",
  "官方听力含大量数字、日期、人名与地址信息 `[S2 §What's in the IELTS Academic Listening paper?]`；这些是拼写与辨识的高频失分点。",
  [R("数字辨析","-teen 与 -ty 重音不同；13 / 30 靠重音与上下文","thirTEEN vs THIRty"),
   R("日期读法","the fifteenth of March / March the fifteenth 同义；写题按题面格式","15 March"),
   R("姓名拼写","录音会逐字母拼读；注意 double / hyphen","Smith vs Smyth, double l"),
   R("地址街道","Road / Street / Avenue / Drive 按录音原词写","King Street 不写 King Road")],
  [["It's double L in the surname — McLoughlin.","姓氏里是双 L；逐字母拼读要抓 double。"],
   ["The fifteenth, that's the 15th, not the fiftieth.","是 15 号不是 50 号；teen/ty 靠重音区分。"]],
  [R("thirteen / thirty 混写","抓重音位置并结合上下文（日期、金额）","teen/ty 是经典失分点（通识/推断）"),
   R("姓名凭拼写习惯猜","等逐字母拼读，记录 double / hyphen","姓名必须按录音拼写（通识/推断）")],
  [Q("录音说 double L，正确拼写提示是？",["一个 l","两个 l","没有 l","l 在词首"],1,"double L = 两个 l（通识/推断）。"),
   B("官方听力中数字、日期属于哪类高频信息？（填「拼写」或「理解」）",["拼写"],"数字日期是拼写与辨识高频失分点（通识/推断）。")])

# 9 口音
L(9,"专项技能","口音与连读：英、澳、美混听","官方录音含多种英语口音，需适应连读弱读。",
  "官方明确录音可能含英式、澳式、新西兰及北美等口音 `[S2 §What's in the IELTS Academic Listening paper?]`；连读与弱读会让单词边界消失。",
  [R("口音分布","Part 1–2 多为日常对话，后续含学术独白与多口音 `[S2 §What's in the IELTS Academic Listening paper?]`","澳音 / 英音 / 美音混用"),
   R("连读","相邻词连读成一个音块，靠语法预期切分","a lot of → alotta"),
   R("弱读","功能词（to / of / for）弱读，别当实词找","going to → gonna（口语体）"),
   R("练习法","同一段用不同口音各听一遍，写关键词而非逐词","听主旨→听细节→核对")],
  [["I'm going to meet her at about quarter past six.","going to 弱读、quarter past 连读；抓 about / six 锚点。"],
   ["The data were collected in a regional centre.","澳音 centre 拼写与美音 center 不同，按题面英式拼写。"]],
  [R("只练一种口音，考场遇到澳音就慌","三口音混听同一材料，建立音感","多口音为官方设定 `[S2]`（通识/推断）"),
   R("逐词听写卡在一个词就停","先抓关键词与主干，细节第二遍补","录音只播一遍，不能停（通识/推断）")],
  [Q("官方听力录音的口音特点是？",["只有英音","只有美音","含多种英语口音","口音由考生选"],2,"官方录音含多种英语口音 `[S2 §What's in the IELTS Academic Listening paper?]`。"),
   Q("连读 weak forms 主要影响哪类词？",["实义名词","功能词如 to / of / for","专有名词","数字"],1,"功能词常弱读，导致词界模糊（通识/推断）。")])

# 10 检查
L(10,"训练闭环","誊写与检查清单","把听对变成写对。",
  "官方听力在录音结束后另给转写答案时间（纸笔考试常见），机考以实际界面为准 `[S2 §Summary]`；无论形式，最终答案必须交上正确形式。",
  [R("先交确定项","不确定的先跳过，确保会做的都写清","空题永远错，猜测有概率"),
   R("四项复查","字数 / 单复数 / 拼写 / 大小写与格式","NO MORE THAN 数字限制优先"),
   R("格式","答案用大写或小写均可，但须清晰；数字用阿拉伯数字最稳","TRUE/False 类按题面"),
   R("不纠结","检查一遍即可，反复改易把对改错","第一直觉常更准（通识/推断）")],
  [["Write your answers on the answer sheet.","把答案写到答题纸 `[S2 §Summary]`；机考按界面输入。"],
   ["Check the word limit before you transfer.","誊写前先核对字数限制。"]],
  [R("留空等想起来","先写最可能答案，空题必错","交卷前无第二次播放（通识/推断）"),
   R("反复涂改把对改错","只做一轮四项复查，之后不轻易改","过度修改是常见失分（通识/推断）")],
  [Q("检查清单不包括哪项？",["字数限制","单复数","拼写","考试当天天气"],3,"天气与答案无关；应查字数、单复数、拼写、格式。"),
   Q("不确定的题最合理的处理？",["一直空着","先写最可能答案再检查","随便涂一个","放弃整段"],1,"先写最可能答案，空题必错（通识/推断）。")])

# 11 错因
L(11,"训练闭环","错因归因与提分路径","把每次错的题归到可修的动作。",
  "官方材料未给错因分类；以下为工作区原创的训练归因（通识/推断），用于把错题转成下一步动作。",
  [R("定位错","没跟住顺序 / 锚点没抓 → 练预读与专有名词定位","错题标 LOC"),
   R("形式错","听对但超词 / 单复数 / 拼写错 → 练四项复查","错题标 FORM"),
   R("干扰错","被原词复现 / 先提后改带偏 → 练限定语与修正信号","错题标 DIS"),
   R("语言错","连读 / 口音 / 词汇听不出 → 练多口音精听与词表","错题标 LANG")],
  [["I misspelled 'accommodation' although I heard it correctly.","听对但 accommodation 拼错，属 FORM 类错因。"],
   ["I picked the option with the exact word I heard, but it was the old plan.","选了含原词的旧方案，属 DIS 类错因。"]],
  [R("错题只记答案，不记归因","每道错题标 LOC/FORM/DIS/LANG 之一，定点练","无归因的复盘无效（通识/推断）"),
   R("所有错题都归为「粗心」","按四类拆开，分别配练习","粗心是结果不是原因（通识/推断）")],
  [Q("听对了词但写成复数导致失分，归为哪类错因？",["LOC","FORM","DIS","LANG"],1,"形式（拼写/单复数/字数）错归 FORM。"),
   Q("被先提后改的旧信息带偏，归为哪类？",["LOC","FORM","DIS","LANG"],2,"干扰项带偏归 DIS。")],
  extra="errors")

# 12 训练法
L(12,"训练闭环","精听、泛听与周训练安排","把策略变成可执行的每周动作。",
  "官方不建议具体训练法；以下为本工作区依据 W2–W8 计划设计的训练路径（通识/推断），不构成官方建议。",
  [R("精听","一段材料听 3 遍：抓主旨 → 补细节 → 对原文，标错因","每次 1 段，20 分钟"),
   R("泛听","不暂停听完整 part，练跟读与顺序感","每日 10 分钟多口音"),
   R("跟读","模仿连读弱读，改善语言类错因","影子跟读 5 分钟"),
   R("周节奏","W2–W4 主攻形式与定位，W5–W8 加配对与地图，W15+ 整套计时","与学习计划周次对齐")],
  [["Listen once for the main idea, then listen again for specific details.","第一遍抓主旨、第二遍抓细节；精听的标准流程（通识/推断）。"],
   ["Shadow the speaker to absorb connected speech.","影子跟读以吸收连读（通识/推断）。"]],
  [R("只做旧题不对原文","精听必须核对原文并标错因","不核对就不知道错在哪（通识/推断）"),
   R("一上来就整套模考","先分项补弱再合卷，避免固化错误","分项提升效率更高（通识/推断）")],
  [Q("精听第三遍最合理的动作是？",["再听一遍猜答案","对照原文标错因","换下一段","背单词"],1,"第三遍对原文、归因，是精听闭环（通识/推断）。"),
   Q("按计划，配对与地图专项应安排在？",["W1–W2","W5–W8","W20 之后","从不练"],1,"W5–W8 加强配对与地图（依据学习计划，通识/推断）。")])

# 附表
QTYPES=[
 ["Form / note / table completion","表格/笔记填空","具体信息","按题目顺序，需拼写正确，有字数限制 `[S2 §Question type 1]`","先判字数与词性，再抓锚点"],
 ["Multiple choice","选择题","具体信息 / 整体理解","按顺序，选项含原词干扰 `[S2 §Question type 2]`","圈限定语，等最后修正"],
 ["Matching","配对题","观点归属 / 特征对应","可能不按顺序，按题面判断复用 `[S2 §Question type 3]`","先扫选项，边听记关键词"],
 ["Labelling a map / diagram / plan","地图/图表标签","方位与部件","答案顺序可能不同 `[S2 §Question type 4]`","先定朝向，抓参照物"],
 ["Short-answer questions","简答题","具体信息","按顺序，有字数限制 `[S2 §Question type 5]`","实词短语，能填入问句"],
 ["Diagram / flow-chart completion","流程/图示填空","过程与顺序","按顺序，注意先后与被动 `[S2 §Question type 6]`","抓动词与阶段词"]]
DIRECTIONS=[
 ["opposite","在对面","The bank is opposite the library.","先找 library 再取对面"],
 ["next to / beside","紧邻","next to the post office","相邻，注意左右"],
 ["between A and B","在 A 与 B 之间","between the bank and the school","两参照物定位"],
 ["behind / in front of","在后 / 在前","behind the building","别把前后颠倒"],
 ["on your left / right","在你左 / 右","second on your right","以行进方向为准"],
 ["at the end of","在…尽头","at the end of the road","末端定位"]]
ERRORS=[
 ["LOC 定位错","跟丢顺序、锚点没抓","重练预读与专有名词定位","W2–W4"],
 ["FORM 形式错","超词/单复数/拼写错","四项复查清单","W2–W4"],
 ["DIS 干扰错","被原词复现/先提后改带偏","限定语与修正信号训练","W5–W8"],
 ["LANG 语言错","连读/口音/词汇听不出","多口音精听+词表","W5–W8"]]

extra_js = """
const QTYPES=%s, DIRECTIONS=%s, ERRORS=%s;
const QF=["全部","填空类","选择类","配对类","标签类","简答类"];let qf="全部";
window.EXTRA_BUTTONS_TMP=null;
window.EXTRA_VIEWS={
 qtypes:function(){
  const list=QTYPES.filter(r=>qf==="全部"||r[1].indexOf(qf.replace("类",""))>=0||r[0].toLowerCase().indexOf(qf.replace("类",""))>=0);
  let h='<div class="sec"><h2>官方听力 6 类题型速查 · '+list.length+' 类</h2><div class="sub">题型名称与规则依据 `[S2 §Types of question]`；定位要点为本页原创策略推断。</div>'+
   '<div class="chiprow">'+QF.map(t=>'<button class="chipbtn'+(t===qf?' on':'')+'" data-qf="'+esc(t)+'">'+esc(t)+'</button>').join("")+'</div>'+
   '<table><thead><tr><th>官方题型</th><th>中文对照</th><th>考查点</th><th>顺序/字数规则</th><th>定位要点（推断）</th></tr></thead><tbody>';
  list.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 },
 dir:function(){
  let h='<div class="sec"><h2>地图题方位表达 · '+DIRECTIONS.length+' 类</h2><div class="sub">方位词是原创整理（通识/推断），用于 Labelling a map/plan 题 `[S2 §Question type 4]`。</div>'+
   '<table><thead><tr><th>表达</th><th>含义</th><th>例句</th><th>定位动作</th></tr></thead><tbody>';
  DIRECTIONS.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 },
 errors:function(){
  let h='<div class="sec"><h2>错因归因表 · 4 类</h2><div class="sub">官方未给错因分类；本表为工作区原创归因（通识/推断），用于把错题转成动作。</div>'+
   '<table><thead><tr><th>错因</th><th>典型表现</th><th>归因动作</th><th>对应周次</th></tr></thead><tbody>';
  ERRORS.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 }
};
window.EXTRA_RENDER=function(type){
 const T={qtypes:["官方听力 6 类题型",QTYPES,["官方题型","中文对照","考查点","顺序/字数规则","定位要点"]],
          directions:["地图方位表达",DIRECTIONS,["表达","含义","例句","定位动作"]],
          errors:["错因归因表",ERRORS,["错因","典型表现","归因动作","对应周次"]]};
 const x=T[type];if(!x)return "";
 let h='<h3 class="blk">'+x[0]+' · '+x[1].length+' 条</h3><table><thead><tr>'+x[2].map(t=>'<th>'+t+'</th>').join("")+'</tr></thead><tbody>';
 x[1].forEach(r=>{h+='<tr>'+r.map(c=>'<td>'+esc(c)+'</td>').join("")+'</tr>';});
 return h+'</tbody></table>';
};
window.EXTRA_SEARCH=function(q){
 const out=[];
 QTYPES.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[0]+" · "+r[1],sub:"题型 · "+r[3],mode:"qtypes"});});
 DIRECTIONS.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[0]+" · "+r[1],sub:"方位 · "+r[2],mode:"dir"});});
 ERRORS.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[0]+" · "+r[1],sub:"错因 · "+r[2],mode:"errors"});});
 return out;
};
window.EXTRA_INIT=function(){
 document.addEventListener("click",function(e){
  const q=e.target.closest("[data-qf]");if(q){qf=q.dataset.qf;render();}
 });
};
window.afterRender=function(){
 const bar=document.querySelector("#extraBar");
 if(bar&&window.EXTRA_BUTTONS)bar.querySelectorAll("button").forEach(b=>b.classList.toggle("on",b.dataset.mode===st.mode));
};
""" % (js(QTYPES), js(DIRECTIONS), js(ERRORS))

cfg = {
 "key":"ielts-listening-v1","page_name":"听力题型策略","en_name":"Listening",
 "tab":"listening","brand_sub":"IELTS LISTENING STRATEGY · S15 · 12 讲",
 "data":data,"extra_js":extra_js,
 "hero_text":{
   "chapter":"按官方 6 类题型逐讲拆解，先立字数与顺序判据，再练预读定位，最后落到错因闭环。",
   "qtypes":"官方 6 类听力题型与顺序、字数、复用规则一表对照。",
   "dir":"地图题高频方位表达，先定朝向再抓参照物。",
   "errors":"四类原创错因归因，把每道错题转成一个可修动作。"},
 "hero_default":"配额 B 听力 6.5；本页练 6 类官方题型的字数、顺序与预读定位，不作 band 级断言。",
 "hero_pills":["12 讲 + 3 附录","6 类官方题型","地图方位表","错因归因","多口音提示","原创非真题"],
 "extra_buttons":[
   {"mode":"qtypes","label":"6 类题型","title":"官方题型与顺序、字数规则速查"},
   {"mode":"dir","label":"地图方位表","title":"高频方位表达与例句"},
   {"mode":"errors","label":"错因归因","title":"四类错因与对应动作"},
   {"mode":"chapter","label":"返回章节","title":"回到逐讲内容"}],
 "footer_note_html":'<div class="note"><strong>九 Tab 站点：</strong>本页是「听力题型策略」标签页；总览 <code>index.html</code> 另有发音、语法、对话、词汇、阅读、写作、口语、每周试题标签。各页进度独立存于浏览器本地。</div>',
 "footer_rules_html":'''
 <li>本页全部规则、例句、判据与练习题由本学习工作区<strong>原创编写</strong>；<strong>不是官方真题、不是官方题型解析、不是官方评分细则</strong>。所有录音片段描述均为自拟，不来自任何真实考题。本页无音频文件，朗读用浏览器 TTS。</li>
 <li>官方依据：听力 4 parts / 40 题 / 约 30 分钟 / 每题 1 分 / 6 类题型 / 答案按顺序 / 录音只播一遍 <code>[S2 §Summary / §What's in the IELTS Academic Listening paper? / §Types of question]</code>；含多种英语口音 <code>[S2 §What's in the IELTS Academic Listening paper?]</code>；band 6 ≈ 23/40 等整档平均值 <code>[S6 §Section band scores]</code>。</li>
 <li>「预读三件事」「错因四类」「训练周节奏」「23/40 训练线」均为<strong>备考策略推断（通识/推断）</strong>，不是官方建议；半档线未公布，本页不作 band 级断言。</li>
 <li><strong>无真题集与官方音频</strong>，本页不能替代 W15–W20 的完整计时模考。进度存浏览器本地，<strong>与工作区题库 due 队列是两套独立机制</strong>。</li>
''',
 "footer_sources_html":'''
 <li><a href="https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-listening" target="_blank" rel="noopener">S2 · Listening test format</a> · <a href="https://ielts.org/scores" target="_blank" rel="noopener">S6 · IELTS scoring in detail</a></li>
 <li><a href="https://ielts.org/news-and-insights/updates-to-ielts-test-delivery" target="_blank" rel="noopener">S7 · Updates to test delivery</a></li>
'''
}
io.open('s15_listening.json','w',encoding='utf-8').write(json.dumps(cfg,ensure_ascii=False,separators=(',',':')))
print('s15 data ok: lessons',len(data),'remaining objective',sum(len(d['quiz']) for d in data))
