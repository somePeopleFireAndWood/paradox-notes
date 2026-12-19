# 「无」与「悖」研究工作台

当一句话说「我自己是真的」，它一定为真吗？如果一句话是悖论，另一句说「它是悖论」还能为真吗？

这里用有限的自指命题网络研究这些问题。仓库收录研究笔记、文献对照和一个可运行的 Python 解释器。不同的语义规则会给出不同答案；这些是探索中的模型，不是已定稿的公理体系。早期笔记保留写作时的原貌。

更新于 2026-12-19 · Python 3.9 以上，无第三方依赖。

**先读 [研究摘要](10-summary.md) → [第二轮文献调研](11-related-work.md)。** 前者记录当前问题、推导与反例，后者对照已有工作。四种自述的范围取全部解，不是解释器偏好筛选后的结果。

- 讨论原始记录：[最初想法](01-original.md) · [自指](06-self-reference.md) · [四种自述](07-self-ascriptions.md) · [候选与兼具](08-possibilities.md) · [系统边界](09-scope.md)
- 查证与证明：[首轮书目](02-literature.md) · [暂停模型](03-experiment.md) · [环内外模型](04-context.md) · [无效回边](05-backedge.md)
- 实验：[解释器](lab.py) · [自动测试](test_lab.py) · [句卡样例](examples/)

## 运行

在终端执行：

```sh
git clone https://github.com/somePeopleFireAndWood/paradox-notes.git
cd paradox-notes
python3 lab.py examples/observer.logic --policy context --explain
python3 lab.py examples/triangle.logic --policy all
python3 lab.py examples/rewritten.logic --policy all
python3 -B test_lab.py -v
```

第一条实验应得到 `A=P  Absent=N  B=T  C=T  Check=T  D=P  E=T`。`--explain` 显示求解顺序及哪些卡的正文等式被暂停。`context` 中每张卡都按正文求值，没有暂停；另外四种策略中 P 是暂停的标记，**不是**证明了这些等式有解。多个模型逐条列出，不能把不同模型的值随意拼成一个结果。

## 写自己的实验

用纯文本保存为 `my.logic`，执行 `python3 lab.py my.logic --policy all`。也可以从标准输入直接试：

```sh
python3 lab.py - --explain <<'END'
A := IS_FALSE(A)
B := IS_PARADOX(A)
END
```

每行 `句名 := 正文`，`#` 后是注释。句名用英文字母、数字和下划线，不能以数字开头，区分大小写，可以向后引用。正文为 `NULL` 声明，或布尔表达式：常量 `TRUE`、`FALSE`，属性检查 `IS_TRUE(A)`、`IS_FALSE(A)`、`IS_PARADOX(A)`、`IS_NULL(A)`，以及优先级由高到低的 `NOT`、`AND`、`OR` 和括号。引用不存在的句名会报错，不自动赋 N。不能直接写 `A := B`。

| 样例 | 它检验的问题 |
|---|---|
| [observer](examples/observer.logic) | 观察悖与处在悖中；相同正文不同句卡；显式无 |
| [multiple](examples/multiple.logic) | 自指有多个解并不等于无解 |
| [mixed](examples/mixed.logic) 与 [rewritten](examples/rewritten.logic) | 恒真句换一种写法，结果是否变化？ |
| [mutual](examples/mutual.logic) | 两张卡互相指涉，观察结果随候选而变 |
| [triangle](examples/triangle.logic) | 三个对称的位置，为什么不能只挑其中一个？ |
| [downstream](examples/downstream.logic) | 下游无解应不应该反过来淘汰上游的某个解？ |

默认 `--policy support`，可改为 `context`、`prune`、`local`、`block`，`all` 依次运行五种。`--json` 输出模型及步骤。最多 48 张卡，每个表达式最多 120 个词法单元；穷举可能指数增长，每种策略默认 `--budget 100000` 次检查、`--limit 500` 个候选模型，超限报错而非返回不完整结论。

## 如何看待测试

本地运行 16 项通过。其中一项独立枚举两张卡、每张只观察 A 和 B 是否为真的 16 种二元布尔函数，共 16 × 16 = 256 个网络；逐个检查默认策略的无 P 解与直接真值表相符、非 P 卡符合正文、添加 `Z := IS_PARADOX(A)` 不改变原有候选集合等。不是所有四值函数的穷举，更不是一般完备性证明。

原稿 SHA-256：`51b4c3f4da7b4f78680f85afe777bf55f66084c5b9ca5bb184f8702cb1660218`（仅用于比对内容是否变化，不是优先权证明）。
