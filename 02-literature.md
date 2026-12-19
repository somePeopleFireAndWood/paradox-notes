# 「无」与「悖」的相关研究查新初稿

**检索日期：2026-12-18**  
**范围：** 对照原始研究笔记所提出的四类值（真 T、假 F、无 N、悖 P）、有向依赖图、只把悖局限于循环核心的设想、对悖的非自指观察、语境／层级，以及复仇悖论。此稿做文献定位与差异分析，不主张新方案已形式化或已解决一般语义悖论。

## 初步结论

最贴近「用有向图把语义依赖结构显式画出，再研究悖性发生在哪里」的既有工作，是 Rabern、Rabern 与 Macauley 的危险引用图研究，以及 Beringer 与 Schindler 随后的算术真谓词引用图研究。后者在第 4 节直接把图分成 core 与 periphery，并试图把悖性定位到 core 内的引用结构。这与笔记中的「局部化」问题高度相关，是优先逐段对读的直接先例。区别是这些工作研究 Kripke 式部分真值、groundedness 和图的危险性；其“悖性”不是笔记中预设的独立 P 值，更没有把 P 公理化为“若且唯若自指”。

把“某句为悖”作为另一句的内容，并不等于在“每个提及悖性的句子都继承 P”这一传播原则已成立。近期确有把真谓词和悖性谓词放进同一算术语言的形式研究；这使「B：A 是悖的」值得作为独立语句的语义规则来检验，但并不替本笔记决定 B 为真、P 或其他值。相近的四值系统也已存在，例如 Castaldo 的 SP 语义，其值恰为真、假、悖、未定义；然而该系统为整个语言指定了运算表和固定点过程，与“悖只可能由自指引起”的构想不同。简单增加一个值不能自行解决悖性、否定、合取、观察语句或复仇句的规则问题。

“相同句面、不同语义状态／评价”也有重要先例。Simmons 将之称作 Repetition，讨论同样措辞何以在对悖论的推理中再现为语义上无问题的表达式；Sagi 对 Simmons、Glanzberg 的语境论做了进一步审查，主张上下文变化牵涉评价语境，并非只变更使用语境。它们为笔记中“同一句正文为何可能有不同属性”提供可检验的对照，但属于语境论方案，不等于句子身份、语义状态或观察层次的完整理论。

Yablo 的序列是必要边界：它挑战“悖性必须由直接自指或有限环路造成”，却不自动否定图论分析。Beringer 与 Schindler 进一步将 Yablo 结构作为依赖图模式讨论，并提出但未证明其危险图猜想。因此，若将来保留“悖必自指”，必须先精确定义自指是否覆盖无限间接依赖、双路径或某种循环；不能把它当成已经得到文献支持的前提。

## 文献逐项

### 1. Gaifman：Pointers to truth

**书目信息：** Haim Gaifman, “Pointers to Truth,” *The Journal of Philosophy* 89(5), 1992, 223–261。DOI／出版记录：[JSTOR / DOI](https://doi.org/10.2307/2027167)。相关早期前身：Haim Gaifman, “Operational Pointer Semantics: Solution to Self-Referential Puzzles I,” *Proceedings of the Second Conference on Theoretical Aspects of Reasoning about Knowledge* (TARK 1988), 43–59；[DBLP 书目记录](https://dblp.org/rec/conf/tark/Gaifman88.html)。

**核实状态：** 标题、作者、年份、期刊卷期页码由 OpenAlex/Crossref 书目元数据相互核对；Columbia 作者站点对本次抓取返回 403，未取得论文正文。故下述内容是研究路径级别的定位，不是本次逐页读原文所得。Beringer–Schindler 论文 §1 将 Gaifman 列为其讨论的 pointer semantics 先行研究，并参考其 1992 年论文（该文参考文献表第 492 印刷页）。

**与笔记的关系／差异：** “pointer semantics”提示可将句子的语义评估表示为依赖／指针传播过程；这与把命题视为有向依赖图节点非常接近。当前可核证来源不足以断言 Gaifman 已提出与四类标签相同的 P/N 划分、局部悖性规则或观察者规则。应把它作为追索核心文献，而非预先称为本构想的完整先例。

**定位与限制：** 期刊页码 223–261 来自书目记录；本次未核实其中具体命题、公式和论证页码。后续须取得 JSTOR／作者可公开版本，再检查该文的 pointer 定义、赋值迭代、稳定／不稳定指针、循环案例。

### 2. Rabern、Rabern、Macauley：危险引用图

**书目信息：** Landon Rabern, Brian Rabern, Matthew Macauley, “Dangerous Reference Graphs and Semantic Paradoxes,” *Journal of Philosophical Logic* 42(5), 2013（在线发表 2012），727–765。[DOI](https://doi.org/10.1007/s10992-012-9246-2)。[Springer 原文摘要与书目页](https://link.springer.com/article/10.1007/s10992-012-9246-2)。作者档案列有可下载 PDF：[Brian Rabern 论文列表](https://brianrabern.net/)，文件链接在本次环境返回 403，未读到全文。

**证据（出版方摘要）：** 摘要说明作者在可数无穷命题语言中，以指称赋值提取图论引用结构，并定义 dangerous 与 precarious reference graphs；证明底层无向图（underlying undirected graph）存在危险定向，当且仅当它含环；危险有限图被 ungroundedness 完全刻画。无限无环图的危险性刻画仍是开放问题；摘要还提到无穷出度的必要条件及与 Cook、Yablo 的比较。

**与笔记的关系／差异：** 这是“有向图＋悖论结构分类”的直接先例。摘要明确指出无限无环图尚未完全刻画，提醒不能将有向边、回路或图中的任何局部循环简单等同于 P。本文的“dangerous”是图／句子在特定语义框架下无可接受解释的技术性质；不能直接认作笔记中的第四真值。摘要也不声称悖性一定是直接自指；其无环无限图恰是 Yablo 边界问题所在。

**定位与限制：** 以上仅依据 Springer 摘要与书目页；未能核对定义和定理的原文页码。出版方 PDF 链接有登录／抓取限制。要精读的是摘要所述 finite graph 定理及 infinite acyclic graph 开放问题对应段落。

### 3. Beringer 与 Schindler：算术真理论中的引用图、core 与 periphery

**书目信息：** Timo Beringer & Thomas Schindler, “A Graph-Theoretic Analysis of the Semantic Paradoxes,” *The Bulletin of Symbolic Logic* 23(4), 2017, 442–492。正式刊物 DOI：[10.1017/bsl.2017.37](https://doi.org/10.1017/bsl.2017.37)。[慕尼黑大学公开作者存档 PDF](https://epub.ub.uni-muenchen.de/68793/1/graphtheoretic_analysis_of_the_semantic_paradoxes.pdf)。本次直接取得并通读了该 PDF 文本。

**原文证据与定位（以下是论文印刷页码）：**

- 摘要，印刷页 442：将一阶算术与原始真谓词结合，以语义依赖定义 reference graph（rfg），再以可接受真值装饰定义悖性；作者称所得悖性与 Kripke-paradoxicality 一致。作者把依赖图展开为树、给树赋值再折回图，并称悖性是在第三步折回时出现；“core/periphery”用于继续定位悖性结构。摘要同时明确危险 rfg 的完全刻画仍是猜想。
- §2.5，印刷页 453–454，定义 2.8、2.10、2.13：rfg 是有指定根的有向图，节点可由根到达，每节点依赖其出邻点；“可接受装饰”要求逐点满足特定 valuation scheme。该文定义的 r-paradoxical 不是没有唯一标签的任意意义，而是“没有任何一个 rfg 能接受可接受装饰”。因此其定义依赖具体语言、依赖关系和 valuation scheme。
- §4.1，印刷页 465，定义 4.1：以 bivalent 节点定义图的 core，以 univalent 节点定义 periphery；论文将“模糊／未定”的图内位置与 grounded、univalent 外围区分开。印刷页 470 的推论说明悖句／hypodoxical 句的每个引用图都有非空 core。
- §4.5，印刷页 474，推论 4.21–4.24：树状 rfg 不会是 r-paradoxical；悖句的每个 rfg 必须含有有向环或 double path；有限 rfg 危险当且仅当含有有向环。对危险图的一般结构刻画仍以猜想表述：包含 liar 图的 subdivision 或 Yablo 图的 finitary minor；该猜想没有被本文证明。

**与笔记的关系／差异：** 在已核实文献中，这是“悖性局部化”最直接的既有框架：既有有向引用图，也明确定义 core/periphery 并研究悖性所依赖的图结构。它支持把“全图标记”与“悖性依赖核心”拆开考察。但它的 core 是该模型下的双价／多装饰结构性概念，不等于笔记提出的“每个悖节点必定自指”。此外，论文考虑互引以及无限依赖；有限环定理本身并未推广成所有悖性都源于自指环。

**限制：** 它使用 true/false/undefined 的 Kripke 式框架以及 acceptable decoration，不采用“无=对象不存在、悖=特定自指状态”的笔记定义。全篇所称 dangerous 分类问题有未解决部分，文中的 Yablo 图条件明确是猜想。更准确的借鉴方式是比较其图编码、core 判据和局部化定理，不是把术语一对一移植。

### 4. Yablo：无自指的悖论边界

**书目信息：** Stephen Yablo, “Paradox without Self-Reference,” *Analysis* 53(4), 1993, 251–252。[DOI](https://doi.org/10.1093/analys/53.4.251)。作者公开短文：[MIT PDF](https://www.mit.edu/~yablo/pwsr.pdf)。本次已读取原文，全文两页。

**原文证据与定位：** 第 251 页开篇区分“自指足以造成悖论”与“某种自指是悖论所必需”；随后构造无限句列 S₁、S₂……，每个 Sₙ 声称其后的每个句子都不真。第 252 页给出反证：若某个 Sₙ 为真，则 Sₙ₊₁ 为假而其后的句子皆不真，故 Sₙ₊₁ 实际为真；所以所有 Sₙ 都不真，进而每个 Sₙ 所说成立、每个 Sₙ 都真，矛盾。Yablo 据此主张直接／中介自指均非 Liar 式悖论必要条件。

**与笔记的关系／差异：** 它是“悖必须自指”的强边界，不能略过。图论上，这类句子形成无限有向后继依赖，常被用于测试无环无限图是否能有悖性；Beringer–Schindler §4.5 印刷页 474 明确把 double path 与 Yablo 序列联系起来，并提出未证的危险图猜想。故可以说无限图结构仍可能具有关键循环／重叠特征，但不可说 Yablo 已被消解或证明为普通自指。

**限制：** Yablo 论文很短，未建立一般有向图语义；无自指结论依赖其对“自指／循环”的论证标准。后续文献对这条序列是否以某种方式间接自指有争议。此稿仅报告作者原始主张与图论框架中的处理，不裁决争论。

### 5. Castaldo：固定点模型中的悖性谓词与四种值

**书目信息：** Luca Castaldo, “Fixed-point models for paradoxical predicates,” *The Australasian Journal of Logic* 18(7), 2021, 688–723。[期刊页（含原文 PDF 链接）](https://ojs.victoria.ac.nz/ajl/article/view/6576)。本次下载期刊 PDF 并读取正文，以下按印刷页码定位。

**原文证据与定位：** §5.1，印刷页 701，定义 5.1：SP 值域明确为 {1, 0, p, u}，分别为真、假、悖、undefined；给出逻辑运算表。§5.13，印刷页 706：定义 SP Kripke Jump，通过真、假、悖三部分集合的算子构造固定点。§7.1，印刷页 715：作者承认对象语言不能表达句子恰有悖或 undefined；加入对应谓词可能造出 revenge sentences。正文 §7（印刷页 714）也指出，这个 P 值扩展不是从“添加悖值”开始，而是从为 P 类谓词增加一类外延开始。

**与笔记的关系／差异：** 这是字面上最接近 T/F/P/N 四种语义值的先例，说明四值表与固定点语义已有成熟可比对象。关键差异是 Castaldo 明确给出组合运算、算术真理论、类谓词的外延和固定点过程；四值不只是四个分类名称。它不把 p 限定为“必需自指”，而讨论 paradoxical predicate 的扩展类。其对 P 的闭包和复仇句讨论恰好说明：观察“φ 是悖”时必须规定 P 谓词及其与 T、¬、连接词的交互，不能仅以“观察者自己未自指”推出观察句为真。

**限制：** 作者的四值 SP 矩阵并非本笔记“无”作为对象不存在的同义版本：u 是部分语义／未指定值，原文并不将其解释为不存在。也不应将其 P 外延等同于自指图核心。适合做形式语义的对照，不足以验证关于本体系完备性的任何主张。

### 6. Simmons 与 Sagi：重复、语境和层次

**书目信息：** Keith Simmons, “Paradox, Repetition, Revenge,” *Topoi* 34(1), 2015, 121–131（在线发表 2013）。[DOI](https://doi.org/10.1007/s11245-013-9225-4)。本次核对 Springer 摘要；全文访问受限。  
Gil Sagi, “Contextualism, Relativism and the Liar,” *Erkenntnis* 82(4), 2017, 913–928（在线发表 2016）。[DOI](https://doi.org/10.1007/s10670-016-9850-6)。[慕尼黑公开作者稿](https://epub.ub.uni-muenchen.de/41347/1/contextualism_relativism_liar_preprint.pdf)。本次已读取公开 PDF。

**证据与定位：** Springer 的 Simmons 摘要称 Repetition 是：对悖论表达式可以再造一个由完全相同词语组成、但语义无问题的表达式；作者用语境敏感的 singularity 理论讨论真谓词和复仇悖论。Sagi 作者稿 §5.1，印刷页 11，分析 Simmons 的白板例：同样内容的“白板上的句子不真”在不同语境被评估为 defective 与 true；Sagi 说明 Simmons 的说法涉及不同 truth schema／评价上下文。该节脚注注明其引述 Simmons (2015) §2。Sagi 摘要以及 §5 另论：仅以使用语境变化说明悖论不足；在固定使用语境、变更评价语境时，句子可能得到不同语义评价。

**与笔记的关系／差异：** 这组文献最接近“对悖的真观察”“相同正文身份是否保证相同分类”及“层次／语境”的提问。它们给出了清晰可检验的分歧：句子 token、句型、同一命题、使用语境和评价语境是否相同？观察句与被观察句是否由同一真谓词／同一评价上下文解释？但语境论主张的是带索引的评估机制，并非由有向依赖图导出的 P 值，也不是 B 必然为 T 的推导。

**限制：** Simmons 本次仅核实摘要和出版元数据，不能复述其具体论证细节。Sagi 是对特定 contextualist 方案的批评，不是语境论的公认结论。建议进一步对读 Simmons §2、Sagi §5.1–5.2、§6，再把语境参数显式加入句卡模型。

### 7. 复仇问题：对当前构想的压力测试

**书目信息：** Nicholas Tourville & Roy T. Cook, “Embracing the Technicalities: Expressive Completeness and Revenge,” *The Review of Symbolic Logic* 9(2), 2016, 325–358。[DOI](https://doi.org/10.1017/S175502031600006X)。本次依据 Cambridge/Crossref 摘要核验，未读全文。

**出版方摘要证据：** 摘要指出，对任何非经典值集合 Δ，都可构造句子“本句为假或取 Δ 中的值”；作者讨论通过无限可扩展语义值回应复仇，并以更丰富的形式语言证明 expressive completeness 结果。

**与笔记的关系／差异：** 若体系允许表达 P/N 分类或“非真”，必须问语言中是否也能表达“本句不为 T，或为 P/N”一类加强 liar；若可以，对应语句究竟取什么值？若不能，则体系在对象语言表达能力上有何限制？这与“有 P 值便能完整吗”不是同一个问题：非经典的局部赋值、语义无矛盾、句子可分类、算法可判定、算术理论的句法完备性，需要分别定义。

**限制：** 摘要不能代替论文对形式系统和 completeness 定理的核对。将其用作风险清单和进一步阅读入口，不据此声称所有增值语义都必然失败。

## 对本笔记的具体查新判断

| 研究点 | 最接近的先例 | 初步判断 |
|---|---|---|
| 有向依赖／引用图 | Rabern 等；Beringer–Schindler；Gaifman pointer semantics | 图论建模本身有直接先例。潜在差异在图如何由句子语义依赖产生、边是否带正负号、是否有句子身份／观察上下文，以及如何为无值 N 与悖 P 定义可接受赋值。 |
| 悖性局部化 | Beringer–Schindler §4 core/periphery | 有直接且显著接近的结构性先例。笔记若提出自己的“悖核心”，须逐条比较其 core 定义、依赖图展开／折叠和不可赋值条件。 |
| 非自指观察悖性 | 图论/固定点的语义依赖；Castaldo 的 P 谓词 | “提及 P 不等于自动继承 P”需要变成正式规则；现有研究没有因此自动推出观察句 B 为真。还需区分提及、蕴涵、取值函数、元语言断言。 |
| 语境／层级 | Simmons；Sagi | 相同措辞可能因 token、语境或评估位置不同而得到不同评价，是已有明确讨论的问题。引入层级／上下文需说明是否改变真谓词、解释规则、评价参数，或仅新增观察句。 |
| 复仇 | Tourville–Cook；Castaldo §7.1 | 对非经典语义值和显式悖性谓词均须做加强 liar 压力测试。定义 P 并不自动使语言免于复仇，也不自动证明系统不完备。 |
| Yablo 边界 | Yablo 原文；Rabern 等；Beringer–Schindler §4.5 | “悖必须自指”是需防守的实质主张。应明示自指是句面自指、有限依赖环、无限路径上的间接依赖，还是更宽的图论自包含。现有无限图分类仍有开放问题。 |

表中的判断是基于已列明原文、摘要和书目来源的研究对照，不是穷尽检索，也不是对所有语义悖论文献的否定性原创性证明。

## 原文、摘要、元数据与推断的边界

- **读过可公开原文：** Beringer–Schindler PDF（全文；重点核查印刷页 442–474）；Yablo PDF（全文第 251–252 页）；Castaldo PDF（全文；重点核查印刷页 701、706、714–715）；Sagi 作者稿（重点核查第 11 页 §5.1、摘要与后续章节）。
- **核过公开摘要／出版方页，未取得正文：** Rabern 等（Springer 摘要）；Simmons（Springer 摘要）；Tourville–Cook（Cambridge／Crossref 摘要）。本文仅就摘要明确陈述作定位。
- **仅核对书目记录／他文引用：** Gaifman《Pointers to Truth》；本次 Columbia 页面返回 HTTP 403，未能核实原文中的页／节和详细结论。
- **研究者推断：** 以上“最接近”“区别”“有待比较”是按笔记所述特征，对论文明确概念做的对照判断；不是各论文作者对笔记的评价。尤其不推出“B 必真”“悖必自指”或“系统完备”。

## 检索限制与下一步

本次以公开作者稿、出版方摘要和公开元数据为限；部分出版社或作者站点拒绝自动访问（403），Columbia 的 Gaifman 论文页未能抓取。没有将付费全文内容伪装成已核实原文，也未向外提交任何笔记句例、个人／项目资料或工作信息。

1. 取得并对读 Gaifman 1992 正文与 Rabern 等全文，核实 pointer、依赖图和 dangerous graph 定义是否能在同一例子上相互翻译。
2. 从 Beringer–Schindler §2.5、§4.1、§4.5 建立对照表，给笔记的每个节点／有向边／标签写一个明确数学定义，并测试 liar、truth-teller、互指 liar cycle、独立观察句、Yablo 序列。
3. 将三类问题分开：句子层属性 P/N；元语言对属性的断言；证明／判定系统是否能分类。尤其写出 P(A)、T(A)、¬T(A)、A is undefined 的语义规则。
4. 加上句子 token、句型、被引对象、使用语境、评价语境的字段，以 Simmons/Sagi 的重复案例测试“相同正文不同属性”究竟是否真有同一评估条件。
5. 给候选语言增加加强 liar／复仇句；明确哪些表达性被接受、哪些 T-schema 或组合律受限。之后再讨论“完备”，明确指总分类、唯一值、可计算分类，还是算术意义的句法完备。
6. 以 Yablo 作为反例边界，而非待消除的异常：检查方案是否依赖有限环、无限路径、无限分支或图的双路径；将开放猜想与已证定理分开陈述。

**暂定查新结论：** “有向引用图＋图中 core／periphery 式局部化”已有强而直接的先例；“四个名称”也已有固定点四值语义的相近先例。因此，值得继续查验的差异不应只落在画图或命名，而应精确落在：N 的存在论解释、P 与自指／引用核心的形式关系、评价上下文如何改变取值，以及体系在包含悖性谓词与复仇句时的语义规则和完备性概念。当前证据足以提示这些区分是研究重点，不足以判断新构想是否原创或能否成立。
