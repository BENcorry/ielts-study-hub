#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""写作题型策略 S16 数据生成器 → s16_writing.json"""
import json, io

def js(v): return json.dumps(v, ensure_ascii=False, separators=(',',':'))
R = lambda a,b,c:[a,b,c]
Q = lambda q,o,a,e:{"t":"c","q":q,"o":o,"a":a,"e":e}
B = lambda q,a,e:{"t":"b","q":q,"a":a,"e":e}

data=[]
def W(n,tag,title,goal,why,rules,ex,pit,quiz,extra=None):
    d={"id":"W%02d"%n,"n":n,"tag":tag,"title":title,"goal":goal,"why":why,
       "rules":rules,"ex":ex,"pit":pit,"quiz":quiz}
    if extra:d["extra"]=extra
    data.append(d)

W(1,"判据与结构","考试结构与四项评分标准","说出写作硬约束，理解四项标准名称与 Task 2 双倍权重。",
  "官方：Task 1 ≥150 词 + Task 2 ≥250 词、共 60 分钟、Task 2 贡献更大；两项分别按四项标准评分，官方页面公布标准名称 `[S4 §Academic Writing / §Marking]`。官方 band descriptors 的具体等级描述未登记，本页不作 band 级断言。",
  [R("时间与字数","Task 1 建议 20 分钟 ≥150 词，Task 2 建议 40 分钟 ≥250 词；字数不足会扣分 `[S4 §Academic Writing]`","150 / 250 是官方最低字数要求"),
   R("四项标准","Task 1 按 Task Achievement、Coherence and Cohesion、Lexical Resource、Grammatical Range and Accuracy 评；Task 2 用同样四项但 Task Achievement 换为 Argument 相关 `[S4 §Marking]`","四项名称引自官方，具体等级描述未登记"),
   R("Task 2 权重","Task 2 分数对总分影响大于 Task 1，官方评分中 Task 2 权重加倍 `[S4 §Marking]`","时间应向 Task 2 倾斜（20/40 为策略建议）"),
   R("机考变化","2026 年中起雅思全面机考，部分市场写作可选纸笔 `[S7]`","打字速度纳入备考")],
  [["You should spend about 20 minutes on Task 1 and 40 minutes on Task 2.","官方建议 Task 1 约 20 分钟、Task 2 约 40 分钟 `[S4 §Academic Writing]`。"],
   ["Task 2 contributes twice as much as Task 1 to the Writing score.","Task 2 对写作分贡献是 Task 1 的两倍 `[S4 §Marking]`。"]],
  [R("把时间平均分配给两篇","按 20/40 倾斜 Task 2（策略推断）","Task 2 权重加倍 `[S4 §Marking]`"),
   R("只追字数不看四项标准","字数达标后按四项标准逐项自查","评分是四维而非仅字数（通识/推断）")],
  [Q("Academic Writing 两篇的最低字数与建议时间组合正确的是？",["Task1 150词/20分，Task2 250词/40分","Task1 250词/40分，Task2 150词/20分","两篇都 200 词/30 分","Task1 150词/40分，Task2 250词/20分"],0,"官方：Task 1 ≥150 词约 20 分钟、Task 2 ≥250 词约 40 分钟 `[S4 §Academic Writing]`。"),
   Q("关于 Task 2 权重，正确的是？",["与 Task 1 相同","是 Task 1 的两倍","是 Task 1 的一半","不计入总分"],1,"Task 2 权重为 Task 1 两倍 `[S4 §Marking]`。")],
  extra="bands")

W(2,"Task 1 图形","Task 1 总结构：四段式与 overview","用固定骨架把图表信息写全、写准。",
  "Task 1 要求概括图表主要特征并作相关比较 `[S4 §Academic Writing]`；稳定结构能兼顾 Task Achievement 与 Coherence。",
  [R("第 1 段 · 改写题目","用自己的话重写图表说明，不照抄原句，点明图表类型、时间/地点与单位","The chart shows → The bar chart compares"),
   R("第 2 段 · overview","写 1–2 句最重要的整体趋势（最高/最低、总体升降、最大差异），不列细节","overall, the largest increase was in …"),
   R("第 3–4 段 · 细节","按逻辑分组展开关键数据与比较，找最大差异与显著拐点，不必写全每个数","A rose sharply whereas B fell slightly"),
   R("字数控制","150 词以上，通常 160–190 词；不写个人观点或原因","Task 1 是描述，不是议论文（通识/推断）")],
  [["Overall, the proportion rose steadily over the period, ending at a record high.","整体比例稳步上升并以纪录高位收尾；典型 overview 句。"],
   ["The figure for A was more than twice that of B in 2010.","A 的数值在 2010 年是 B 的两倍多；比较句。"]],
  [R("开头照抄题目原句","改写词汇与语序，保留图表类型与时间","照抄不计入有效改写（通识/推断）"),
   R("把 overview 写成逐点罗列","只写整体趋势与最大差异，细节放下两段","overview 要概括而非枚举（通识/推断）")],
  [Q("Task 1 的 overview 段应主要写什么？",["每个数据点","整体趋势与最大差异","作者观点","结尾总结"],1,"overview 写整体趋势与最显著特征（通识/推断）。"),
   B("Task 1 最低字数要求是多少？（填数字）",["150"],"官方最低 150 词 `[S4 §Academic Writing]`。")],
  extra="structure")

W(3,"Task 1 图形","柱状图与折线图：趋势与比较","抓住趋势词与比较对象，避免逐条报数。",
  "柱状图与折线图是 Task 1 常见动态图 `[S4 §Academic Writing]`；写作重点是趋势与组间比较，不是数据朗读。",
  [R("动态图","跨时间变化用趋势动词 + 副词：rise/rose, increase, fall, fluctuate + sharply/slightly/gradually","sales rose sharply between 2010 and 2012"),
   R("静态柱状","同一时点多组比较用倍数/排序/对比：twice as high as, the highest, compared with","A was the highest, followed by B"),
   R("关键点","抓起点、终点、峰值、谷底、交叉点；其余数据可省略","peaked at 60% in 2015"),
   R("时态","过去年份用过去时；含将来预测用 will / is projected to","数据年份决定时态（通识/推断）")],
  [["Exports climbed from 20% to 45%, peaking in 2018.","出口从 20% 升至 45%，2018 年见顶；趋势 + 峰值句。"],
   ["Coal use fell steadily, while solar power saw a dramatic rise.","煤电稳步下降、太阳能剧增；对比结构。"]],
  [R("把每个柱子的数字都写一遍","分组比较，选最大差异与拐点","逐条报数不是概括（通识/推断）"),
   R("趋势词用错方向","先用箭头标升降再落笔","方向错会直接破坏 Task Achievement（通识/推断）")],
  [Q("描述 2010→2020 从 20% 升到 45%，哪个动词最贴切？",["fell","climbed","fluctuated","levelled off"],1,"从低到高用 climbed/rose（通识/推断）。"),
   Q("while 在对比句中主要表示？",["原因","对比/转折","举例","递进"],1,"while 引出对比（通识/推断）。")])

W(4,"Task 1 图形","饼图与表格：占比与最大差异","把百分比与表格数据转成有意义的比较。",
  "饼图强调构成占比，表格信息密集；二者都要求挑主要特征比较 `[S4 §Academic Writing]`。",
  [R("饼图","用占比分摊与倍数：accounted for / made up x%, the largest share, twice as much as","A accounted for 42%, the largest share"),
   R("表格","先横向找最大/最小，再纵向找变化；合并同类，不全抄","the highest figure was recorded in …"),
   R("占比表达","注意 % 与 proportion/percentage 搭配，避免重复 percent %","a percentage of 30% ✗ / 30% ✓"),
   R("关键比较","找最大差距与相近项，写 2–3 组比较即可","A 与 B 接近，C 显著更低")],
  [["Healthcare accounted for the largest share of spending at 38%.","医疗占支出最大份额 38%；饼图常用句。"],
   ["The figure for transport was only half that of education.","交通数值仅为教育的一半；倍数比较。"]],
  [R("饼图写成趋势描述","饼图多为静态构成，写占比与比较","静态图用趋势动词会失准（通识/推断）"),
   R("表格逐格抄写","按行列找极值、倍数与相似项","表格信息密集，必须筛选（通识/推断）")],
  [Q("静态饼图最不适合使用哪类词？",["accounted for","the largest share","rose sharply","made up x%"],2,"静态构成图不宜用动态趋势词 rose sharply（通识/推断）。"),
   Q("“A 是 B 的两倍”正确表达是？",["A is two times than B","A is twice as high as B","A is twice higher than B","A is the double of B"],1,"twice as ... as 为标准倍数结构（通识/推断）。")])

W(5,"Task 1 图形","流程与地图：顺序与空间","用顺序词与方位词组织非数据图。",
  "流程图与地图是 Task 1 的特殊图形，要求描述阶段顺序或空间变化 `[S4 §Academic Writing]`。",
  [R("流程图","按阶段先后用 first / then / subsequently / finally；注意被动语态","the mixture is heated before it is filtered"),
   R("地图变化","用方位与变化动词：to the north of, was replaced by, expanded, was converted into","the park was replaced by a car park"),
   R("自然/人工","流程图区分自然过程与人工步骤，人工多用被动","the crops are harvested"),
   R("整体句","overview 写阶段总数或整体空间变化，不漏掉最显著改动","overall, the area was transformed from rural to urban")],
  [["The waste is first sorted and then recycled.","废弃物先分类再回收；流程图顺序 + 被动。"],
   ["The railway station was converted into a shopping centre.","火车站被改造成购物中心；地图变化句。"]],
  [R("流程图用主动随意换主语","人工流程多用被动，保持客观","Task 1 描述流程偏好被动（通识/推断）"),
   R("地图题只写“有变化”","指明在哪里、变成什么、参照物是什么","空间变化要具体（通识/推断）")],
  [Q("描述人工流程图，最合适的语态是？",["主动语态","被动语态","虚拟语气","疑问语气"],1,"人工流程常用被动语态（通识/推断）。"),
   Q("“was replaced by”用于描述？",["数量上升","某物被另一物取代","原因","举例"],1,"be replaced by 表示被取代（通识/推断）。")])

W(6,"Task 2 题型","Task 2 总结构：立场与四段式","搭好议论文骨架，确保全文回答同一个问题。",
  "Task 2 要求就给定话题提出观点并论证，评分看论证质量与结构 `[S4 §Academic Writing / §Marking]`；四项标准名称官方公布，具体等级描述未登记。",
  [R("审题定型","判断题型（opinion / discussion / adv-dis / two-part / direct）与任务数量，决定立场与段落数","discuss both views + your opinion 要写两观点 + 自己立场"),
   R("四段式","开头表明立场 → 两个主体段各一主论点 + 支撑 → 结尾回扣立场","每段一个中心，主题句先行"),
   R("立场明确","全文立场一致，段间不互相矛盾","避免开头赞成、结尾又反对"),
   R("例证支撑","每个论点配解释 + 具体例证，避免空泛断言","for example / such as 引出实例")],
  [["I believe the benefits outweigh the drawbacks for two main reasons.","我认为利大于弊，理由有二；明确立场句。"],
   ["This essay will discuss both views before giving my own opinion.","本文将讨论两种观点再给出己见；discussion 类开头。"]],
  [R("主体段堆砌多个论点","一段一中心，两个主体段分别论证","多论点导致论证浅（通识/推断）"),
   R("立场中途改变","开头定调，结尾回扣，全文一致","立场摇摆伤害论证（通识/推断）")],
  [Q("discuss both views and give your opinion 必须包含？",["只写自己观点","两种观点 + 自己立场","只写反对观点","只举例子"],1,"此类题需讨论双方观点并给出自己立场（通识/推断）。"),
   Q("主体段最合理的结构是？",["多个论点并列不展开","一个主论点 + 解释 + 例证","只写数据","只写结尾"],1,"一段一中心并配解释例证（通识/推断）。")],
  extra="types")

W(7,"Task 2 题型","Opinion 与 Discussion 类","区分“同意与否”和“讨论双方”。",
  "两类题都常见；误解任务是跑题主因（通识/推断），依据 Task 2 官方作答要求 `[S4 §Academic Writing]`。",
  [R("Opinion","To what extent do you agree or disagree? 需明确立场并全程论证，可部分同意","I partly agree because …"),
   R("Discussion","Discuss both views and give your opinion 需先客观呈现双方，再给己见","Some argue X, while others believe Y"),
   R("立场时机","Opinion 在开头给立场；Discussion 可在结尾前给己见","两种题给立场位置不同（通识/推断）"),
   R("不跑题","每段回扣题目关键词，避免换成相近话题","把 technology 写成 internet 需说明关系")],
  [["While some people value tradition, others prioritise innovation.","有人重视传统、有人看重创新；discussion 句式。"],
   ["I largely agree, though with one important reservation.","大体同意但有一处保留；部分同意立场。"]],
  [R("Opinion 题写成双方讨论且不表态","明确给立场并论证","不表态会被视为未完成任务（通识/推断）"),
   R("Discussion 题只写一方","双方都要覆盖再给己见","漏写一方偏离任务（通识/推断）")],
  [Q("To what extent do you agree or disagree 属于哪类？",["Discussion","Opinion","Advantages/disadvantages","Two-part"],1,"同意与否属 Opinion 类（通识/推断）。"),
   Q("Discussion 类若只写自己观点会有何问题？",["更简洁","未讨论双方，可能未完成题干任务","符合官方要求","字数更少"],1,"需讨论双方观点再给己见（通识/推断）。")])

W(8,"Task 2 题型","Advantages / Disadvantages 与 Two-part","辨清“利弊”与“两问都要答”。",
  "这两类题有明确作答要求；逐项回应是任务完成的关键（通识/推断），依据 `[S4 §Academic Writing]`。",
  [R("利弊类","Advantages outweigh disadvantages? 需比较哪边更重并给理由","The advantages are more significant because …"),
   R("双边利弊","advantages and disadvantages 需两边都写，可各一段","one major benefit is …; a drawback is …"),
   R("Two-part","题干含两个问题，必须分别作答；段落数相应增加","Why? What can be done? 两段分别回应"),
   R("任务回应","结尾逐项回扣，确保没有漏答任一问","漏答一问影响 Task Response（通识/推断）")],
  [["Although there are clear drawbacks, the advantages are considerable.","虽有明显弊端，但优势可观；利弊比较句。"],
   ["A practical solution would be to invest in public transport.","一个可行方案是投资公共交通；two-part 对策句。"]],
  [R("利弊题只写一边","两边都要覆盖，且比较轻重","单边导致任务不完整（通识/推断）"),
   R("Two-part 只答第一问","列题目两问，逐段回应","漏答是常见跑题（通识/推断）")],
  [Q("Why does X happen? What solutions exist? 属于？",["Opinion","Two-part","Discussion","Task 1"],1,"两问属于 Two-part（通识/推断）。"),
   Q("Do the advantages outweigh the disadvantages 应重点写？",["只写好处","只写坏处","两边并比较哪边更重","举一个例子"],2,"需两边比较并判断轻重（通识/推断）。")])

W(9,"Task 2 语言","开头段与立场句","用两句完成背景 + 立场，不浪费字数。",
  "开头段承担任务回应第一印象；清晰立场句帮助全文保持一致（通识/推断）。",
  [R("背景句","用 1 句概括议题，避免照抄题目；可用 more and more / increasingly","The use of private cars has grown rapidly"),
   R("立场句","第 2 句直接回答题目：同意程度 / 观点 / 两观点概述","This essay argues that …"),
   R("不写提纲句","I will discuss … 可省，直接给立场更高效（通识/推断）","把字数留给论证"),
   R("长度","2 句左右即可，通常 40–55 词","开头过长挤压主体段")],
  [["While online learning is increasingly common, I believe it cannot fully replace classroom teaching.","在线学习日益普遍，但我认为它无法完全取代课堂教学；背景+立场。"],
   ["This essay will argue that governments should prioritise public health over economic growth.","本文将论证政府应优先公共卫生；立场明确。"]],
  [R("开头照抄题目整句","改写背景并给出立场","照抄不算有效论证（通识/推断）"),
   R("开头写一大段背景","背景一句带过，快速进入立场","开头过长挤压论证（通识/推断）")],
  [Q("开头段最合理的句数是？",["1 句","2 句左右","5 句以上","越长越好"],1,"约 2 句完成背景+立场（通识/推断）。"),
   B("开头段除背景外最重要的是什么？（填「立场」或「例子」）",["立场"],"立场句是开头核心（通识/推断）。")])

W(10,"Task 2 语言","主体段：PEEL 展开法","用观点—解释—例证—回扣把段落写实。",
  "主体段是论证主体；PEEL 是本工作区原创的段落组织法（通识/推断），对应 Coherence 与 Task Response。",
  [R("P 观点","主题句直接给本段中心，一句话说清","One key reason is that …"),
   R("E 解释","说明为什么成立、如何起作用，展开 2–3 句","This matters because …"),
   R("E 例证","用具体例子、数据或场景支撑，避免空泛","For instance, in Japan …"),
   R("L 回扣","末句连接回题目或立场，保持全文聚焦","Therefore, this supports the view that …")],
  [["Public transport reduces congestion. For example, cities with reliable metro systems report shorter commute times.","公共交通缓解拥堵；观点+例证。"],
   ["This is significant because lower emissions directly improve urban air quality.","解释为何重要；E 展开句。"]],
  [R("只有观点没有解释","每论点补 why/how 的解释层","空泛断言论证弱（通识/推断）"),
   R("例子太笼统","给具体主体、场景或结果","具体例证更可信（通识/推断）")],
  [Q("PEEL 中第一个 E 指什么？",["Example","Explanation","End","Evidence"],1,"PEEL = Point-Explanation-Example-Link，第一个 E 是解释（通识/推断）。"),
   Q("段落末句 Link 的作用是？",["开新话题","回扣题目/立场","举例","写背景"],1,"Link 回扣题目或立场保持聚焦（通识/推断）。")],
  extra="checklist")

W(11,"Task 2 语言","衔接、词汇与语法多样","让文章连贯且语言有层次。",
  "Coherence and Cohesion、Lexical Resource、Grammatical Range and Accuracy 是官方四标准中的三项 `[S4 §Marking]`；具体等级描述未登记。",
  [R("衔接","用逻辑连接词但不过度：however / therefore / moreover / consequently","连接词服务逻辑，不是堆砌"),
   R("指代","this / these / such 指代前文，避免重复名词","This trend … 指上句现象"),
   R("词汇","同义替换主题词，避免反复用同一词；搭配自然","private cars → motor vehicles"),
   R("句式","长短句结合，适度用从句与被动；正确优先于复杂","先写对，再求变（通识/推断）")],
  [["Consequently, the policy reduced traffic in the city centre.","因此该政策减少了市中心车流；因果衔接。"],
   ["This approach has been adopted in several European cities.","this approach 指代前文方法，避免重复。"]],
  [R("每段堆 Many thanks / Firstly…Lastly 模板","按真实逻辑关系选用连接词","机械模板伤害连贯（通识/推断）"),
   R("为求复杂写错长句","保证语法正确优先，复杂句适量","错误句扣分重于句式单一（通识/推断）")],
  [Q("However 主要用于？",["因果","转折/让步","举例","时间"],1,"however 表转折（通识/推断）。"),
   Q("关于句式多样性，下列最合理的是？",["全部写长难句","全部写短句","长短结合且正确优先","不用标点"],2,"正确前提下长短结合（通识/推断）。")])

W(12,"训练闭环","时间管理、自检与错因","把写作流程固化成可复用的清单。",
  "官方未给具体自检清单；以下为本工作区原创训练法（通识/推断），服务于四项标准的自查。",
  [R("时间分配","Task 1 约 20 分钟、Task 2 约 40 分钟；各留 2–3 分钟检查","字数倾斜 Task 2（策略推断）"),
   R("自检四项","任务回应/字数、结构连贯、词汇搭配、语法准确，逐项扫一遍","对照官方四标准名称 `[S4 §Marking]`"),
   R("字数红线","Task 1 ≥150、Task 2 ≥250；考前练到稳定超出少许","低于最低字数扣分 `[S4 §Academic Writing]`"),
   R("错因归因","把失分标为任务/结构/词汇/语法之一，定点改","无归因的练习提升慢（通识/推断）")],
  [["Allow two minutes at the end to check word count and grammar.","结尾留两分钟查字数与语法（通识/推断）。"],
   ["Below the minimum word count may cost marks.","低于最低字数可能扣分 `[S4 §Academic Writing]`。"]],
  [R("写完不检查直接交","按四项清单快速扫一遍","低价错误可自检规避（通识/推断）"),
   R("只统计字数不复盘错因","按四类归因，针对性练","归因让提升可追踪（通识/推断）")],
  [Q("写完后最优先检查的是？",["字体","字数与任务回应","页码","日期"],1,"字数与任务回应是硬指标 `[S4 §Academic Writing]`。"),
   Q("把失分标为“结构”类，对应哪项官方标准？",["Task Achievement","Coherence and Cohesion","Vocabulary","Pronunciation"],1,"结构对应 Coherence and Cohesion `[S4 §Marking]`。")],
  extra="checklist")

# 附表
BANDS=[
 ["Task 1","Task Achievement","是否完成图表概括与关键比较","官方标准名称 `[S4 §Marking]`"],
 ["Task 1","Coherence and Cohesion","结构清晰、衔接自然","官方标准名称 `[S4 §Marking]`"],
 ["Task 1","Lexical Resource","词汇丰富与搭配准确","官方标准名称 `[S4 §Marking]`"],
 ["Task 1","Grammatical Range and Accuracy","句式多样与语法准确","官方标准名称 `[S4 §Marking]`"],
 ["Task 2","Task Response","是否充分回应题目与立场","官方标准名称 `[S4 §Marking]`"],
 ["Task 2","Coherence and Cohesion","论证结构、段落连贯","官方标准名称 `[S4 §Marking]`"],
 ["Task 2","Lexical Resource","词汇广度与精准","官方标准名称 `[S4 §Marking]`"],
 ["Task 2","Grammatical Range and Accuracy","语法范围与准确","官方标准名称 `[S4 §Marking]`"]]
STRUCT=[
 ["第1段 改写题目","换词改写 + 图表类型/时间/单位","1–2 句","不照抄原题"],
 ["第2段 overview","整体趋势 + 最大差异","1–2 句","不列细节数据"],
 ["第3段 细节A","第一组数据/比较","3–4 句","抓极值"],
 ["第4段 细节B","第二组数据/比较","3–4 句","抓拐点与对比"]]
TYPES=[
 ["Opinion","agree or disagree / to what extent","明确立场并全程论证","开头给立场"],
 ["Discussion","discuss both views + your opinion","双方观点 + 己见","客观后表态"],
 ["Advantages/Disadvantages","advantages outweigh disadvantages","两边并比较轻重","结尾判断"],
 ["Two-part","两个并列问题","逐问回应，段落增加","列问题逐答"],
 ["Direct questions","直接提问","按问逐答","看清任务数"]]
CHECKLIST=[
 ["任务","回答了题目所有问题？立场一致？","Task Response / Task Achievement"],
 ["字数","Task1 ≥150、Task2 ≥250？","官方最低要求 `[S4]`"],
 ["结构","有 overview / 四段式？段落一中心？","Coherence and Cohesion"],
 ["衔接","连接词与指代是否服务逻辑？","Coherence and Cohesion"],
 ["词汇","主题词有替换、搭配自然？","Lexical Resource"],
 ["语法","时态、单复数、从句是否正确？","Grammatical Range and Accuracy"],
 ["归因","失分标为任务/结构/词汇/语法哪一类？","原创训练法（推断）"]]

extra_js = """
const BANDS=%s,STRUCT=%s,TYPES=%s,CHECKLIST=%s;
window.EXTRA_VIEWS={
 bands:function(){
  let h='<div class="sec"><h2>官方四项评分标准 · 名称对照</h2><div class="sub">标准名称引自 `[S4 §Marking]`；<strong>官方 band descriptors 的具体等级描述未登记</strong>，本页不作 band 级断言。</div>'+
   '<table><thead><tr><th>任务</th><th>标准名称</th><th>关注点（推断）</th><th>依据</th></tr></thead><tbody>';
  BANDS.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 },
 structure:function(){
  let h='<div class="sec"><h2>Task 1 四段式骨架</h2><div class="sub">本工作区原创结构模板（通识/推断），服务于 Task Achievement 与 Coherence。</div>'+
   '<table><thead><tr><th>段落</th><th>内容</th><th>篇幅</th><th>要点</th></tr></thead><tbody>';
  STRUCT.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 },
 types:function(){
  let h='<div class="sec"><h2>Task 2 五类题型 · 任务辨识</h2><div class="sub">题型分类为本页原创归纳（通识/推断）；作答要求依据 `[S4 §Academic Writing]`。</div>'+
   '<table><thead><tr><th>题型</th><th>典型措辞</th><th>作答要点</th><th>立场时机</th></tr></thead><tbody>';
  TYPES.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 },
 checklist:function(){
  let h='<div class="sec"><h2>写作自检清单 · 7 项</h2><div class="sub">原创训练清单（通识/推断），对照官方四项标准名称 `[S4 §Marking]`。</div>'+
   '<table><thead><tr><th>维度</th><th>检查动作</th><th>对应标准</th></tr></thead><tbody>';
  CHECKLIST.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 }
};
window.EXTRA_RENDER=function(type){
 const T={bands:["官方四项评分标准",BANDS,["任务","标准名称","关注点","依据"]],
          structure:["Task 1 四段式骨架",STRUCT,["段落","内容","篇幅","要点"]],
          types:["Task 2 五类题型",TYPES,["题型","典型措辞","作答要点","立场时机"]],
          checklist:["写作自检清单",CHECKLIST,["维度","检查动作","对应标准"]]};
 const x=T[type];if(!x)return "";
 let h='<h3 class="blk">'+x[0]+' · '+x[1].length+' 条</h3><table><thead><tr>'+x[2].map(t=>'<th>'+t+'</th>').join("")+'</tr></thead><tbody>';
 x[1].forEach(r=>{h+='<tr>'+r.map(c=>'<td>'+esc(c)+'</td>').join("")+'</tr>';});
 return h+'</tbody></table>';
};
window.EXTRA_SEARCH=function(q){
 const out=[];
 BANDS.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[1],sub:"评分标准 · "+r[0],mode:"bands"});});
 TYPES.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[0]+" · "+r[1],sub:"题型 · "+r[2],mode:"types"});});
 CHECKLIST.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[0]+" · "+r[1],sub:"自检 · "+r[2],mode:"checklist"});});
 return out;
};
window.afterRender=function(){
 const bar=document.querySelector("#extraBar");
 if(bar&&window.EXTRA_BUTTONS)bar.querySelectorAll("button").forEach(b=>b.classList.toggle("on",b.dataset.mode===st.mode));
};
""" % (js(BANDS),js(STRUCT),js(TYPES),js(CHECKLIST))

cfg={
 "key":"ielts-writing-v1","page_name":"写作题型策略","en_name":"Writing",
 "tab":"writing","brand_sub":"IELTS WRITING STRATEGY · S16 · 12 讲",
 "data":data,"extra_js":extra_js,
 "hero_text":{
  "chapter":"按 Task 1 图形与 Task 2 题型逐讲拆解，先立结构，再练论证与语言，最后落到自检清单。",
  "bands":"官方四项评分标准名称对照；具体等级描述未登记，本页不作 band 级断言。",
  "structure":"Task 1 四段式骨架：改写题目 → overview → 两组细节。",
  "types":"Task 2 五类题型辨识与作答要点，避免跑题。",
  "checklist":"七项自检清单，覆盖任务、字数、结构、衔接、词汇、语法、归因。"},
 "hero_default":"配额 B 写作 5.5；本页练 Task 1/Task 2 结构与论证，四项标准只引官方名称，不作 band 级断言。",
 "hero_pills":["12 讲 + 4 附录","Task 1 六类图形","Task 2 五类题型","四项标准名称","自检清单","原创非范文真题"],
 "extra_buttons":[
  {"mode":"bands","label":"四项标准","title":"官方四项评分标准名称对照"},
  {"mode":"structure","label":"Task1 骨架","title":"四段式结构模板"},
  {"mode":"types","label":"Task2 题型","title":"五类题型辨识"},
  {"mode":"checklist","label":"自检清单","title":"七项写作自检"},
  {"mode":"chapter","label":"返回章节","title":"回到逐讲内容"}],
 "footer_note_html":'<div class="note"><strong>九 Tab 站点：</strong>本页是「写作题型策略」标签页；总览 <code>index.html</code> 另有发音、语法、对话、词汇、阅读、听力、口语、每周试题标签。各页进度独立存于浏览器本地。</div>',
 "footer_rules_html":'''
 <li>本页全部规则、结构模板、例句与练习题由本学习工作区<strong>原创编写</strong>；<strong>不是官方真题、不是官方范文、不是官方评分细则</strong>。范文片段均为自拟，不来自任何真实考题。</li>
 <li>官方依据：Task 1 ≥150 词约 20 分钟、Task 2 ≥250 词约 40 分钟 <code>[S4 §Academic Writing]</code>；Task 2 权重为 Task 1 两倍、四项评分标准名称 <code>[S4 §Marking]</code>；2026 年中起全面机考、部分市场可选纸笔 <code>[S7]</code>。</li>
 <li>四段式、PEEL、五类题型归纳、自检清单、20/40 时间分配均为<strong>备考策略推断（通识/推断）</strong>，不是官方建议。<strong>官方 band descriptors 的具体等级描述尚未登记</strong>，本页不作任何 band 级断言。</li>
 <li><strong>无真题集与官方评分细则 PDF</strong>，本页不能替代 W15–W20 的完整计时模考。进度存浏览器本地，<strong>与工作区题库 due 队列是两套独立机制</strong>。</li>
''',
 "footer_sources_html":'''
 <li><a href="https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-writing" target="_blank" rel="noopener">S4 · Writing test format</a> · <a href="https://ielts.org/scores" target="_blank" rel="noopener">S6 · IELTS scoring in detail</a></li>
 <li><a href="https://ielts.org/news-and-insights/updates-to-ielts-test-delivery" target="_blank" rel="noopener">S7 · Updates to test delivery</a></li>
'''
}
io.open('s16_writing.json','w',encoding='utf-8').write(json.dumps(cfg,ensure_ascii=False,separators=(',',':')))
print('s16 data ok: lessons',len(data),'quiz',sum(len(d['quiz']) for d in data))
