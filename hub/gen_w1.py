#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 papers.json：W1 基线诊断卷。原创仿真题，题型对齐官方格式，非官方真题。"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

def q(n, question, answer, ex, mistake=None, typ=None, options=None, audio=None):
    d = {"n": n, "q": question, "a": answer, "ex": ex}
    if mistake: d["mistake"] = mistake
    if typ: d["type"] = typ
    if options: d["options"] = options
    if audio: d["audio"] = audio
    return d

L1_SCRIPT = (
    "Good morning, Sunshine Travel Agency. How can I help you? "
    "Hi, I'd like to book a city tour for my family. "
    "Certainly. Could I have your name, please? "
    "It's Sarah Mitchell. M-I-T-C-H-E-L-L. "
    "And your phone number? "
    "It's oh-seven-seven-oh, nine-oh-oh, four-one-two. "
    "Great. How many people are in your group? "
    "There are four of us, two adults and two children. "
    "And which day would you prefer? "
    "Saturday, the fourteenth of June. "
    "OK. Would you like the morning tour or the afternoon tour? "
    "Afternoon, please. What time does it start? "
    "It starts at two p.m., and it lasts about three hours. "
    "And the cost? "
    "It's forty-five pounds per adult, and children are half price. "
    "Do we need to pay now? "
    "No, you can pay on the day. Just give me your email address. "
    "It's sarah dot mitchell at gmail dot com."
)

L2_SCRIPT = (
    "Welcome to the Riverside Community Centre. Let me give you a quick tour. "
    "The main entrance leads into the reception area. "
    "Directly opposite reception is the cafe, where you can get coffee and light snacks. "
    "To the left of the cafe is the library; it's a quiet area with computers and a reading room. "
    "Next to the library, towards the back of the building, you'll find the meeting rooms. "
    "There are three of them, and they can be booked by anyone with a membership. "
    "On the right-hand side of the building, just past reception, is the gym. "
    "Behind the gym is the swimming pool, which is open until nine in the evening. "
    "Finally, the children's playroom is at the back, between the meeting rooms and the pool. "
    "If you have any questions, ask at reception."
)

L3_SCRIPT = (
    "Hi Mark, how did your group presentation go? "
    "Not too bad, but we had a few problems. "
    "Oh? What happened? "
    "Well, first of all, our slides were too long. The tutor said we should cut them from thirty to about fifteen. "
    "That's fair. And the timing? "
    "We ran over by four minutes. She said we need to practise more. "
    "Did she comment on the content? "
    "Yes, actually she liked our research, but she said the conclusion was too weak. "
    "So what will you do? "
    "I'll rewrite the conclusion, and Lisa will shorten the slides. "
    "The tutor also suggested we add a visual aid. "
    "Sounds like a good plan."
)

L4_SCRIPT = (
    "Today we're looking at the urban heat island effect. "
    "Essentially, cities are significantly warmer than their rural surroundings. "
    "The main cause is that surfaces like concrete and asphalt absorb solar radiation during the day "
    "and release it slowly at night. "
    "Vegetation, by contrast, cools the air through evapotranspiration. "
    "A second factor is what we call the sky view factor: "
    "tall buildings reduce the amount of sky visible from the ground, trapping heat between them. "
    "Studies have shown that a city centre can be up to seven degrees Celsius warmer than nearby countryside. "
    "This has consequences, including higher energy use for air conditioning and increased health risks during heatwaves. "
    "Researchers suggest practical solutions such as green roofs, planting more street trees, "
    "and using reflective materials on roads."
)

R1_TEXT = (
    "Coffee was first cultivated in the Arabian Peninsula, where it was used in a drink called qahwa. "
    "By the fifteenth century, coffee had reached Yemen and then Mecca, and from there it spread across the Ottoman Empire. "
    "Coffeehouses became centres of conversation and business, and the first one in Europe opened in Venice in 1645. "
    "For a long time, the Ottoman Empire controlled the coffee trade by exporting only roasted or boiled beans, "
    "which could not be grown elsewhere. "
    "This monopoly ended in the late seventeenth century, when Dutch traders smuggled coffee plants to Java and Suriname. "
    "The plant then reached the Americas, where plantations were established in Brazil in the early eighteenth century. "
    "By the nineteenth century, Brazil had become the world's largest producer, a position it still holds today. "
    "In the twentieth century, instant coffee was developed, and consumption grew rapidly in Europe and North America. "
    "Today coffee is one of the most traded agricultural products in the world, "
    "and its production supports the livelihoods of millions of farmers."
)

R2_TEXT = (
    "A Growing Body of Evidence\n"
    "For decades, researchers have known that sleep affects how well we remember new information. "
    "Early studies focused on the amount of sleep, but recent work suggests that timing and quality matter just as much. "
    "One reason is that different stages of sleep appear to support different kinds of memory. "
    "\nDeep Sleep and Facts\n"
    "Slow-wave, or deep, sleep seems especially important for factual knowledge. "
    "In one experiment, participants learned a list of vocabulary items and then either slept normally or stayed awake. "
    "Those who slept remembered significantly more words the next morning, "
    "even when total rest time was matched. "
    "\nREM Sleep and Skills\n"
    "Rapid eye movement sleep, by contrast, is linked to procedural memory, such as how to perform a task. "
    "People who are trained on a motor skill and then get a full night's sleep usually perform better the following day. "
    "This improvement is thought to depend on the brain replaying the new pattern during REM sleep. "
    "\nPractical Implications\n"
    "These findings have obvious implications for students. "
    "Cramming all night may increase the time spent studying, but it removes the sleep stages that consolidate learning. "
    "The practical advice is simple: study in several shorter sessions and protect a full night's sleep before an exam."
)

R3_TEXT = (
    "Cities are often described as hostile to wildlife, but they can in fact support surprising levels of biodiversity. "
    "Parks, gardens, vacant lots and even roadside verges provide habitats for insects, birds and small mammals. "
    "A key factor is connectivity: isolated patches of green space tend to hold fewer species than areas linked by corridors. "
    "For this reason, many urban planners now design green corridors that connect parks through streets and riverbanks. "
    "Native plants are generally more valuable than ornamental ones, because local insects have evolved alongside them. "
    "However, urban wildlife also faces risks. "
    "Pollution, noise and collisions with buildings can reduce populations, and light pollution disrupts the behaviour of nocturnal animals. "
    "Despite these pressures, some species have adapted remarkably well. "
    "Urban foxes, pigeons and certain songbirds now live in close proximity to humans, "
    "and researchers continue to study how such species adjust their behaviour to city life."
)

paper = {
    "id": "W1",
    "title": "W1 基线诊断卷",
    "range": "11-16～11-22",
    "focus": "基线摸底：熟悉四科真实题型，练定位与计时；不预设起点",
    "listening": {
        "parts": [
            {"no": "Part 1", "type": "表单填空 Form completion（写 1 词或 1 数字）", "scene": "电话预订城市游览",
             "script": L1_SCRIPT,
             "questions": [
                q(1, "Surname: ________", "Mitchell", "定位词 “Could I have your name”。说话人拼读 M-I-T-C-H-E-L-L，答案为姓氏 Mitchell，勿写成全名。", "要求单写姓氏；把 Sarah 一起写入会失分。", "Form completion"),
                q(2, "Contact number: 07700 900 ________", "412", "定位词 “phone number”。原文 nine-oh-oh, four-one-two，题干已给前七位，只填末三位 412。", "数字逐个拼写，勿把 four-one-two 写成 142。", "Form completion"),
                q(3, "Number of people in group: ________", "4 / four", "定位词 “How many people”。原文 “There are four of us, two adults and two children”，总数 4。", "别误填 two adults 或 two children。", "Form completion"),
                q(4, "Preferred day: ________ (date)", "14 June / the 14th of June", "定位词 “which day”。原文 “Saturday, the fourteenth of June”，日期为 14 June。", "星期 Saturday 与日期同时出现，题目要 date。", "Form completion"),
                q(5, "Tour starts at ________ p.m.", "2 / two", "定位词 “What time does it start”。原文 “starts at two p.m.”，填 2。", "后面 “lasts about three hours” 是时长，不是开始时间。", "Form completion"),
                q(6, "Cost per adult: £________", "45", "定位词 “the cost”。原文 “forty-five pounds per adult”，成人每人 45 镑。", "儿童半价是干扰信息，题目问 per adult。", "Form completion"),
             ]},
            {"no": "Part 2", "type": "单项选择 Multiple choice + 简答 Short answer", "scene": "社区中心导览独白",
             "script": L2_SCRIPT,
             "questions": [
                q(7, "Where is the library?", "B", "原文 “To the left of the cafe is the library”，故 B。A 是 cafe 的位置，D 是 gym 的位置，均为干扰项。", "方位词多，边听边画简易平面图；opposite / next to / behind 要分辨。", "Multiple choice", ["A. Opposite reception", "B. To the left of the cafe", "C. Behind the pool", "D. Next to the gym"]),
                q(8, "How many meeting rooms are there?", "3 / three", "原文 “There are three of them”，直接得 3。", "别与 “three hours” 等其他数字混淆。", "Short answer"),
                q(9, "Who can book the meeting rooms?", "B", "原文 “can be booked by anyone with a membership”，即有会员资格者，选 B。", "anyone with a membership ≠ only staff。", "Multiple choice", ["A. Only staff", "B. Anyone with a membership", "C. Children", "D. Tourists only"]),
                q(10, "The swimming pool is open until ________ p.m.", "9 / nine", "定位 “swimming pool ... open until nine in the evening”，填 9。", "注意题干单位是 p.m.，不要换算成 21。", "Short answer"),
             ]},
            {"no": "Part 3", "type": "配对 Matching + 简答 Short answer", "scene": "两人复盘小组展示",
             "script": L3_SCRIPT,
             "questions": [
                q(11, "Slides were too long →", "C", "原文 “Lisa will shorten the slides”，选 C。", "配对题选项常重复使用，先划出人名再听动作。", "Matching", ["A. Practise more", "B. Mark will rewrite it", "C. Lisa will shorten them", "D. Add a visual aid"]),
                q(12, "Presentation ran over time →", "A", "原文 “We ran over by four minutes. She said we need to practise more”，选 A。", "four minutes 是超出时长，不是解决方案。", "Matching", ["A. Practise more", "B. Mark will rewrite it", "C. Lisa will shorten them", "D. Add a visual aid"]),
                q(13, "Conclusion was too weak →", "B", "原文 “I'll rewrite the conclusion”，说话人 I 是 Mark，选 B。", "需把 “I” 对应到 Mark（对话开头 Hi Mark 回应者即说话人）。", "Matching", ["A. Practise more", "B. Mark will rewrite it", "C. Lisa will shorten them", "D. Add a visual aid"]),
                q(14, "What did the tutor suggest adding?", "A visual aid", "原文 “The tutor also suggested we add a visual aid”，答案为视觉辅助材料。", "suggest 后才是建议，别答成结论或幻灯片。", "Short answer"),
             ]},
            {"no": "Part 4", "type": "笔记填空 Note completion（写 1–2 词）", "scene": "讲座：城市热岛效应",
             "script": L4_SCRIPT,
             "questions": [
                q(15, "Surfaces such as concrete absorb ________ during the day.", "solar radiation", "原文 “absorb solar radiation during the day and release it slowly at night”，填 solar radiation。", "答案须两词；只写 radiation 不完整。", "Note completion"),
                q(16, "Vegetation cools the air through ________.", "evapotranspiration", "原文 “cools the air through evapotranspiration”。", "该词长，听不清时按 音-/节 拼写：e-v-a-p-o-t-r-a-n-s-p-i-r-a-t-i-o-n。", "Note completion"),
                q(17, "Tall buildings reduce the ________.", "sky view factor", "原文 “A second factor is what we call the sky view factor: tall buildings reduce the amount of sky visible”，填术语本身。", "题干 “reduce” 与原文 “reduce the amount of sky visible” 同义改写。", "Note completion"),
                q(18, "City centre can be up to ________ degrees warmer.", "7 / seven", "原文 “up to seven degrees Celsius warmer”，填 7。", "别与第二部分 three hours 混。", "Note completion"),
                q(19, "Consequence: higher energy use for ________.", "air conditioning", "原文 “higher energy use for air conditioning”，填 air conditioning。", "'for' 后接用途，答案为名词短语。", "Note completion"),
                q(20, "Solution: ________ roofs.", "green", "原文 “such as green roofs”，填 green。", "另一方案 reflective materials 是道路用，题干限定 roofs。", "Note completion"),
             ]},
        ]
    },
    "reading": {
        "passages": [
            {"title": "Passage 1 · The History of Coffee",
             "type": "判断题 True/False/Not Given + 摘要填空 Summary completion",
             "text": R1_TEXT,
             "questions": [
                q(1, "The drink qahwa originated in the Arabian Peninsula.", "TRUE", "原文首句 “Coffee was first cultivated in the Arabian Peninsula, where it was used in a drink called qahwa”，直接对应。", "TRUE=原文一致；NOT GIVEN=原文未提。此题原文明确。", "True/False/Not Given"),
                q(2, "The first coffeehouse in Europe opened in Constantinople in 1645.", "FALSE", "原文 “the first one in Europe opened in Venice in 1645”，地点 Venice 与 Constantinople 冲突。", "题干偷换地点，选 FALSE。", "True/False/Not Given"),
                q(3, "The Ottoman monopoly lasted until Dutch traders took coffee plants abroad.", "TRUE", "原文 “This monopoly ended in the late seventeenth century, when Dutch traders smuggled coffee plants to Java and Suriname”，一致。", "注意 lasted until 与 ended when 是同义转述。", "True/False/Not Given"),
                q(4, "Brazil became the largest producer because its climate was the best in the world.", "NOT GIVEN", "原文只说巴西 18 世纪建种植园、19 世纪成最大生产国，未说明原因是气候最好。", "因果未在原文出现，不可推断为 TRUE。", "True/False/Not Given"),
                q(5, "By exporting only ________ beans, the Ottomans kept control of the coffee trade.", "roasted or boiled", "原文 “exporting only roasted or boiled beans, which could not be grown elsewhere”。", "摘要填空须逐词照抄原文，写 roasted or boiled。", "Summary completion"),
                q(6, "Coffee plantations were set up in Brazil in the early ________ century.", "eighteenth / 18th", "原文 “plantations were established in Brazil in the early eighteenth century”。", "题干已含 century，只填 eighteenth。", "Summary completion"),
                q(7, "In the ________ century, instant coffee was developed.", "twentieth / 20th", "原文 “In the twentieth century, instant coffee was developed”。", "注意不要把 nineteenth（巴西成最大生产国）误填。", "Summary completion"),
             ]},
            {"title": "Passage 2 · Sleep and Memory",
             "type": "段落标题配对 Matching headings + 单项选择 Multiple choice",
             "text": R2_TEXT,
             "questions": [
                q(8, "Which heading best matches Section A (A Growing Body of Evidence)?", "iii", "该段讲研究重心从“睡眠时长”转向“时机与质量”，主旨是研究视角的转变，对应 iii。", "标题配对看段落主旨，不要被段内举例带走。", "Matching headings", ["i. Deep sleep and factual memory", "ii. REM sleep and skill learning", "iii. A shift in research focus", "iv. Practical advice for students"]),
                q(9, "Which heading best matches Section B (Deep Sleep and Facts)?", "i", "该段用词汇实验说明深睡（slow-wave sleep）对事实性知识记忆的作用，对应 i。", "ii 属 C 段（REM 与技能），iv 属 D 段（对学生建议），注意区分。", "Matching headings", ["i. Deep sleep and factual memory", "ii. REM sleep and skill learning", "iii. A shift in research focus", "iv. Practical advice for students"]),
                q(10, "According to the passage, deep sleep is important for ________.", "B", "原文 “Slow-wave, or deep, sleep seems especially important for factual knowledge”，选 B。", "procedural memory 属 REM，勿混。", "Multiple choice", ["A. motor skills", "B. factual knowledge", "C. emotional control", "D. dream recall"]),
                q(11, "The vocabulary experiment showed that participants who slept ________.", "A", "原文 “Those who slept remembered significantly more words the next morning”，选 A。", "实验控制了总休息时间，排除“睡更久”的误解。", "Multiple choice", ["A. remembered more words", "B. slept for a shorter time", "C. forgot all the words", "D. were given easier words"]),
                q(12, "REM sleep is linked to ________.", "C", "原文 “linked to procedural memory, such as how to perform a task”，选 C。", "procedural = 技能/程序性记忆。", "Multiple choice", ["A. learning vocabulary", "B. recalling dates", "C. performing a motor task", "D. reading faster"]),
             ]},
            {"title": "Passage 3 · Biodiversity in Cities",
             "type": "句子完成 Sentence completion + 简答 Short answer + 是/否/未提及 Yes/No/Not Given",
             "text": R3_TEXT,
             "questions": [
                q(13, "Isolated green spaces tend to hold ________ species than connected ones.", "fewer", "原文 “isolated patches of green space tend to hold fewer species than areas linked by corridors”，填 fewer。", "完成句子须语法通顺：fewer species。", "Sentence completion"),
                q(14, "Planners design green ________ to connect parks through streets and riverbanks.", "corridors", "原文 “design green corridors that connect parks through streets and riverbanks”。", "填名词复数 corridors。", "Sentence completion"),
                q(15, "________ plants are more valuable than ornamental ones for local insects.", "Native", "原文 “Native plants are generally more valuable than ornamental ones”。", "句首填词需大写 Native。", "Sentence completion"),
                q(16, "How do cities support wildlife according to the passage?", "Parks, gardens, vacant lots and roadside verges provide habitats.", "原文第二句列举了公园、花园、空地与路边草地提供栖息地。", "简答须用原文名词短语，控制在字数内。", "Short answer"),
                q(17, "What problem does light pollution cause?", "It disrupts the behaviour of nocturnal animals.", "原文 “light pollution disrupts the behaviour of nocturnal animals”。", "勿答成 noise 或 collisions 的后果。", "Short answer"),
                q(18, "The author believes cities cannot support any wildlife.", "NO", "原文首句 “but they can in fact support surprising levels of biodiversity” 直接否定该说法。", "NO=与原文观点相反；NOT GIVEN=原文无此观点。", "Yes/No/Not Given"),
                q(19, "Urban foxes and pigeons have adapted to living near humans.", "YES", "原文 “Urban foxes, pigeons and certain songbirds now live in close proximity to humans”，一致。", "close proximity to humans = 与人类近距离生活。", "Yes/No/Not Given"),
                q(20, "The author states that connectivity matters more than native plants.", "NOT GIVEN", "原文分别说 connectivity 是关键因素、native plants 更有价值，但未比较二者孰轻孰重。", "出现两个论点 ≠ 有比较，属未提及。", "Yes/No/Not Given"),
             ]},
        ]
    },
    "writing": {
        "tasks": [
            {"task": "Task 1 · 柱状图 Bar chart", "type": "学术写作 1（≥150 词，建议 20 分钟）",
             "q": "The bar chart below shows the number of international students enrolled at a university in 2010, 2015 and 2020. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
             "data": "International students (numbers):\n2010 — China 620, India 340, Other Asia 410, Europe 280\n2015 — China 980, India 720, Other Asia 530, Europe 310\n2020 — China 1,150, India 1,240, Other Asia 690, Europe 300",
             "model": "The bar chart compares international student numbers at a university from four regions in three years: 2010, 2015 and 2020.\n\nOverall, enrolment from Asia rose sharply over the period, while the number of European students remained almost flat. China was the largest source in 2010 and 2015, but India overtook it by 2020.\n\nIn 2010, China supplied 620 students, well above India's 340 and Other Asia's 410; Europe contributed the fewest at 280. By 2015, Chinese numbers had climbed to 980 and Indian numbers had more than doubled to 720. Other Asia grew steadily to 530, whereas Europe edged up only slightly to 310.\n\nBy 2020, India reached 1,240, overtaking China's 1,150. Other Asia continued to rise to 690, while Europe fell back slightly to 300. The most striking change is therefore the gap between Asian and European intake, which widened considerably.",
             "why": [
                "开头段改写题目（compares ... from four regions in three years），避免照抄原句。",
                "Overview 必写：整体趋势（亚洲激增、欧洲持平）+ 最大亮点（印度反超中国）。缺 overview 会直接压低 Task Achievement。",
                "主体分两段：第一段写 2010→2015，第二段写 2015→2020 + 反超；按时间或按组块均可，关键是逻辑清楚。",
                "用数据支撑每个论断，并做比较（well above, more than doubled, overtook, edged up）。",
                "语言：过去时 + 趋势动词（climb, rise, fall back）+ 程度副词（sharply, slightly）；字数约 180，符合 ≥150。",
             ],
             "checklist": ["有 overview 吗？", "每个关键数字都有吗？", "做了至少两处比较吗？", "字数 ≥150、时间 ≤20 分钟吗？"]},
            {"task": "Task 2 · 议论文 Essay", "type": "学术写作 2（≥250 词，建议 40 分钟）",
             "q": "Some people believe that universities should focus on providing graduates with the skills needed in the workplace, while others think the main purpose is to develop students' critical thinking. Discuss both views and give your own opinion.",
             "model": "It is often argued that universities should equip students with practical job skills, whereas others believe their chief role is to cultivate critical thinking. This essay will examine both positions before arguing that a balance between the two is most beneficial.\n\nThose who emphasise employability point out that many graduates struggle to find work despite holding degrees. Employers frequently complain that new recruits lack practical abilities such as data analysis, project management and communication. From this perspective, universities have a duty to make courses more vocationally relevant, for example by including internships and applied projects.\n\nOn the other hand, a university education is not merely vocational training. Critical thinking enables graduates to question assumptions, evaluate evidence and adapt when their specialist skills become outdated. In a labour market that changes rapidly, the ability to learn independently may be more valuable than any single technical skill. Supporters of this view argue that narrowing the curriculum to short-term job needs would undermine intellectual development.\n\nIn my opinion, the two goals are not mutually exclusive. Universities should embed employability skills within a broad academic education, so that students gain both competence and the capacity to reflect. Such an approach produces graduates who can contribute immediately yet continue to grow throughout their careers.",
             "why": [
                "题型识别：Discuss both views + give your own opinion → 必须两段各讨论一方，再加明确个人立场。",
                "开头段改写题目 + 明确表态（a balance between the two），让考官一眼看到立场。",
                "主体段用“观点句 + 解释 + 举例”结构；employability 段举实习/项目，critical thinking 段举评估证据/适应变化。",
                "让步与平衡：用 On the other hand、whereas、not merely 等衔接，展示 Coherence and Cohesion。",
                "结尾重申立场并提出折中方案，避免引入新论点；字数约 265，符合 ≥250。",
             ],
             "checklist": ["两方都讨论了吗？", "个人立场明确吗？", "每段有例子吗？", "字数 ≥250、时间 ≤40 分钟吗？"]},
        ]
    },
    "speaking": {
        "sections": [
            {"part": "Part 1", "topic": "自我介绍与熟悉话题（4–5 分钟）",
             "questions": [
                q(1, "Where are you from, and how long have you lived there?", "", "答题框架：直接回答 + 一句扩展 + 一个细节。例：I'm from Chengdu, a city in south-west China, and I've lived there all my life except for two years at university.", "别只答一个单词；Part 1 期望 2–3 句自然回答。", "Familiar topic", None, "I'm from Chengdu, a city in south-west China, and I've lived there all my life except for two years at university."),
                q(2, "Do you work or are you a student? What do you like most about it?", "", "框架：状态 + 喜欢点 + 原因。例：I'm a student. What I enjoy most is the freedom to choose topics I'm genuinely curious about, especially in research projects.", "注意时态一致；用 What I enjoy most is ... 展示语法多样性。", "Familiar topic", None, "I'm a student. What I enjoy most is the freedom to choose topics I'm genuinely curious about, especially in research projects."),
                q(3, "What do you usually do in your free time?", "", "框架：习惯 + 频率 + 感受。例：I usually go running in the early evening, maybe three times a week, because it helps me clear my mind after a long day.", "频率表达（three times a week）是常见得分点。", "Familiar topic", None, "I usually go running in the early evening, maybe three times a week, because it helps me clear my mind after a long day."),
             ],
             "model": "Part 1 评分重点是流利与连贯：每问给 2–3 句，先直答再扩展，不要背长篇。三问参考答句已附在每题「朗读题干」按钮中，可逐句跟读并录音自查。",
             "why": ["每题控制在 20–35 秒。", "用 because / especially / except for 等自然连接。", "语速平稳，避免超过 3 秒停顿。"]},
            {"part": "Part 2", "topic": "Long turn 个人陈述（1 分钟准备 + 1–2 分钟连续说）",
             "questions": [
                q(1, "Describe a place you often visit to relax. You should say: where it is, how often you go there, what you do there, and explain why it helps you relax.", "", "结构：地点 → 频率 → 活动内容 → 原因。参考：One place I often go to is the riverside park near my home. I visit it almost every weekend. I usually walk along the river for about half an hour and sit on a bench reading. It helps me relax because there's very little noise and the views of the water calm me down. I'd say it's the small rituals, like buying a coffee on the way, that make it special.", "必须覆盖全部四个 bullet，否则 Task achievement（FC 维度）受损。", "Long turn", None, "One place I often go to is the riverside park near my home. I visit it almost every weekend. I usually walk along the river for about half an hour and sit on a bench reading. It helps me relax because there's very little noise and the views of the water calm me down. I'd say it's the small rituals, like buying a coffee on the way, that make it special."),
             ],
             "model": "按四个提示点依次展开，准备时写下 4 个关键词而非整篇稿。连续说满 1–2 分钟，被打断不要慌。",
             "why": ["1 分钟准备只记关键词：where / how often / what / why。", "开头套句 One place I often go to is ... 快速入题。", "结尾用 I'd say ... 做个人化收束，展示词汇与语法范围。"]},
            {"part": "Part 3", "topic": "抽象讨论（4–5 分钟）",
             "questions": [
                q(1, "Why do you think some people prefer relaxing outdoors rather than at home?", "", "框架：观点 + 理由 + 例证 + 回扣。例：I think it's mainly about a change of environment. At home you're surrounded by the same distractions, whereas outdoors the sights and sounds are different, which helps people switch off. My own experience is that a short walk outdoors resets my mood far better than staying on the sofa.", "Part 3 要“泛化”，不要只讲自己；用 I think it's mainly about ... 起句。", "Abstract discussion", None, "I think it's mainly about a change of environment. At home you're surrounded by the same distractions, whereas outdoors the sights and sounds are different, which helps people switch off. My own experience is that a short walk outdoors resets my mood far better than staying on the sofa."),
                q(2, "Do you think cities should provide more public spaces for relaxation?", "", "框架：立场 + 两层理由 + 让步。例：Yes, I do, for two reasons. First, not everyone has access to a private garden, so public parks reduce that inequality. Second, green spaces can improve mental health, which lowers healthcare costs in the long run. Admittedly, land in city centres is expensive, but the social benefits usually outweigh the cost.", "加入 Admittedly ... but ... 展示复杂句与平衡论证。", "Abstract discussion", None, "Yes, I do, for two reasons. First, not everyone has access to a private garden, so public parks reduce that inequality. Second, green spaces can improve mental health, which lowers healthcare costs in the long run. Admittedly, land in city centres is expensive, but the social benefits usually outweigh the cost."),
                q(3, "How might technology change the way people relax in the future?", "", "框架：趋势 + 两面 + 结论。例：Technology will probably make relaxation more personalised. For instance, apps can already guide meditation and adjust music to your mood. The downside is that screens may become another source of stimulation rather than rest. On balance, I think the best approach is to use technology as a tool, but set clear limits on it.", "用 For instance / The downside is / On balance 组织，体现连贯性。", "Abstract discussion", None, "Technology will probably make relaxation more personalised. For instance, apps can already guide meditation and adjust music to your mood. The downside is that screens may become another source of stimulation rather than rest. On balance, I think the best approach is to use technology as a tool, but set clear limits on it."),
             ],
             "model": "Part 3 回答按“概括性观点 → 解释 → 例子 → 回扣”展开，每题 40–60 秒；允许表达不确定（probably / may）。",
             "why": ["用泛化主语（people / cities），而非 I 独白。", "每段至少一处复杂句（whereas / which / admittedly）。", "结尾用 On balance / Overall 收束观点。"]},
        ]
    },
    "sourceNote": "原创仿真题，非官方真题、非官方答案。题型名称与作答要求依据 [S2 §Listening]、[S3 §Types of question]、[S4 §Academic Writing]、[S5 §Parts 1–3]；30/40、23/40 训练线依据 [S6 §Section band scores]。范文与详解为本工作区原创，官方 band descriptors 具体等级描述未登记，不作 band 断言。"
}

OUT = os.path.join(HERE, "papers.json")
with open(OUT, "w", encoding="utf-8") as f:
    json.dump([paper], f, ensure_ascii=False, indent=1)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
