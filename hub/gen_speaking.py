#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""口语题型策略 S17 数据生成器 → s17_speaking.json"""
import json, io

def js(v): return json.dumps(v, ensure_ascii=False, separators=(',',':'))
R = lambda a,b,c:[a,b,c]
Q = lambda q,o,a,e:{"t":"c","q":q,"o":o,"a":a,"e":e}
B = lambda q,a,e:{"t":"b","q":q,"a":a,"e":e}

data=[]
def S(n,tag,title,goal,why,rules,ex,pit,quiz,extra=None):
    d={"id":"S%02d"%n,"n":n,"tag":tag,"title":title,"goal":goal,"why":why,
       "rules":rules,"ex":ex,"pit":pit,"quiz":quiz}
    if extra:d["extra"]=extra
    data.append(d)

S(1,"判据与结构","考试结构与三 Part 时长","说出口语三部分的结构、时长与评分四标准名称。",
  "官方：口语 11–14 分钟、三部分；Part 1 熟悉话题短答、Part 2 独白（1 分钟准备 + 1–2 分钟说）、Part 3 抽象讨论；按四项标准评分 `[S5 §Summary / §The speaking test / §Marking]`。具体 band descriptors 等级描述未登记，不作 band 断言。",
  [R("总时长","11–14 分钟，三部分由一名考官面对面试行 `[S5 §Summary]`","Part 1 → 2 → 3 递进"),
   R("Part 1","熟悉话题短答，约 4–5 分钟，问日常话题 `[S5 §Part 1]`","name / hometown / hobbies"),
   R("Part 2","cue card 含 4 个 bullet，1 分钟准备 + 1–2 分钟独白 `[S5 §Part 2]`","You should say … 四点"),
   R("评分四项","Fluency and Coherence、Lexical Resource、Grammatical Range and Accuracy、Pronunciation `[S5 §Marking]`","四标准名称官方公布，等级描述未登记")],
  [["The whole test takes 11 to 14 minutes and has three parts.","整个考试 11–14 分钟、三部分 `[S5 §Summary]`。"],
   ["You will have one minute to prepare for Part 2.","Part 2 有一分钟准备时间 `[S5 §Part 2]`。"]],
  [R("把 Part 1 答成长篇独白","Part 1 短答 2–3 句 + 一个理由","Part 1 考短答节奏（通识/推断）"),
   R("以为发音标准 = 口音像母语者","Pronunciation 关注可理解度，官方四标准之一 `[S5 §Marking]`","等级描述未登记，不作 band 断言")],
  [Q("IELTS Speaking 三部分总时长是？",["5–8 分钟","11–14 分钟","20–25 分钟","30 分钟"],1,"官方 11–14 分钟 `[S5 §Summary]`。"),
   Q("Part 2 的准备与独白时间是？",["无准备，说 1 分钟","1 分钟准备 + 1–2 分钟独白","5 分钟准备 + 5 分钟说","2 分钟准备 + 3 分钟说"],1,"官方 Part 2 为 1 分钟准备 + 1–2 分钟说 `[S5 §Part 2]`。")],
  extra="bands")

S(2,"评分标准","四项评分标准与自我定位","理解四标准名称，把练习拆成可改的维度。",
  "官方 Part 1–3 均按同样四项标准评分 `[S5 §Marking]`；本页只用官方名称做自查维度，不外推 band 等级。",
  [R("Fluency & Coherence","流利度与连贯：语流、衔接、展开；卡顿与重复会影响 `[S5 §Marking]`","少自我纠正，用衔接词串接"),
   R("Lexical Resource","词汇资源：词汇广度、准确性、搭配与释义能力 `[S5 §Marking]`","用同义替换避免重复"),
   R("Grammatical Range","语法范围与准确：句式多样与正确率 `[S5 §Marking]`","简单句 + 复合句混用"),
   R("Pronunciation","发音：清晰、重音、语调、可理解 `[S5 §Marking]`","注意词重音与句语调")],
  [["I live in a small coastal city, which is famous for its seafood.","复合句 + 具体信息；兼顾语法与词汇。"],
   ["Well, that's an interesting question. I'd say… ","用自然填充争取组织时间，但不要滥用（通识/推断）。"]],
  [R("背整段模板机械背诵","准备语块与思路，不背死答案","生硬背诵影响 Fluency（通识/推断）"),
   R("只追求词汇高级导致搭配错","准确搭配优先于难词","Lexical Resource 看准确与搭配 `[S5 §Marking]`（推断）")],
  [Q("Part 1 的评分使用哪套标准？",["只有发音","与 Part 2/3 相同的四项","只有流利度","按 part 不同"],1,"三部分均按同样四项标准 `[S5 §Marking]`。"),
   Q("Pronunciation 标准主要关注？",["是否有口音","可理解度、重音语调等 `[S5 §Marking]`","语速越快越好","音量大小"],1,"发音标准关注可理解度等 `[S5 §Marking]`；等级描述未登记。")],
  extra="bands")

S(3,"Part 1","Part 1 短答：答案 + 理由","用 2–3 句完成自然短答。",
  "Part 1 问熟悉话题，要求给出直接答案并适当展开 `[S5 §Part 1]`；短答过长或过短都不利。",
  [R("直接回答","先答问题本身，不要绕圈；Yes/No 后给理由","Do you like tea? → Yes, I drink it daily …"),
   R("2–3 句","一两句答案 + 一句理由或例子，约 20–30 秒","答完停住，等下一问"),
   R("展开方式","reason / example / detail 三选一，不要全堆","I like it because it's relaxing"),
   R("常见话题","name / hometown / work or study / hobbies / daily routine `[S5 §Part 1]`","话题熟悉，重点在展开质量")],
  [["Yes, I do. I usually drink it in the morning because it helps me focus.","先答 Yes，再给频率与理由；标准短答。"],
   ["I'm a student, and I'm majoring in environmental science.","身份 + 专业；简洁信息句。"]],
  [R("每题都背诵 1 分钟长答案","Part 1 短答 2–3 句，留展开给 Part 2/3","长度失配影响节奏（通识/推断）"),
   R("只答一个词不加理由","至少补一句 why 或 example","无展开限制流利度展示（通识/推断）")],
  [Q("Part 1 单题最合适的长度约为？",["1 个词","2–3 句，约 20–30 秒","5 分钟独白","越短越好"],1,"短答 2–3 句（通识/推断）。"),
   B("Part 1 回答后通常补什么以展开？（填「理由」或「数字」）",["理由"],"reason/example 是常见展开（通识/推断）。")])

S(4,"Part 1","Part 1 高频话题语块","按话题准备语块，不背整句答案。",
  "Part 1 话题围绕个人信息与日常生活 `[S5 §Part 1]`；准备语块能在考场自然组合。",
  [R("hometown","位置 + 特点 + 感受三件套","It's a coastal city known for …"),
   R("work/study","身份 + 内容 + 原因","I work as a … and I enjoy …"),
   R("hobbies","活动 + 频率 + 好处","I go swimming twice a week because …"),
   R("改变类","现在 vs 过去用 used to / nowadays","I used to walk, but now I cycle")],
  [["I've been living here for about five years.","现在完成时表达居住时长；话题语块。"],
   ["It's known for its old town and lively markets.","be known for 描述家乡特色。"]],
  [R("每个话题背一整段","准备可复用语块，按问题现场组合","整段背诵易生硬（通识/推断）"),
   R("所有话题都用同一句","按话题动词搭配替换","重复模板伤害 Lexical Resource（通识/推断）")],
  [Q("描述家乡“以古城闻名”最自然的表达？",["is famous because old city","is known for its old town","has old city famous","old town is fame"],1,"be known for + 名词是自然搭配（通识/推断）。"),
   Q("表达“过去常常走路，现在骑车”用？",["used to walk, but now cycle","use to walking","am used to walk","used walking"],0,"used to + 动词原形表过去习惯（通识/推断）。")])

S(5,"Part 2","Part 2 cue card 四 bullet 展开","把四个提示点变成一条完整故事线。",
  "Part 2 给一张 cue card，含四个 bullet 提示，考生有 1 分钟准备、需说 1–2 分钟 `[S5 §Part 2]`。",
  [R("逐点覆盖","四个 bullet 都要谈到，按顺序展开不遗漏","who / where / when / what happened"),
   R("准备笔记","1 分钟写下关键词而非整句：人物、地点、时间、事件、感受","每点 2–3 个关键词"),
   R("故事线","用背景 → 经过 → 结果 → 感受串成连贯叙述","避免四点割裂成四段独立句"),
   R("说满时长","目标说 1.5–2 分钟；提前说完会浪费展示机会（通识/推断）","用细节扩展而非重复")],
  [["I'd like to talk about a trip I took last summer.","Part 2 开头点题句。"],
   ["What made it memorable was the people I met along the way.","what 从句强调亮点，扩展细节。"]],
  [R("只答其中两个 bullet","四个提示点都要覆盖","漏点影响任务完成（通识/推断）"),
   R("准备时写逐字稿","只写关键词，现场组织语言","读稿式输出影响 Fluency（通识/推断）")],
  [Q("Part 2 准备 1 分钟最合理的是？",["写完整逐字稿","记每点 2–3 个关键词","背答案","休息"],1,"记关键词而非逐字稿（通识/推断）。"),
   Q("Part 2 四 bullet 应如何处理？",["只选一个说","按故事线逐点覆盖","全部跳过","只说感受"],1,"四点都要覆盖并串成线（通识/推断）。")],
  extra="cue")

S(6,"Part 2","Part 2 时间控制与填充","说满 1–2 分钟且不断流。",
  "官方 Part 2 要求说 1–2 分钟 `[S5 §Part 2]`；如何自然填充与本页占位均为训练策略（通识/推断）。",
  [R("开场定位","用 I'd like to talk about … 立即点题，避免犹豫","前 5 秒进入内容"),
   R("细节扩展","描述场景、人物动作、感受与原因，用具体细节填满","加入 sensory detail"),
   R("自然衔接","用 Actually / What's more / By the way 顺势延展","少用 but 转折堆砌"),
   R("收尾","最后一句给感受或影响，自然结束，等考官接话","It left a lasting impression on me")],
  [["At first I was nervous, but once we started, it turned out to be great fun.","转折 + 结果，扩展时间线。"],
   ["Looking back, it was one of the most rewarding experiences I've had.","回望式收尾句。"]],
  [R("卡住就长时间沉默","用自然语块争取组织时间，别停顿过久","长时间停顿影响流利度（通识/推断）"),
   R("说到 30 秒就停","按四 bullet + 细节扩展到 1–2 分钟","时长不足限制展示（通识/推断）")],
  [Q("Part 2 开场最合理的是？",["长时间沉默思考","I'd like to talk about … 立即点题","背一句无关的话","先报时间"],1,"立即点题进入内容（通识/推断）。"),
   Q("自然填充断流应使用？",["长时间静默","反复说 um","自然语块 + 细节扩展","突然换话题"],2,"语块与细节扩展更自然（通识/推断）。")])

S(7,"Part 2","Part 2 三类话题：人物/地点/事件","按话题类型调用细节库。",
  "Part 2 cue card 常围绕人物、地点、事件、物品等 `[S5 §Part 2]`；按类型准备细节维度能稳定输出。",
  [R("人物","外貌/性格 + 关系 + 一起做的事 + 影响","a patient person who helped me …"),
   R("地点","位置 + 环境 + 常做的事 + 为何特别","a quiet café near my campus"),
   R("事件","背景 + 经过 + 结果 + 感受；重时间线","a surprise trip last winter"),
   R("物品","外观 + 来源 + 用途 + 意义","a gift I received from my grandmother")],
  [["She is the kind of person who always finds time to listen.","人物性格句；who 定语从句。"],
   ["It's a small place, but it has a really relaxed atmosphere.","地点描述；but 转折强调特点。"]],
  [R("所有话题用同一套细节","按类型切换细节维度","话题差异需要不同素材（通识/推断）"),
   R("描述物品只说外观","补来源、用途与意义才够时长","意义层是重要扩展（通识/推断）")],
  [Q("描述“人物”类 Part 2，最应补充的维度是？",["身高体重精确值","性格 + 关系 + 影响","天气","价格"],1,"人物题重性格、关系与影响（通识/推断）。"),
   Q("事件类话题最核心的叙述线索是？",["颜色","时间线（背景→经过→结果）","字体","数字"],1,"事件按时间线展开（通识/推断）。")])

S(8,"Part 3","Part 3 抽象讨论：答案结构","从具体例子上升到一般原因与影响。",
  "Part 3 围绕 Part 2 话题进行更抽象的讨论，问原因、影响、比较与未来 `[S5 §Part 3]`；需给出有结构的观点。",
  [R("观点先行","先给直接观点，再解释 why，最后举例或影响","I think … mainly because …"),
   R("一般化","Part 3 要谈群体/社会层面，不停留在个人经历","many people tend to …"),
   R("比较与权衡","被问 compare 时给出两方面并判断","while A …, B …; overall I'd say …"),
   R("未来与解决","被问 future/solution 用预测与可行方案","It's likely that …; one solution is to …")],
  [["On a wider level, this affects how people plan their careers.","上升到社会层面；Part 3 常见句式。"],
   ["In the long run, remote working is likely to become more common.","in the long run + be likely to 表未来预测。"]],
  [R("Part 3 仍举个人小故事","用社会层面原因与例子回应","抽象讨论需要一般化（通识/推断）"),
   R("观点不给理由","每个观点补 why/how 展开","无理由论证薄（通识/推断）")],
  [Q("Part 3 相比 Part 2 更强调？",["个人故事细节","抽象原因与影响","逐字背诵","发音音量"],1,"Part 3 讨论抽象层面 `[S5 §Part 3]`（推断）。"),
   Q("被问未来趋势，哪个表达最合适？",["I think yesterday …","It's likely that …","I ate …","The color is …"],1,"be likely to 表预测（通识/推断）。")])

S(9,"Part 3","Part 3 常见功能：原因/影响/比较/解决","按提问功能套用对应答案框架。",
  "Part 3 问题按功能可分为原因、影响、比较、解决方案等；分类回应更稳定（通识/推断），范围依据 `[S5 §Part 3]`。",
  [R("原因类","Why …? → 直接原因 + 展开 + 例证","mainly because …; for instance …"),
   R("影响类","What effects …? → 正面/负面 + 群体 + 例子","This can lead to … among young people"),
   R("比较类","Compare A and B → 差异 + 判断","A tends to …, whereas B …"),
   R("解决类","How to solve …? → 方案 + 可行性 + 结果","A practical step would be to …")],
  [["One major consequence is that people feel more isolated.","影响类：one major consequence 点出后果。"],
   ["A practical solution would be to improve public awareness.","解决类：a practical solution would be to …"]],
  [R("所有功能都套同一模板","按功能切换答案框架","功能不同结构不同（通识/推断）"),
   R("比较题只说一方","比较需两方面 + 判断","单方不算比较（通识/推断）")],
  [Q("Why 类问题最合理的答案框架？",["只说例子","原因 + 展开 + 例证","只说感受","报数字"],1,"原因类需原因+展开+例证（通识/推断）。"),
   Q("比较类问题应包含？",["只说 A","只说 B","A 与 B 差异 + 判断","天气"],2,"比较需两方面并判断（通识/推断）。")],
  extra="func")

S(10,"Part 3","论证展开与词汇语法","用连接、同义替换和句式提升答案质量。",
  "Lexical Resource 与 Grammatical Range and Accuracy 是官方四标准中的两项 `[S5 §Marking]`；本页只作策略建议，不作 band 断言。",
  [R("衔接","because / therefore / however / as a result 表逻辑；不过度堆砌","so / hence / consequently"),
   R("同义替换","重复话题词时换说法，避免卡壳","private cars → motor vehicles"),
   R("句式","简单句给观点，复合句给原因与让步","Although …, I believe …"),
   R("准确优先","正确率重于复杂；不会的词换简单说法","别用错搭配的高级词")],
  [["Although the policy is costly, it brings long-term benefits.","让步复合句，表达权衡。"],
   ["Instead of saying 'good', I can say 'beneficial' or 'advantageous'.","同义替换示例；注意搭配自然。"]],
  [R("为显高级乱用连接词","按真实逻辑选用","堆砌衔接伤害连贯（通识/推断）"),
   R("追求复杂句写错","先保证语法正确","准确优先于复杂（通识/推断）")],
  [Q("Although 引导的从句表示？",["原因","让步/转折","结果","举例"],1,"although 表让步（通识/推断）。"),
   Q("关于词汇，下列最合理的是？",["越难越好","准确搭配 + 适度替换","重复同一词","不用连接词"],1,"准确与替换优先（通识/推断）。")])

S(11,"训练闭环","发音与流利度自查","把四标准拆成可练的动作。",
  "发音与流利度是官方四标准中的两项 `[S5 §Marking]`；具体等级描述未登记，本页作自查建议（通识/推断）。",
  [R("发音动作","词重音、句重音、语调起伏；清晰 > 口音","record and listen back"),
   R("流利动作","用语块减少停顿；自我纠正不过度","Well, let me think … 短暂缓冲"),
   R("录音复盘","每段答句录音回听，标一处发音、一处衔接","一次只改 1–2 点"),
   R("连贯动作","用逻辑链连接观点：观点→原因→例→结果","避免跳跃")],
  [["I usually go there twice a month, especially on weekends.","重音放在 go / twice / weekends，信息点清晰。"],
   ["Well, it depends — if I had to choose, I'd say the train.","缓冲语块争取思考时间（通识/推断）。"]],
  [R("只练口音模仿不理解重音","重音与语调影响可理解度 `[S5 §Marking]`","清晰优先（通识/推断）"),
   R("只说不问不录音","录音回听是发现问题的有效方式","无反馈难改进（通识/推断）")],
  [Q("Pronunciation 自查最应关注？",["口音像不像母语者","词句重音、语调与可理解度 `[S5 §Marking]`","语速越快越好","声音越大越好"],1,"官方发音标准关注可理解等 `[S5 §Marking]`。"),
   Q("录音复盘一次最好改几处？",["全部","1–2 点","不改","越多越好"],1,"聚焦 1–2 点更有效（通识/推断）。")])

S(12,"训练闭环","三 Part 联动与周训练安排","把口语练习纳入周计划。",
  "官方未给训练法；以下为本工作区依据 W2–W8 计划设计的口语训练路径（通识/推断），不构成官方建议。",
  [R("日常","每天 10 分钟：Part 1 短答 3 题 + 录音回听","积累语块与语感"),
   R("Part 2","每周 3 张 cue card，1 分钟准备 + 2 分钟说 + 计时","覆盖人物/地点/事件"),
   R("Part 3","每周 2 组抽象问题，按功能分类练","原因/影响/比较/解决"),
   R("周节奏","W2–W8 打基础与流利度，W15–W20 按 11–14 分钟完整模拟","与学习计划对齐")],
  [["Record a two-minute Part 2 answer and listen for one thing to improve.","录音 + 单点改进；训练闭环（通识/推断）。"],
   ["Practise Part 3 questions by function: cause, effect, comparison, solution.","按功能练 Part 3（通识/推断）。"]],
  [R("只考前突击","口语靠持续输出，突击难提升流利度","长期积累更有效（通识/推断）"),
   R("从来不计时","Part 2 需按 1+2 分钟计时练","计时避免考场失速（通识/推断）")],
  [Q("Part 2 每周训练建议量？",["从不做","约 3 张 cue card","每天 20 张","只在考前做"],1,"每周约 3 张（依据计划，通识/推断）。"),
   Q("按计划，完整口语模拟安排在？",["W1","W2–W8","W15–W20","不需要"],2,"W15–W20 完整模拟（依据计划，通识/推断）。")],
  extra="func")

# 附表
BANDS=[
 ["Fluency and Coherence","流利与连贯","语流、衔接、展开","官方标准名称 `[S5 §Marking]`"],
 ["Lexical Resource","词汇资源","广度、准确、搭配","官方标准名称 `[S5 §Marking]`"],
 ["Grammatical Range and Accuracy","语法范围与准确","句式多样与正确率","官方标准名称 `[S5 §Marking]`"],
 ["Pronunciation","发音","清晰、重音、语调、可理解","官方标准名称 `[S5 §Marking]`"]]
CUE=[
 ["准备","1 分钟写关键词","每点 2–3 词","不写逐字稿（推断）"],
 ["开头","I'd like to talk about …","立即点题","前 5 秒进入内容"],
 ["展开","背景→经过→结果→感受","四 bullet 串成线","用具体细节"],
 ["填充","Actually / What's more / By the way","自然延展","少用停顿"],
 ["收尾","It left a lasting impression on me","给感受自然结束","等考官接话"]]
FUNCS=[
 ["原因","Why …?","原因 + 展开 + 例证","mainly because …"],
 ["影响","What effects …?","正负 + 群体 + 例子","This can lead to …"],
 ["比较","Compare A and B","差异 + 判断","whereas / while …"],
 ["解决","How to solve …?","方案 + 可行性 + 结果","A practical step would be …"],
 ["未来","What will happen …?","预测 + 条件","It's likely that …"]]
TIMING=[
 ["总时长","11–14 分钟","三部分 `[S5 §Summary]`"],
 ["Part 1","约 4–5 分钟","熟悉话题短答 `[S5 §Part 1]`"],
 ["Part 2","1 分钟准备 + 1–2 分钟独白","cue card 四 bullet `[S5 §Part 2]`"],
 ["Part 3","约 4–5 分钟","抽象讨论 `[S5 §Part 3]`"]]

extra_js = """
const BANDS=%s,CUE=%s,FUNCS=%s,TIMING=%s;
window.EXTRA_VIEWS={
 bands:function(){
  let h='<div class="sec"><h2>官方四项评分标准 · 名称对照</h2><div class="sub">名称引自 `[S5 §Marking]`；<strong>具体等级描述未登记</strong>，本页不作 band 级断言。</div>'+
   '<table><thead><tr><th>标准名称</th><th>中文</th><th>关注点（推断）</th><th>依据</th></tr></thead><tbody>';
  BANDS.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 },
 cue:function(){
  let h='<div class="sec"><h2>Part 2 cue card 展开流程</h2><div class="sub">1 分钟准备 + 1–2 分钟独白 `[S5 §Part 2]`；流程为原创训练法（通识/推断）。</div>'+
   '<table><thead><tr><th>环节</th><th>动作</th><th>要点</th><th>提示</th></tr></thead><tbody>';
  CUE.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 },
 func:function(){
  let h='<div class="sec"><h2>Part 3 功能分类 · 5 类</h2><div class="sub">功能分类为原创归纳（通识/推断）；Part 3 范围依据 `[S5 §Part 3]`。</div>'+
   '<table><thead><tr><th>功能</th><th>典型问法</th><th>答案框架</th><th>常用表达</th></tr></thead><tbody>';
  FUNCS.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 },
 timing:function(){
  let h='<div class="sec"><h2>三 Part 时长结构</h2><div class="sub">官方时长依据 `[S5 §Summary / §Part 1 / §Part 2 / §Part 3]`。</div>'+
   '<table><thead><tr><th>部分</th><th>时长</th><th>依据</th></tr></thead><tbody>';
  TIMING.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+esc(x)+'</td>').join("")+'</tr>';});
  h+='</tbody></table></div>';$("#content").innerHTML=h;
 }
};
window.EXTRA_RENDER=function(type){
 const T={bands:["官方四项评分标准",BANDS,["标准名称","中文","关注点","依据"]],
          timings:["三 Part 时长结构",TIMING,["部分","时长","依据"]],
          funcs:["Part 3 功能分类",FUNCS,["功能","典型问法","答案框架","常用表达"]]};
 const x=T[type];if(!x)return "";
 let h='<h3 class="blk">'+x[0]+' · '+x[1].length+' 条</h3><table><thead><tr>'+x[2].map(t=>'<th>'+t+'</th>').join("")+'</tr></thead><tbody>';
 x[1].forEach(r=>{h+='<tr>'+r.map(c=>'<td>'+esc(c)+'</td>').join("")+'</tr>';});
 return h+'</tbody></table>';
};
window.EXTRA_SEARCH=function(q){
 const out=[];
 BANDS.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[0]+" · "+r[1],sub:"评分标准",mode:"bands"});});
 FUNCS.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[0]+" · "+r[1],sub:"Part3 功能 · "+r[2],mode:"func"});});
 TIMING.forEach(r=>{if(r.join(" ").toLowerCase().indexOf(q)>=0)out.push({label:r[0]+" · "+r[1],sub:"时长结构",mode:"timing"});});
 return out;
};
window.afterRender=function(){
 const bar=document.querySelector("#extraBar");
 if(bar&&window.EXTRA_BUTTONS)bar.querySelectorAll("button").forEach(b=>b.classList.toggle("on",b.dataset.mode===st.mode));
};
""" % (js(BANDS),js(CUE),js(FUNCS),js(TIMING))

cfg={
 "key":"ielts-speaking-v1","page_name":"口语题型策略","en_name":"Speaking",
 "tab":"speaking","brand_sub":"IELTS SPEAKING STRATEGY · S17 · 12 讲",
 "data":data,"extra_js":extra_js,
 "hero_text":{
  "chapter":"按 Part 1/2/3 逐讲拆解，先立结构与时长，再练展开与论证，最后落到录音复盘。",
  "bands":"官方四项评分标准名称对照；具体等级描述未登记，不作 band 断言。",
  "cue":"Part 2 cue card 展开流程：准备→开头→四 bullet 一线→收尾。",
  "func":"Part 3 五类功能：原因/影响/比较/解决/未来的答案框架。",
  "timing":"三部分官方时长结构一览。"},
 "hero_default":"配额 B 口语 6.0；本页练 Part 1–3 结构与展开，四标准只引官方名称，不作 band 级断言。",
 "hero_pills":["12 讲 + 4 附录","Part 1–3 全覆盖","四项标准名称","cue card 流程","Part3 功能分类","原创非真题"],
 "extra_buttons":[
  {"mode":"timing","label":"时长结构","title":"三部分官方时长"},
  {"mode":"cue","label":"cue card 流程","title":"Part 2 展开流程"},
  {"mode":"func","label":"Part3 功能","title":"五类问题答案框架"},
  {"mode":"bands","label":"四项标准","title":"官方评分标准名称"},
  {"mode":"chapter","label":"返回章节","title":"回到逐讲内容"}],
 "footer_note_html":'<div class="note"><strong>九 Tab 站点：</strong>本页是「口语题型策略」标签页；总览 <code>index.html</code> 另有发音、语法、对话、词汇、阅读、听力、写作、每周试题标签。各页进度独立存于浏览器本地。</div>',
 "footer_rules_html":'''
 <li>本页全部规则、例句、参考答句与练习题由本学习工作区<strong>原创编写</strong>；<strong>不是官方真题、不是官方参考答案、不是官方评分细则</strong>。所有答句均为自拟，不来自任何真实考题。</li>
 <li>官方依据：口语 11–14 分钟、三部分、Part 1/2/3 结构与时长 <code>[S5 §Summary / §Part 1 / §Part 2 / §Part 3]</code>；四项评分标准名称 <code>[S5 §Marking]</code>。</li>
 <li>短答 2–3 句、cue card 展开流程、Part 3 功能分类、周训练安排均为<strong>备考策略推断（通识/推断）</strong>，不是官方建议。<strong>官方 band descriptors 的具体等级描述尚未登记</strong>，本页不作任何 band 级断言。</li>
 <li><strong>无真题集与官方评分细则 PDF</strong>，本页不能替代 W15–W20 的完整计时模拟。进度存浏览器本地，<strong>与工作区题库 due 队列是两套独立机制</strong>；朗读用浏览器 TTS。</li>
''',
 "footer_sources_html":'''
 <li><a href="https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-speaking" target="_blank" rel="noopener">S5 · Speaking test format</a> · <a href="https://ielts.org/scores" target="_blank" rel="noopener">S6 · IELTS scoring in detail</a></li>
 <li><a href="https://ielts.org/news-and-insights/updates-to-ielts-test-delivery" target="_blank" rel="noopener">S7 · Updates to test delivery</a></li>
'''
}
io.open('s17_speaking.json','w',encoding='utf-8').write(json.dumps(cfg,ensure_ascii=False,separators=(',',':')))
print('s17 data ok: lessons',len(data),'quiz',sum(len(d['quiz']) for d in data))
