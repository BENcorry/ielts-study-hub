"""生成 W3 卷并追加到 papers.json（不覆盖已有卷）。

主题依据：learning-plan.md W3（11-30～12-06，关联知识点 3、4）
+ status 显示作答记录为 0，故为「基线诊断 + 当前周次任务」卷。
原创仿真题，非官方真题、非官方答案。
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def q(n, stem, answer, ex, mistake=None, qtype=None, options=None, audio=None):
    obj = {"n": n, "q": stem, "a": answer, "ex": ex}
    if mistake:
        obj["mistake"] = mistake
    if qtype:
        obj["type"] = qtype
    if options:
        obj["options"] = options
    if audio:
        obj["audio"] = audio
    return obj


paper = {
    "id": "W3",
    "title": "W3 语法与同义替换基础卷",
    "range": "11-30～12-06",
    "focus": "基线诊断 + W3 计划任务：长难句主干拆解、学术词同义替换、屏幕键盘作答；尚未判分，按计划周次推断",
    "listening": {
        "parts": [
            {
                "no": "Part 1",
                "type": "表单填空 Form completion（写 1 词或 1 数字）",
                "scene": "语言中心课程登记",
                "script": "Good afternoon. Central Language Centre. How can I help you? Hello. I'd like to enrol on a course. Certainly. Could I have your surname first? It's Okafor. Could you spell that for me? Of course: O-K-A-F-O-R. Thank you. And your reference number? It's three-eight-one-oh-seven. Great. Which course are you interested in? Academic Writing. We have two levels: Elementary and Intermediate. I think Intermediate, please. The Intermediate group starts on the seventh of December. Is that right? Yes, the seventh of December. The fee is one hundred and eighty-five pounds. OK. I'll pay by card.",
                "questions": [
                    q(1, "Surname: ________", "Okafor", "定位词 “surname”；原文逐字拼读 O-K-A-F-O-R。", "拼写题按字母逐个核对，勿按发音猜写。", "Form completion"),
                    q(2, "Reference number: ________", "38107", "定位词 “reference number”；原文 three-eight-one-oh-seven → 38107。", "oh 是数字 0，不是字母 O 或单词 one。", "Form completion"),
                    q(3, "Course: ________", "Academic Writing", "原文 “Which course are you interested in? Academic Writing”。", "Elementary 和 Intermediate 是 level，不是 course。", "Form completion"),
                    q(4, "Level: ________", "Intermediate", "原文 “Elementary and Intermediate… I think Intermediate, please”。", "只填最终选择的级别，不要写两个。", "Form completion"),
                    q(5, "Course starts on: ________ (date)", "7 December / the seventh of December", "定位词 “starts”；原文 “the seventh of December”。", "日期填空不要写成星期或月份单独一项。", "Form completion"),
                    q(6, "Fee: £________", "185", "原文 “one hundred and eighty-five pounds”。", "注意 185 与 175 的听力辨析。", "Form completion"),
                ],
            },
            {
                "no": "Part 2",
                "type": "单项选择 Multiple choice + 简答 Short answer",
                "scene": "图书馆自习区导览独白",
                "script": "Welcome to the university library. On the ground floor, near the entrance, you'll find the printing area, so you can collect your handouts before you go up. The second floor is the silent study zone: no talking and no phone calls there. If you need to take online calls, the bookable group rooms on the third floor are the only suitable option. You must reserve those rooms online before you use them; there's no pay-at-the-door system. The café is also on the ground floor and stays open until eight p.m. Finally, please remember that the silent zone is busiest after four o'clock, so arrive early if you want a desk by the window.",
                "questions": [
                    q(7, "Which area is suitable for students who need to take online calls?", "C", "原文 “the bookable group rooms on the third floor are the only suitable option”。", "silent zone 明确禁止通话，不是答案。", "Multiple choice", ["A. The ground-floor café", "B. The second-floor silent zone", "C. The third-floor group rooms"]),
                    q(8, "What must a student do before using a group room?", "B", "原文 “You must reserve those rooms online before you use them”。", "原文明确否定 pay-at-the-door，A 是干扰项。", "Multiple choice", ["A. Pay at the door", "B. Reserve it online", "C. Ask the café staff"]),
                    q(9, "Where is the printing area?", "On the ground floor, near the entrance", "原文 “On the ground floor, near the entrance, you'll find the printing area”。", "简答控制在 3 词以内；写 ground floor 即可得分。", "Short answer"),
                    q(10, "What time does the café close?", "8 p.m. / eight p.m.", "原文 “stays open until eight p.m.”。", "四点钟是 silent zone 高峰，不是关门时间。", "Short answer"),
                ],
            },
            {
                "no": "Part 3",
                "type": "配对 Matching + 句子填空 Sentence completion",
                "scene": "两名学生讨论词汇笔记方法",
                "script": "Amir: I used to copy single words into a notebook, but now I write the whole sentence containing the word. It helps me see how the word behaves. Lisa: I do something different. I group new words by topic before I revise them, like transport or food. Amir: Do you translate them? Lisa: Only for very difficult ones. Translating every word interrupts the flow of a lecture, so I wait until afterwards. Amir: That makes sense. I also look at my notes the next morning, before class. Lisa: Me too. A quick check the next morning is much better than reading them once and forgetting them.",
                "questions": [
                    q(11, "Records example sentences rather than single words →", "A", "原文 Amir “I write the whole sentence containing the word”。", "先确定说话人，再匹配动作；不要把 Lisa 的做法混进来。", "Matching", ["A. Amir", "B. Lisa", "C. Both", "D. Neither"]),
                    q(12, "Groups words by topic before revising →", "B", "原文 Lisa “I group new words by topic before I revise them”。", "by topic 是 Lisa 的专属策略。", "Matching", ["A. Amir", "B. Lisa", "C. Both", "D. Neither"]),
                    q(13, "Reviews vocabulary the next morning →", "C", "Amir 说 “I look at my notes the next morning”，Lisa 回答 “Me too”，故两人都做。", "“Me too” 表示动作共享，易漏选 C。", "Matching", ["A. Amir", "B. Lisa", "C. Both", "D. Neither"]),
                    q(14, "Lisa says translating every word interrupts the ________ of a lecture.", "flow", "原文 “Translating every word interrupts the flow of a lecture”。", "句子填空务必用原文词；不要把 flow 改写成 pace。", "Sentence completion"),
                ],
            },
            {
                "no": "Part 4",
                "type": "笔记填空 Note completion + 图表标注 Labelling a diagram",
                "scene": "讲座：校园绿地与学习效果",
                "script": "Let me summarise the findings. Students who took a short walk among trees remembered roughly twenty percent more vocabulary than students who spent the same time indoors. We also measured attention. Surprisingly, attention recovered after only fifteen minutes outdoors. A follow-up study repeated the test in winter and found the same pattern. There are limitations, however. The participants were all university students, so we cannot assume the result applies to younger children. Now look at the plan of the site. There's a central lawn. The pond is to the north of the lawn, and the library is to the east. The entrance is in the south-west corner.",
                "table": [
                    ["Site plan", "Position relative to central lawn"],
                    ["Pond", "?"],
                    ["Library", "?"],
                    ["Entrance", "south-west corner"],
                ],
                "questions": [
                    q(15, "Vocabulary recall improved by about ________ percent after a walk.", "20 / twenty", "原文 “roughly twenty percent more vocabulary”。", "写 20 或 twenty 均可；不要加百分号重复题干。", "Note completion"),
                    q(16, "Attention recovered after only ________ minutes outdoors.", "15 / fifteen", "原文 “attention recovered after only fifteen minutes outdoors”。", "fifteen 与 fifty 区分。", "Note completion"),
                    q(17, "A follow-up study repeated the test in ________.", "winter", "原文 “repeated the test in winter”。", "follow-up 是定位词，后面紧跟季节。", "Note completion"),
                    q(18, "Limitation: all participants were ________ students.", "university", "原文 “The participants were all university students”。", "题目问参与者身份，不是研究地点。", "Note completion"),
                    q(19, "On the plan, the pond is ________ of the central lawn.", "north", "原文 “The pond is to the north of the lawn”。", "方位题按原文方向词填写，不要自行换参照物。", "Labelling a diagram"),
                    q(20, "On the plan, the library is ________ of the central lawn.", "east", "原文 “the library is to the east”。", "入口在 south-west corner 是干扰信息。", "Labelling a diagram"),
                ],
            },
        ]
    },
    "reading": {
        "passages": [
            {
                "title": "Passage 1 · How Vocabulary Is Learned",
                "type": "判断题 True/False/Not Given + 摘要填空 Summary completion",
                "text": """Learning a word is rarely a single event. Although learners often say they have learned a new item after seeing it once, research on vocabulary acquisition suggests that repeated encounters in different contexts are what make a word usable. In one often-cited classroom study, students who met a target word in four different texts recalled its meaning more accurately a week later than students who reviewed the same word four times on a single list. The implication is not that lists are useless; rather, a list provides a first sketch of meaning, while context supplies the boundaries of use.

This distinction matters for academic reading. A word such as significant may be glossed as important, but in a research article it also signals that a result is unlikely to be due to chance. A learner who knows only the everyday sense may follow the general argument yet miss the precise claim. For this reason, many tutors advise students to record the sentence containing a new word, not merely its translation.

Timing also plays a part. Reviewing vocabulary immediately after a lecture can feel productive, but a short delay forces the brain to retrieve the item rather than simply recognise it. In the study mentioned above, the group that reviewed after a two-day interval outperformed the group that reviewed immediately, even though both groups spent the same amount of time. The advantage was small but consistent across three separate tests.

Not all strategies work equally well for every learner. Copying a word ten times, for example, was found to be no better than writing it once, provided the learner could use it in a sentence. Nevertheless, the researchers cautioned that their sample was drawn from a single university and that longer-term retention was not measured.""",
                "questions": [
                    q(1, "A single encounter with a word is usually enough for active use.", "FALSE", "首段 “Learning a word is rarely a single event… repeated encounters … make a word usable” 直接否定题干。", "FALSE=与原文冲突；NOT GIVEN=原文未提。此处原文明确否定。", "True/False/Not Given"),
                    q(2, "The classroom study showed that word lists have no value.", "FALSE", "原文 “The implication is not that lists are useless; rather, a list provides a first sketch of meaning”。", "题干把 “并非无用” 偷换成 “毫无价值”。", "True/False/Not Given"),
                    q(3, "Knowing only the everyday sense of significant may hide the precise meaning of a research claim.", "TRUE", "原文 “A learner who knows only the everyday sense may follow the general argument yet miss the precise claim”。", "题干是对原句的同义转述。", "True/False/Not Given"),
                    q(4, "The study involved learners from several different universities.", "FALSE", "末段 “their sample was drawn from a single university”。", "several 与 a single 冲突，属明确否定。", "True/False/Not Given"),
                    q(5, "The group that reviewed after a two-day ________ scored higher.", "interval", "原文 “the group that reviewed after a two-day interval outperformed…”。", "摘要填空照抄原文名词。", "Summary completion"),
                    q(6, "A delay forces the brain to ________ the item rather than simply recognise it.", "retrieve", "原文 “forces the brain to retrieve the item rather than simply recognise it”。", "只填动词原形 retrieve。", "Summary completion"),
                    q(7, "The advantage was small but ________ across three separate tests.", "consistent", "原文 “The advantage was small but consistent across three separate tests”。", "不要改写为 stable；官方填空通常要求原文词。", "Summary completion"),
                ],
            },
            {
                "title": "Passage 2 · Why Cities Plant Trees",
                "type": "段落标题配对 Matching headings + 信息定位 Matching information + 单项选择 Multiple choice",
                "text": """A Urban trees were once treated mainly as decoration, but municipal planners now describe them as infrastructure. A mature tree intercepts rainfall, lowers surface temperature through shade and transpiration, and filters certain pollutants from the air. These services are difficult to price, which is why they are often omitted from council budgets.

B The benefits are not evenly distributed. A survey of one European city found that neighbourhoods with the lowest tree cover were also the hottest during summer heatwaves. Researchers cautioned that the survey could not prove that planting trees alone would remove the temperature gap, since housing density and traffic also contribute.

C Species choice has become controversial. Fast-growing species provide shade quickly but may have weak branches and short lifespans, while slower native species support more insects and birds. Some councils now plant a mixture, arguing that diversity reduces the risk that a single disease will destroy the entire urban forest.

D Maintenance, rather than planting, is often the real constraint. Young trees need watering for the first three summers, and roadsides compacted by traffic can prevent roots from establishing. Volunteer groups have helped in some districts, but their efforts are uneven and depend on continued funding.""",
                "questions": [
                    q(8, "Which heading best matches Section A (Urban trees as infrastructure)?", "iii", "A 段强调树木提供多种生态服务却不计入预算，主旨是 “More than decoration”。", "标题配对看整段主旨，不要被 budgets 一词带偏到 i。", "Matching headings", ["i. A hidden cost in council budgets", "ii. Choosing the right species", "iii. More than decoration", "iv. Unequal access to shade", "v. The challenge after planting"]),
                    q(9, "Which heading best matches Section B (Uneven distribution)?", "iv", "B 段核心是树冠覆盖少的社区更热，对应 “Unequal access to shade”。", "研究局限不是本段主旨。", "Matching headings", ["i. A hidden cost in council budgets", "ii. Choosing the right species", "iii. More than decoration", "iv. Unequal access to shade", "v. The challenge after planting"]),
                    q(10, "Which heading best matches Section C (Species choice)?", "ii", "C 段讨论速生树与本土树的取舍，对应 “Choosing the right species”。", "disease 只是混合种植的理由，不是段落标题。", "Matching headings", ["i. A hidden cost in council budgets", "ii. Choosing the right species", "iii. More than decoration", "iv. Unequal access to shade", "v. The challenge after planting"]),
                    q(11, "Which section says local volunteers help, but their contribution is inconsistent?", "D", "D 段 “Volunteer groups have helped in some districts, but their efforts are uneven”。", "信息定位题按关键词 volunteer 快速回原文。", "Matching information", ["A. Section A", "B. Section B", "C. Section C", "D. Section D"]),
                    q(12, "What did the survey in Section B find?", "A", "原文 “neighbourhoods with the lowest tree cover were also the hottest”，说明二者相关；研究者同时强调不能证明因果。", "B 把相关性说成因果，是典型干扰。", "Multiple choice", ["A. Low tree cover and high summer heat often occurred together", "B. Planting trees alone was proven to remove the temperature gap", "C. Traffic was the only cause of hotter neighbourhoods", "D. Councils had stopped including trees in their budgets"]),
                    q(13, "Why do some councils plant a mixture of species?", "B", "原文 “diversity reduces the risk that a single disease will destroy the entire urban forest”。", "A 是速生树种的优点，不是混合种植的理由。", "Multiple choice", ["A. To produce shade as quickly as possible", "B. To reduce the risk of losing all trees to one disease", "C. To avoid watering young trees", "D. To make streets look more decorative"]),
                ],
            },
            {
                "title": "Passage 3 · The Slow Reading Debate",
                "type": "人物配对 Matching features + 句尾配对 Matching sentence endings + 句子填空 Sentence completion + 简答 Short answer",
                "text": """For more than a decade, universities have assumed that students who grow up with screens automatically read academic material well online. Two researchers, Professor Lena Fischer and Dr Marcus Reed, have challenged this assumption from different directions.

Fischer studies reading behaviour in libraries. She observes that students working on laptops move between tabs far more often than readers of printed journals turn pages. The interface makes jumping between sections effortless, and what is effortless becomes a habit. Her own surveys suggest that long arguments are frequently skimmed for headings and keywords. She calls the habit of checking notifications while reading continuous partial attention. Her practical advice is simple: print a difficult article before annotating it, because marking a screen still feels temporary to many students.

Reed, by contrast, designs controlled comprehension tests. In his best-known experiment, participants read either a 600-word article or a 2,000-word article on a screen and then answered ten questions. Comprehension scores were almost identical for the short text, regardless of format. For the longer text, however, screen readers scored noticeably lower. Reed concludes that the medium itself is not the problem; the problem appears when length and navigation demands combine. Fischer accepts the conclusion but cautions that the sample size was small and that the participants were all first-year students.

Both researchers agree on one point: teaching students to recognise when a text requires slow reading is more useful than banning devices. Departments that have tried this approach report that students become more aware of their own habits, although no large-scale study has yet confirmed the effect.""",
                "questions": [
                    q(14, "Who argues that digital interfaces encourage skimming of long arguments?", "A", "第二段 “Her own surveys suggest that long arguments are frequently skimmed for headings and keywords”。", "人物配对题先圈人名，再找观点动词 argues/suggests。", "Matching features", ["A. Professor Lena Fischer", "B. Dr Marcus Reed", "C. Both", "D. Neither"]),
                    q(15, "Who found almost no format difference for a short text?", "B", "第三段 Reed 的实验中 “Comprehension scores were almost identical for the short text”。", "Fischer 也接受该结论，但实验由 Reed 完成；题干问 Who found，选 B。", "Matching features", ["A. Professor Lena Fischer", "B. Dr Marcus Reed", "C. Both", "D. Neither"]),
                    q(16, "Long academic texts on screens tend to be skimmed because", "B", "第二段 “The interface makes jumping between sections effortless”。", "句尾配对要检查语法衔接与时态一致。", "Matching sentence endings", ["A. students never learn academic vocabulary", "B. the interface makes jumping between sections easy", "C. libraries have stopped buying printed journals"]),
                    q(17, "Fischer recommends that students", "A", "第二段 “print a difficult article before annotating it”。", "recommend 后接建议动作，不要选 “avoid digital sources”（原文未提）。", "Matching sentence endings", ["A. print a difficult article before annotating it", "B. avoid digital sources altogether", "C. read only short texts"]),
                    q(18, "Reed's experiment compared a 600-word article with a ________-word article.", "2,000 / 2000", "第三段 “either a 600-word article or a 2,000-word article”。", "题干已含 -word，只填数字。", "Sentence completion"),
                    q(19, "Fischer warned that the ________ of Reed's study was small.", "sample size", "第三段 “Fischer… cautions that the sample size was small”。", "caution 是负面评价定位词。", "Sentence completion"),
                    q(20, "What term does Fischer use for checking notifications while reading?", "Continuous partial attention", "第二段 “She calls the habit of checking notifications while reading continuous partial attention”。", "简答可用原文短语，首字母大小写不影响。", "Short answer"),
                ],
            },
        ]
    },
    "writing": {
        "tasks": [
            {
                "task": "Task 1 · 表格 Table",
                "type": "学术写作 1（≥150 词，建议 20 分钟）",
                "q": "The table below shows the percentage of students at a college who used four different study methods in 2022 and 2025. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
                "data": "Study method | 2022 | 2025\nLibrary study | 68% | 54%\nOnline videos | 31% | 62%\nGroup discussion | 45% | 49%\nPrinted textbooks | 74% | 58%",
                "model": """The table compares how often students at a college used four study methods in 2022 and 2025.

Overall, the most striking change was the rapid growth in the use of online videos, while traditional resources such as printed textbooks and library study became less popular. Group discussion changed very little over the period.

In 2022, printed textbooks were the most common method, used by 74% of students, followed by library study at 68%. By contrast, only 31% watched online videos, and 45% took part in group discussion. By 2025, however, online videos had risen to 62%, overtaking both group discussion, which edged up to 49%, and library study, which fell to 54%.

The decline in printed textbook use was also considerable, from 74% to 58%, a drop of 16 percentage points. Library study fell by 14 points over the same period. Although group discussion remained the least changed method, its small increase of four points was dwarfed by the 31-point rise in online video use. Thus, the table suggests a clear shift towards digital, self-directed preparation.""",
                "why": [
                    "题型识别：表格含两列年份、四行方法 → 按“整体变化 + 两组对比”组织，不逐格抄数。",
                    "开头段改写题目（compares how often students… used four study methods），避免照抄 original sentence。",
                    "Overview 必写：在线视频激增、传统资源下降、小组讨论基本稳定。",
                    "主体段按时间推进：2022 起点 → 2025 变化，并做 overtaking / edged up / fell 等比较。",
                    "用词精确：percentage points 表示百分点，不能写成 percent；数字保留关键值即可。",
                    "语言：过去时 + 趋势动词（rise, fall, overtake）+ 程度副词（considerably, slightly）；全文约 190 词，符合 ≥150。",
                ],
                "checklist": [
                    "有 overview 吗？",
                    "最关键的反超（online videos 超过 library study）写到了吗？",
                    "至少做了两处比较吗？",
                    "percent 与 percentage points 区分了吗？",
                    "字数 ≥150、时间 ≤20 分钟吗？",
                ],
            },
            {
                "task": "Task 2 · 议论文 Essay（advantages-disadvantages）",
                "type": "学术写作 2（≥250 词，建议 40 分钟）",
                "q": "Some students use translation tools when reading academic texts in a second language. Do the advantages of this practice outweigh the disadvantages? Give reasons and include examples from your own experience.",
                "model": """Translation tools have become a routine part of studying in a second language, and it is understandable that students turn to them when an article contains unfamiliar terminology. Although such tools can reduce frustration and save time, I believe their disadvantages are greater when they replace, rather than support, careful reading.

The main advantage is access. A student who meets a dense paragraph in a specialist article can obtain a rough rendering within seconds, which makes the text less intimidating and allows the reader to continue. This can be particularly valuable in the first weeks of a course, when the vocabulary gap between everyday language and academic writing is at its widest. In my own reading, a quick check of one technical phrase has often prevented me from misinterpreting an entire sentence.

There are, however, serious drawbacks. First, a machine translation may be grammatically plausible but conceptually wrong. Academic arguments often depend on small distinctions, for example between correlation and causation, and an inaccurate translation can hide precisely the point the author is making. Second, immediate translation discourages the learner from using context clues, which is the skill that makes later reading faster. If every unknown word is resolved externally, the student never practises inferring meaning from surrounding sentences. Finally, over-reliance can weaken writing: phrases borrowed from a translated passage may sound unnatural when reused in an essay.

The better approach is to treat translation as a last step rather than a first one. Students can read a paragraph once without help, mark the words that block understanding, and check only those items afterwards. In this way, the tool supports comprehension without taking over the learning process. For these reasons, I would argue that the disadvantages of unrestricted translation outweigh its benefits, although its careful, limited use clearly has a place.""",
                "why": [
                    "题型识别：Do the advantages outweigh the disadvantages? → 两段分别写利弊，结尾给出明确权衡结论。",
                    "开头段先承认工具的合理性，再表态 disadvantages are greater when they replace careful reading，立场有条件、不绝对。",
                    "利段用 access 作主题句，举“专业术语初读”的例子，并回扣个人经历（题目要求）。",
                    "弊段三层：译文可能概念性错误（correlation vs causation）、削弱猜词能力、影响写作自然度；用 First / Second / Finally 展开。",
                    "结尾提出折中方案（translation as a last step），再明确回答 outweigh 问题，不引入新论点。",
                    "语言：让步 Although / Admittedly、条件句 If、分词短语作状语；全文约 300 词，符合 ≥250。",
                ],
                "checklist": [
                    " advantages 与 disadvantages 各成一段了吗？",
                    "结尾给出 outweighed 的明确判断了吗？",
                    "包含个人经验例子了吗？",
                    "字数 ≥250、时间 ≤40 分钟吗？",
                ],
            },
        ]
    },
    "speaking": {
        "sections": [
            {
                "part": "Part 1",
                "topic": "熟悉话题：学习习惯与词汇（3 问）",
                "questions": [
                    q(1, "Do you usually take notes when you study? Why or why not?", "", "框架：习惯 + 方式 + 原因。例：Yes, I do, but only when the material is difficult. I write keywords in the margin rather than full sentences, because that forces me to think about what actually matters.", "Part 1 先直答 Yes/No，再给一句原因；不要背长段。", "Familiar topic", None, "Yes, I do, but only when the material is difficult. I write keywords in the margin rather than full sentences, because that forces me to think about what actually matters."),
                    q(2, "What do you do when you meet a new word while reading?", "", "框架：动作 + 条件 + 后续。例：I usually try to guess the meaning from the sentence first. If the word keeps appearing, I look it up and write down the whole sentence, not just the translation.", "用 first / if 展示简单复合句，保持自然语速。", "Familiar topic", None, "I usually try to guess the meaning from the sentence first. If the word keeps appearing, I look it up and write down the whole sentence, not just the translation."),
                    q(3, "Do you prefer reading on a screen or on paper? Why?", "", "框架：偏好 + 对比 + 理由。例：I prefer paper for difficult texts, because I can see the structure of the whole argument at a glance. For short articles, though, a screen is more convenient.", "用 though / because 做对比，避免只答 I prefer paper。", "Familiar topic", None, "I prefer paper for difficult texts, because I can see the structure of the whole argument at a glance. For short articles, though, a screen is more convenient."),
                ],
                "model": "Part 1 三问各 2–3 句：直接回答 → 一句扩展 → 一个具体细节。参考答句已附在每题朗读按钮，可逐句跟读录音。",
                "why": ["每题 20–35 秒，不要超过 45 秒。", "用 because / though / if 连接，展示基本语法范围。", "保持语速平稳，停顿不超过 3 秒。"],
            },
            {
                "part": "Part 2",
                "topic": "Long turn 个人陈述（1 分钟准备 + 1–2 分钟连续说）",
                "questions": [
                    q(1, "Describe an English word or phrase that you find useful. You should say: what it is, where you learned it, how you use it, and explain why it is useful to you.", "", "结构：词语 → 来源 → 使用场景 → 原因。参考：A phrase I find really useful is 'on the whole'. I first came across it in an article I was reading for my English course, and at the time I thought it was just a formal way of saying 'generally'. I now use it when I need to give a balanced opinion, especially in writing, because it tells the reader that I am about to sum up rather than introduce a new point. What makes it useful is that it buys me a moment to organise my thought. It sounds natural, and it helps me sound less categorical. I've also started using it in conversations when I want to soften a strong statement.", "四个 bullet 必须全部覆盖；建议在 1 分钟准备时只写四个关键词。", "Long turn", None, "A phrase I find really useful is 'on the whole'. I first came across it in an article I was reading for my English course, and at the time I thought it was just a formal way of saying 'generally'. I now use it when I need to give a balanced opinion, especially in writing, because it tells the reader that I am about to sum up rather than introduce a new point. What makes it useful is that it buys me a moment to organise my thought. It sounds natural, and it helps me sound less categorical. I've also started using it in conversations when I want to soften a strong statement."),
                ],
                "model": "按 cue card 四个提示点顺序展开，准备时只记关键词：word / source / use / reason。连续说 1–2 分钟，被打断不必重启。",
                "why": ["开头用 A phrase I find really useful is ... 快速点题。", "四个 bullet 各有一句以上内容，避免原因一笔带过。", "结尾用 What makes it useful is ... 做个人化收束，展示语法多样性。"],
            },
            {
                "part": "Part 3",
                "topic": "抽象讨论：语言学习与词汇（3 问）",
                "questions": [
                    q(1, "Why do you think some people find vocabulary harder than grammar?", "", "框架：概括观点 + 两层理由 + 例子。例：I think it's because grammar gives you a system, while vocabulary feels much more open-ended. Once you understand a rule, you can apply it to thousands of sentences, but each new word has its own meaning, pronunciation and collocations. In my experience, I can predict how a verb behaves, yet I still have to meet a word several times before I can use it naturally.", "Part 3 要泛化（some people / learners），不要只讲自己。", "Abstract discussion", None, "I think it's because grammar gives you a system, while vocabulary feels much more open-ended. Once you understand a rule, you can apply it to thousands of sentences, but each new word has its own meaning, pronunciation and collocations. In my experience, I can predict how a verb behaves, yet I still have to meet a word several times before I can use it naturally."),
                    q(2, "Do you think schools should teach students how to guess meaning from context?", "", "框架：立场 + 理由 + 让步。例：Yes, definitely. Words cannot be looked up every time, especially in an exam or a fast conversation, so guessing keeps communication moving. It also trains students to notice how words are used rather than just what they mean. Admittedly, guessing can be wrong, so teachers should ask students to check their guesses later.", "加入 Admittedly 让步句，展示平衡论证与复杂句。", "Abstract discussion", None, "Yes, definitely. Words cannot be looked up every time, especially in an exam or a fast conversation, so guessing keeps communication moving. It also trains students to notice how words are used rather than just what they mean. Admittedly, guessing can be wrong, so teachers should ask students to check their guesses later."),
                    q(3, "How might translation tools change language learning in the future?", "", "框架：趋势 + 两面 + 结论。例：They will probably make learning more immediate, because learners can understand a text without waiting for a teacher. The risk is that people may stop noticing patterns in the language itself. On balance, I think the tools will become normal, but good learners will still need the patience to work things out for themselves.", "用 probably / may 表达不确定；用 On balance 收束。", "Abstract discussion", None, "They will probably make learning more immediate, because learners can understand a text without waiting for a teacher. The risk is that people may stop noticing patterns in the language itself. On balance, I think the tools will become normal, but good learners will still need the patience to work things out for themselves."),
                ],
                "model": "Part 3 按“概括性观点 → 解释 → 例子 → 回扣”展开，每题 40–60 秒；允许表达不确定。",
                "why": ["用泛化主语（learners / schools / people），而非 I 独白。", "每题至少一处复杂句（while / once / although / so）。", "结尾用 On balance / Admittedly 等标记，体现连贯性。"],
            },
        ]
    },
    "sourceNote": "原创仿真题，非官方真题、非官方答案。题型名称与作答要求依据 [S2 §Listening]、[S3 §Types of question]、[S4 §Academic Writing]、[S5 §Parts 1–3]；不作任何 band 6/7 级断言。本卷按 learning-plan.md W3（11-30～12-06，关联知识点 3、4）出题；因 status 显示作答记录为 0，采用「基线诊断 + 当前周次任务」组合，尚未判分，按计划周次推断。范文与详解为本工作区原创，官方 band descriptors 具体等级描述未登记。",
}

OUT = os.path.join(HERE, "papers.json")
with open(OUT, encoding="utf-8") as f:
    papers = json.load(f)

if any(p.get("id") == paper["id"] for p in papers):
    raise SystemExit("paper id already exists: " + paper["id"])

papers.append(paper)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(papers, f, ensure_ascii=False, indent=1)
print("appended", paper["id"], "to", OUT, "total papers:", len(papers))
