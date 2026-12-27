[English](README.md) · **简体中文**

# MiCucumber 海参环境 DNA 宏条形码线粒体 PCR 引物组：计算评估覆盖 6 个目 166 种

**Fei Xia**

东京大学新领域创成科学研究科先端生命科学专攻，日本千叶县柏市 277-8561

*通讯作者* [xf@g.ecc.u-tokyo.ac.jp](mailto:xf@g.ecc.u-tokyo.ac.jp)

[PDF](publications/submission/MiCucumber_revision.pdf) · [Word](publications/submission/MiCucumber_revision.docx) · [稿件源文件](publications/submission/MiCucumber_revision.md) · [补充材料](publications/submission/Supplementary.pdf) · [Data S1](Data_S1/) · [引用此版本](publications/submission/MiCucumber.bib)

**引物** · [引物对及片段长度](Data_S1/sequences/MiCucumber_pairs_with_spans.csv) · [FASTA](Data_S1/sequences/all_testing_primers.fasta) · [CSV](Data_S1/sequences/all_testing_primers.csv) · [SD](Data_S1/sequences/SD.fasta) · [SD5](Data_S1/sequences/SD5.fasta)

**目录** · [摘要](#摘要) · [引言](#1-引言) · [材料与方法](#2-材料与方法) · [结果](#3-结果) · [讨论](#4-讨论) · [结论](#5-结论) · [参考文献](#参考文献) · [项目资源](#项目资源)

## 摘要

我们开发了用于海参纲（Holothuroidea）环境 DNA 宏条形码调查的 MiCucumber 引物组，包含 17 对线粒体 16S 和 12S 引物。我们利用 174 种海参的参考序列，比较了扩增同一段 16S 短条形码的三组引物。每条引物最多允许 1 个错配时，非简并引物对 S 和简并引物对 SD 分别匹配 26 种和 24 种，仅 4 种重合。在 SD 基础上增加 3 条引物后，覆盖物种数升至 84 种，主要增益来自 Holothuriida 和 Dendrochirotida。在这一阈值下，SD 和含 5 条引物的 SD5 均未匹配 MIDORI2 中的 118,998 个非目标物种标签。每条引物最多允许 2 个错配时，SD5 匹配 158 种海参和 3 个非目标标签。若不计入每条引物 5′ 端的首个碱基，两项计数分别升至 160 和 261。按引物全长计分时，单独使用 16S 长片段引物组 LD 搜索可额外覆盖 8 种，其中 7 种属于 Elasipodida。两次搜索合计匹配 6 个目的 166 种海参（95.4%）及 48 个非目标标签。SD5 的 490 种不同条形码中，480 种（98.0%）仅对应一个种名，但 158 个物种中有 19 个（12.0%）与其他物种共享条形码。我们建议平行测试 S、SD 和 SD5，并与分类学家合作，扩充有凭证标本可查的区域参考序列库。

**关键词** 海参纲 · 环境 DNA · 宏条形码 · 线粒体 DNA · 引物特异性 · DNA 条形码

## 1 引言

糙海参（*Holothuria scabra*）会潜入泥沙，潜水调查时很容易漏掉。E et al.（2023）在中国涠洲岛周边海域利用环境 DNA（eDNA）调查糙海参的分布，并评估幼参增殖放流的效果。把调查对象从一个物种扩展到整个海参群落，难点也随之改变。调查者往往事先并不知道当地有哪些海参，却需要从同一份水样中辨认出多个物种。

Martino et al.（2025）在威尼斯潟湖开展 eDNA 调查，检出了当地已知 15 种棘皮动物中的 8 种。未检出的 7 种中有 3 种是海参，当时 GenBank 中还没有这 3 种海参的 16S 参考序列。即使有了参考材料，近缘海参的鉴定有时仍然很困难（Uthicke et al. 2010, Lizano et al. 2024）。

哪些物种会出现在 eDNA 调查名录上，也取决于引物的选择（Chen et al. 2025）。海水中混有多种生物的 DNA，针对鱼类、珊瑚或鲸类开发的引物有助于从中检出各自的目标类群（Miya et al. 2015, McCartin et al. 2024, Ushio et al. 2025）。已有研究比较了棘皮动物的条形码，提出了几个适用于海参的候选区段（Licuanan and Matias 2022）。在同一区段内，引物设计还需兼顾七个目之间的序列差异（Miller et al. 2017）。如果将引物移至更保守的位置，条形码所包含的变异位点也可能随之改变（Ficetola et al. 2010）。

我们据此开发了 MiCucumber 线粒体 16S 和 12S 引物组（表 1、2）。我们利用 174 种海参的参考序列，比较了界定同一段 16S 短条形码的三组引物，考察在条形码不变的情况下，选择不同引物会在多大程度上改变物种覆盖范围。我们还评估了引物与其他动物序列的匹配情况，并比较了一段较长、与短条形码部分重叠的序列能否区分更多物种。

我们邀请世界各地的研究者结合当地海参区系测试 MiCucumber，并根据各地的检验结果持续改进这套引物。

**表 1.** 按基因和长度分组列出的 MiCucumber 引物对。产物长度包含两端引物，以 *Apostichopus japonicus* 线粒体基因组 AB525437.1 为参考。

| 基因 | 长度组 | 引物对 | 正向（5′–3′） | 反向（5′–3′） | bp |
| --- | --- | --- | --- | --- | --- |
| 16S | XS | XS | AACTTTGGTTGGGGYAAC | TTTCCCCAATCCAACATCGA | 191 |
| 16S | S | S | CCAGAAAGACGAGAAGACCCTGTC | GAGGAGATAACGCTGTTATCCCTG | 226 |
| 16S | S | SD | TAAGAAAGACGARAAGACCCTRTC | GAGAAGATGACGCTGTTATCCCTR | 226 |
| 16S | M | M | AAACTTCTATTAACGTGAAGAA | GTTATCCCTGCGGTAACT | 245 |
| 16S | M | MD | AAACTTCTATTHAYGTGAAGAA | GTTATCCCTGCGGTAACT | 245 |
| 16S | L | L | AGACTCGTATGAACGGCAAAACCT | CGCTGTTATCCCTGCGGT | 302 |
| 16S | L | LD | AGACTTGTATGAAYGGCRAAACMT | CGCTGTTATCCCTGCRGT | 302 |
| 16S | XL | XL | GGTCACGCCTGCCCAGTGGA | AAGATAACGCTGTTATCCCTGCGGTAACTT | 396 |
| 16S | XL | XLD | GGTAACGCCTGCCCARTGGA | GAGATTACGCTGTTATCCCTGCGGTAACTD | 396 |
| 12S | XS | XS | AGATACCCTACTATACCCTTC | CGACGATGGTATACAAACTG | 176 |
| 12S | XS | XSD | AGATACCCTACTATACYYTTC | CGACGATGGTATACWRRCTG | 176 |
| 12S | S | S | AACACCAGAGCAGTACAGCT | CTGCACCTTGATCTGACGT | 207 |
| 12S | S | SD | AACACCAGAGYAGTACARCY | CTGCACCTTGATCTGRHGT | 207 |
| 12S | M | M | AGGAGCTTGTCATTAAATTGAT | TTACTATCGAATCCTCTTTCAT | 228 |
| 12S | M | MD | AGGAGCTTGTCATYRAATYGAT | TTACTATCGAATCCTCTTTCWD | 228 |
| 12S | L | L | AACACCAGAGCAGTACGGCT | GCGATGTGTGCGCATTCTAGAG | 346 |
| 12S | L | LD | AACACCAGAGYAGTACRGYT | GCGATGTGTGCRYATTYTAGAG | 346 |

XS、S、M、L、XL 表示各基因内的相对产物长度。D 表示简并备选引物对。16S 的 XS 仅有一对引物，也含简并碱基。16S 的覆盖结果见表 3，12S 候选引物的位置见图 S2。

**表 2.** 16S SD5 的组成（前五行）及谱系特异性引物（末三行）。F 和 R 分别表示正向和反向引物。

| 16S 组合 | 引物 | 序列（5′–3′） | 用途或类群 |
| --- | --- | --- | --- |
| SD5 | F0 | TAAGAAAGACGARAAGACCCTRTC | SD 正向引物 |
| SD5 | F29 | TCAGAAAGACGAGAAGACCCTGTC | 补充正向引物 |
| SD5 | R0 | GAGAAGATGACGCTGTTATCCCTR | SD 反向引物 |
| SD5 | R14 | AGGAGATGACGCTGTTATCCCTG | 补充反向引物 |
| SD5 | R83 | TTAAAGGAGATTACGCTGTTATCCCTG | 补充反向引物 |
| SD | R | AAGGAGATTACGCTGTTATCCCTG | Dendrochirotida（早期版本） |
| LD | F | GGACCTGTATGAATGGCTTTTCAT | Synallactida（备选） |
| LD | F | AAACTAGTATGAATGGCTTTTCAT | Elasipodida（已纳入 LD） |

F0 与 R0 即表 1 中的 SD 引物对。两表共 42 个命名条目，对应 39 条不同序列（Data S1，FASTA 和 CSV）。完整组合及其子集的覆盖情况见表 3 和表 S3。

## 2 材料与方法

### 2.1 引物目录和参考序列

MiCucumber 包含线粒体 16S 核糖体 RNA 引物 9 对和 12S 引物 8 对（表 1）。以 *Apostichopus japonicus*（AB525437.1）为参考，16S 预测产物为 191–396 bp（XS 至 XL），12S 为 176–346 bp（XS 至 L）。图 1 和图 S2 分别展示两个基因的引物位置及碱基频率。

在 1,848 条公开的 16S 记录中，253 条未鉴定到种，83 条缺少可评估区间，6 条的种名尚未厘清（补充材料 S1 节）。对其余 1,506 条记录，我们在每个物种内按完整区间数、碱基模糊程度和比对覆盖范围排序，为 174 个物种各选一条代表序列。筛选时未使用引物错配信息。

我们用 MAFFT（Katoh and Standley 2013）比对序列，并将各区间映射至 AB525437.1 的 16S 序列（图 1）。完整结合位点须跨越两端边界、覆盖参考位点长度的至少 90%，且不含模糊碱基。对于混合引物，采用各组分结合位点的最外侧边界。

### 2.2 16S 短片段与长片段引物组

S 与 SD 的序列不同，分别为非简并和简并引物对，在 AB525437.1 上界定同一段 178 bp 的内部序列（978–1155）。SD5 在 SD 基础上增加一条正向和两条反向引物（表 2），六种正反向组合的条形码边界相同。LD 包含一条针对 Elasipodida 的补充正向引物，界定的区间（892–1151）与短片段部分重叠。

我们用六个目的 169 个物种筛选 SD5，在最终评估中加入无足目的 5 个物种。筛选依据包括 3′ 端末三位碱基的匹配情况、完全匹配及每条引物最多 1 个错配时的覆盖率。另参考了 31 条附加序列和 MIDORI2 非目标序列的匹配结果（S2 节）。我们用 Primer3（Untergasser et al. 2012）估算熔解温度，并逐条移除 SD5 的组分以评估其贡献（表 S1、S3）。

我们将 SD、SD5 和 LD 与 hol.11（Licuanan and Matias 2022）及 Holo3（[Manuputty et al. 2026，预印本](https://doi.org/10.3897/arphapreprints.e227713)）比较。8 条代表序列缺少完整的 hol.11 反向引物结合位点，五组共同可评估的物种为 166 种（表 S2）。S 用作海参纲内部比较的基准。

### 2.3 目标与非目标匹配

我们用 Cutadapt 5.0（Martin 2011）在两条链上搜索成对出现的全长引物匹配。每条引物的错配上限分别为 0、1 和 2，各位置权重相同，兼容的简并碱基计为匹配。排除含插入或缺失的比对，要求产物长 150–500 bp、两引物间的序列至少长 50 bp。每个阈值下，每条记录在每组引物中只计一次。另对 SD 和 SD5 重复搜索，计分时排除每条引物 5′ 端的首个碱基。

我们用 MIDORI2 GB273 的线粒体 16S 序列（Leray et al. 2022）评估 SD、SD5、LD 和两对文献引物。每个物种标签保留最长记录，等长时保留首条。统计海参纲以外的匹配，另计其他棘皮动物，并对长度至少 1,200 bp 的记录重复分析（表 S4、S5）。合并 SD5 和 LD 的独立搜索结果时，每个目标物种或非目标标签只计一次。

![MiCucumber 16S 扩增区域](publications/submission/figures/Fig1.png)

**图 1.** *Apostichopus japonicus*（AB525437.1）上的五个 16S 区间。箭头标示正向（F）和反向（R）引物位点。图中 31 个示例涵盖七个目、21 个科。颜色表示所示碱基在全部 174 条代表序列中的频率。缺口计入分母，片段不完整可能使比对两端的频率偏低。白色表示缺口或模糊碱基。

### 2.4 条形码比较

在每条引物最多 2 个错配的条件下，搜索全部 1,848 条记录，保留有种名且内部序列不含模糊碱基的记录。统计仅对应一个种名的序列类型数及与其他物种共享序列的物种数。另暂时排除一条曾以两个种名报道的记录，重复统计（S4 节）。跨区间比较限定在图 2 中五组引物共同匹配的登录号上。计算两两一致性时，每个匹配的代表物种取一条内部序列，并剔除任一序列出现缺口的位置。

## 3 结果

### 3.1 16S 短片段与长片段的物种覆盖率

S 和 SD5 各完全匹配 5 种，二者没有重合。SD 无完全匹配（表 3）。每条引物最多 1 个错配时，S 匹配 26 种，SD 匹配 24 种，仅 4 种重合。SD5 匹配 84 种，包含 SD 匹配的全部 24 种和 S 匹配的 26 种中的 24 种。相较于 SD，SD5 新增 35 种 Holothuriida、23 种 Dendrochirotida 和 2 种 Synallactida。另 31 条记录中，S、SD 和 SD5 分别匹配 1、4 和 9 条（表 S2）。

在同一阈值下，LD 在 SD5 之外新增 21 种 Holothuriida 和 6 种 Elasipodida。每条引物最多 2 个错配时，SD5 匹配 158 种，LD 匹配 99 种，重合 91 种。LD 额外覆盖 7 种 Elasipodida 和 1 种 Holothuriida，合计覆盖 174 种中的 166 种（95.4%），分属六个目。两组均未匹配无足目的 5 种（图 S1）。

在五组引物结合位点均完整的 166 个物种中，最多 2 个错配时，SD、SD5 和 LD 分别匹配 127、155 和 92 种。hol.11 和 Holo3 分别匹配 163 和 166 种（图 2A）。SD5 与 LD 合计覆盖其中的 158 种（95.2%）。

![目标覆盖率与非目标匹配](publications/submission/figures/Fig2.png)

**图 2.** 五组 16S 引物的目标覆盖率与非目标匹配。（A）五组引物结合位点均完整的 166 个物种中的覆盖率。（B）MIDORI2 GB273 中 118,998 个非目标物种标签的匹配数。纵轴采用 log₁₀（计数 + 1）变换，刻度标注原始数值。连线连接各引物组在三个错配阈值下的结果。

### 3.2 非目标匹配与计分规则的影响

**表 3.** 引物全长计分时，174 个目标物种和 118,998 个非目标标签的匹配情况。百分比以目标物种数为分母。每条引物最多 1 个错配时，SD、SD5 和 LD 均未匹配非目标标签。末行按物种或标签对 SD5 和 LD 的搜索结果去重。

| 16S 方案 | 完全匹配 | ≤1 个错配 | ≤2 个错配 | 非目标（≤2） |
| --- | ---: | ---: | ---: | ---: |
| S | 5 (2.9%) | 26 (14.9%) | 110 (63.2%) | 未筛查 |
| SD | 0 (0.0%) | 24 (13.8%) | 130 (74.7%) | 2 |
| SD5 | 5 (2.9%) | 84 (48.3%) | 158 (90.8%) | 3 |
| LD | 29 (16.7%) | 66 (37.9%) | 99 (56.9%) | 45 |
| SD5 或 LD | 31 (17.8%) | 111 (63.8%) | 166 (95.4%) | 48 |

最多 2 个错配时，SD 匹配蔓足类 *Capitulum mitella* 和双壳类 *Chionopsis intapurpurea*。SD5 除这两个物种外还匹配双壳类 *Tapes platyptycha*。LD 匹配 39 个节肢动物和 6 个脊索动物标签，与 SD5 合计匹配 48 个标签。三组均未匹配其余 1,079 个棘皮动物标签（表 S4、S5）。

同一阈值下，hol.11 匹配 49,352 个非目标标签，Holo3 匹配 34,148 个（图 2B）。在长度至少 1,200 bp 的 33,551 条非目标记录中，hol.11 匹配 20,808 条，Holo3 匹配 16,045 条，SD5 匹配 1 条（表 S4）。

最多 1 个错配时，分别从 SD5 移除 F29、R14 或 R83，覆盖物种数从 84 种降至 51、57 或 83 种（表 S3）。最多 2 个错配时，若不计入每条引物 5′ 端的首个碱基，目标匹配由 158 种增至 160 种，非目标匹配由 3 个标签增至 261 个。

### 3.3 物种间的条形码共享

S、SD 和 SD5 分别产生 379、427 和 490 种不同的条形码（表 S6）。SD5 对应的 1,351 条记录涵盖 158 种，其中 65 种仅有一条记录。490 种条形码中，480 种（98.0%）仅关联一个种名。其余 10 种共享条形码涉及 87 条记录，涵盖 158 种中的 19 种（12.0%）。六个目各自的序列两两一致性见图 3。

图 2 中五组引物共同匹配 75 个物种的 455 条记录。对这批记录，LD 产生 270 种不同的条形码，SD 和 SD5 各产生 230 种。三组中共享条形码的 7 对物种完全相同，共涉及 13 个物种（表 4）。

**表 4.** 五组引物共同匹配的 455 条记录（75 种）中的条形码共享情况。每种不同的内部序列只计一次，末列为至少与另一物种共享一条序列的物种比例。

| 引物组 | 不同序列数 | 仅对应一个种名 | 对应多个种名 | 共享序列的物种比例 |
| --- | --- | --- | --- | --- |
| 16S SD | 230 | 223 | 7 | 13/75 |
| 16S SD5 | 230 | 223 | 7 | 13/75 |
| 16S LD | 270 | 263 | 7 | 13/75 |
| hol.11 | 244 | 238 | 6 | 12/75 |
| Holo3 | 230 | 223 | 7 | 13/75 |

![各目内的 SD5 序列一致性](publications/submission/figures/Fig3.png)

**图 3.** 在全部 174 种中，SD5 匹配的 158 种海参内部序列的两两一致性。两轴采用相同的分类顺序。参照 McCartin et al.（2024），实线框标示科，虚线框标示属。图中标注各目中代表物种较多的科。六个面板均采用 50–100% 的色标。

## 4 讨论

### 4.1 SD5 多匹配了哪些物种？

S 和 SD 这两对短片段引物匹配的物种数相近，物种名单却相差很大。每条引物最多允许 1 个错配时，S 匹配 26 种，SD 匹配 24 种，两者仅有 4 种重合。由于两对引物界定的是同一段条形码，仅结合位点的差异就足以解释这个结果。SD5 匹配的 84 种海参中，有 40 种是 S 和 SD 均未匹配到的（Data S1）。与 SD 相比，SD5 新增的物种主要来自 Holothuriida 和 Dendrochirotida。

长片段的价值取决于调查地区的海参组成。每条引物最多允许 2 个错配时，在 SD5 基础上，LD 额外匹配了 8 种，其中 7 种属于 Elasipodida。该目 22 种海参中，匹配物种数由 14 种增加到 21 种。对于天皇海山链这样的海域，这一差异可能尤其重要，因为 Elasipodida 是当地采获物种最丰富的目之一（Kremenetskaia et al. 2026）。参考数据中的 5 种无足目海参则均未与这两组引物匹配。

在相同的错配阈值下，比较共同参考集时，两对已发表的引物比 SD5 匹配了更多海参，但也分别匹配了数百种其他棘皮动物。即使是 SD5，在计分时忽略每条引物 5′ 端的第一个碱基，也会增加 258 个非目标标签，而海参仅增加 2 种。水生无脊椎动物的实地调查表明，水样中目标类群的序列读数占比可能低于数据库检索所提示的比例（Chen et al. 2025）。

### 4.2 从一段序列到一个种名

在鱼类中，较长的条形码有助于区分近缘物种（Doorenspleet et al. 2025）。比较相同的 455 条海参序列记录时，LD 比 SD5 多区分出 40 种条形码，但共享条形码的仍是同样的 7 对物种。两个区段的起止位置都不同，因此不能将新增的变异完全归因于长度。

水族馆研究展示了这种歧义如何影响水样中的物种鉴定。Ushio et al.（2025）在开发 μCeta 时发现，4 组候选引物都能扩增鲸类组织 DNA。但在水族馆水样中，因条形码的种间差异过小，其中 3 组各自至少有 1 种未能正确鉴定。SD5 的 490 种不同条形码中，只有 10 种对应多个种名，却涉及近八分之一的海参物种。

其中一种条形码出现在 55 条 *Isostichopus badionotus* 记录和 1 条标为 *Stichopus horrens* 的记录（MN128376.1）中。两篇文献对后一条记录使用了不同的种名（Yang et al. 2019, Drake et al. 2021）。重新检查凭证标本有助于厘清这两个属的海参是否确实共享这一条形码（S4 节）。

SD5 参考库中有 65 个物种各自仅有 1 条记录。海洋腹足类的 Gastro16 研究表明，博物馆藏品有助于填补这类空缺（Torres et al. 2026）。与分类学家合作，将不同地点的参考序列与凭证标本、照片和骨片装片关联起来，也便于日后复核鉴定结果（Watts et al. 2026）。

### 4.3 在不同海域测试 MiCucumber

本次评估中的多数物种也参与了 SD5 的筛选。要独立检验 SD5 在当地海参群落中能否保持这一优势，我们建议优先在相同样品上平行测试 S、SD 和 SD5。参考 Kogayu et al.（2023）使用 MiFish 的研究，我们建议在比较时采用 KOD One PCR Master Mix（TOYOBO）。

水生昆虫引物 fwhF2/EPTDr2n 在瑞士 92 条河流中的评估，为跨地区比较提供了先例（Leese et al. 2021, Brantschen et al. 2022）。我们邀请各大洋的研究团队共同报告每组引物在组成已知的模拟群落中检出和漏检的物种。海水样品中非目标序列的读数占比，也有助于理解不同站点之间的差异。对于各地反复出现的漏检，可用新样品比较 MiCucumber 的前后版本，检验在一个海域取得的改进能否惠及其他海域。

## 5 结论

每条引物最多 1 个错配时，SD5 在保留短 16S 条形码区间的同时，将 SD 的物种覆盖数提高到原来的三倍以上。建议优先平行测试 S、SD 和 SD5，在针对 Elasipodida 的调查中另行评估 LD。可靠的物种鉴定有赖于与海参分类学家合作，扩充有凭证标本支持的参考库。

## 数据可用性

Data S1 提供引物目录、各登录号的结果和分析脚本。记录将登录号版本与分类名称及筛选决定关联（Takahashi et al. 2025）。原始数据见 [MiCucumber 仓库](https://github.com/GUIBA-EX/MiCucumber/tree/d9f920800dfaacf6c5a5b88dc1e1f5f4bcdffc52)和 [MIDORI2 GB273](https://doi.org/10.5281/zenodo.22685701)。

## 声明

**伦理声明**　本研究仅分析公开序列，未开展新的动物采样或测序。

**人工智能使用声明**　OpenAI Codex 协助完成文献检索、脚本编写、分析、制图及稿件起草。

## 参考文献

Brantschen, J., L. Pellissier, J.-C. Walser, and F. Altermatt. 2022. “Evaluation of Primer Pairs for eDNA-Based Assessment of Ephemeroptera, Plecoptera, and Trichoptera Across a Biogeographically Diverse Region.” *Environmental DNA* 4: 1356–1368. <https://doi.org/10.1002/edn3.342>

Chen, X., Z. Yan, S. Li, and M. Yao. 2025. “Advancing Aquatic Biodiversity Assessments of Invertebrates Using eDNA Metabarcoding: A Systematic Evaluation of Primers for Marine and Freshwater Communities.” *Methods in Ecology and Evolution* 16: 2408–2430. <https://doi.org/10.1111/2041-210X.70152>

Doorenspleet, K., L. Jansen, S. Oosterbroek, et al. 2025. “The Long and the Short of It: Nanopore-Based eDNA Metabarcoding of Marine Vertebrates Works; Sensitivity and Species-Level Assignment Depend on Amplicon Lengths.” *Molecular Ecology Resources* 25: e14079. <https://doi.org/10.1111/1755-0998.14079>

Drake, V. I., E. Kim, H. G. Nigro, V. E. Bogantes, and A. M. Janosik. 2021. “The Complete Mitochondrial Genome of the Chocolate Chip Sea Cucumber *Isostichopus badionotus* (Echinodermata: Holothuroidea).” *Mitochondrial DNA Part B* 6: 1947–1948. <https://doi.org/10.1080/23802359.2021.1937365>

E, Z., P. Luo, C. Ren, et al. 2023. “Applications of Environmental DNA (eDNA) in Monitoring the Endangered Status and Evaluating the Stock Enhancement Effect of Tropical Sea Cucumber *Holothuria scabra*.” *Marine Biotechnology* 25: 778–789. <https://doi.org/10.1007/s10126-023-10239-y>

Ficetola, G. F., E. Coissac, S. Zundel, et al. 2010. “An In Silico Approach for the Evaluation of DNA Barcodes.” *BMC Genomics* 11: 434. <https://doi.org/10.1186/1471-2164-11-434>

Katoh, K., and D. M. Standley. 2013. “MAFFT Multiple Sequence Alignment Software Version 7: Improvements in Performance and Usability.” *Molecular Biology and Evolution* 30: 772–780. <https://doi.org/10.1093/molbev/mst010>

Kogayu, A., T. Yatsuyanagi, T. Kanbe, S. Inoue, and H. Araki. 2023. “Ecological Effects of Invasive Fishes in Northern Japanese Holding Ponds Based on eDNA Metabarcoding.” *Japanese Journal of Conservation Ecology* 28: 333–345. <https://doi.org/10.18960/2216>

Kremenetskaia, A., Z. I. Dudnik, and A. V. Gebruk. 2026. “Holothuroidea of the Emperor Seamount Chain: Taxonomy, Morphology and Molecular Data.” *Zoological Studies* 65: 15. <https://doi.org/10.6620/ZS.2026.65-15>

Leese, F., M. Sander, D. Buchner, V. Elbrecht, P. Haase, and V. M. A. Zizka. 2021. “Improved Freshwater Macroinvertebrate Detection from Environmental DNA Through Minimized Nontarget Amplification.” *Environmental DNA* 3: 261–276. <https://doi.org/10.1002/edn3.177>

Leray, M., N. Knowlton, and R. J. Machida. 2022. “MIDORI2: A Collection of Quality Controlled, Preformatted, and Regularly Updated Reference Databases for Taxonomic Assignment of Eukaryotic Mitochondrial Sequences.” *Environmental DNA* 4: 894–907. <https://doi.org/10.1002/edn3.303>

Licuanan, A. M., and A. M. A. Matias. 2022. *Philippine Journal of Science* 151: 955–968. <https://doi.org/10.56899/151.03.14>

Lizano, A. M. D., K. M. Kim, M. A. Juinio-Meñez, and R. Ravago-Gotanco. 2024. “Pseudocryptic Diversity and Species Boundaries in the Sea Cucumber *Stichopus* cf. *horrens* (Echinodermata: Stichopodidae) Revealed by Mitochondrial and Microsatellite Markers.” *Scientific Reports* 14: 4886. <https://doi.org/10.1038/s41598-024-54987-w>

Martin, M. 2011. “Cutadapt Removes Adapter Sequences from High-Throughput Sequencing Reads.” *EMBnet.journal* 17: 10–12. <https://doi.org/10.14806/ej.17.1.200>

Martino, F., G. Cananzi, I. Gregori, et al. 2025. “Linking Water to the Bottom: eDNA Study of Benthic Invertebrates and Invasive Species in the Venice Lagoon.” *Environmental DNA* 7: e70093. <https://doi.org/10.1002/edn3.70093>

McCartin, L., E. Saso, S. A. Vohsen, et al. 2024. “Nuclear eDNA Metabarcoding Primers for Anthozoan Coral Biodiversity Assessment.” *PeerJ* 12: e18607. <https://doi.org/10.7717/peerj.18607>

Miller, A. K., A. M. Kerr, G. Paulay, et al. 2017. “Molecular Phylogeny of Extant Holothuroidea (Echinodermata).” *Molecular Phylogenetics and Evolution* 111: 110–131. <https://doi.org/10.1016/j.ympev.2017.02.014>

Miya, M., Y. Sato, T. Fukunaga, et al. 2015. “MiFish, a Set of Universal PCR Primers for Metabarcoding Environmental DNA From Fishes: Detection of More Than 230 Subtropical Marine Species.” *Royal Society Open Science* 2: 150088. <https://doi.org/10.1098/rsos.150088>

Takahashi, M., T. G. Frøslev, J. Paupério, et al. 2025. “A Metadata Checklist and Data Formatting Guidelines to Make eDNA FAIR (Findable, Accessible, Interoperable, and Reusable).” *Environmental DNA* 7: e70100. <https://doi.org/10.1002/edn3.70100>

Torres, A. F., J. Moles, N. Puillandre, et al. 2026. “Gastro16: A Novel eDNA Metabarcoding Marker for Detecting Gastropod Diversity in Marine Environments.” *Molecular Ecology Resources* 26: e70233. <https://doi.org/10.1111/1755-0998.70233>

Untergasser, A., I. Cutcutache, T. Koressaar, et al. 2012. “Primer3—New Capabilities and Interfaces.” *Nucleic Acids Research* 40: e115. <https://doi.org/10.1093/nar/gks596>

Ushio, M., S. Ozawa, S.-I. Oka, et al. 2025. “μCeta: A Set of Cetacean-Specific Primers for Environmental DNA Metabarcoding With Minimal Amplification of Non-Target Vertebrates.” *Environmental DNA* 7: e70193. <https://doi.org/10.1002/edn3.70193>

Uthicke, S., M. Byrne, and C. Conand. 2010. “Genetic Barcoding of Commercial Bêche-de-mer Species (Echinodermata: Holothuroidea).” *Molecular Ecology Resources* 10: 634–646. <https://doi.org/10.1111/j.1755-0998.2009.02826.x>

Watts, A. W., Z. Gold, N. V. Patin, et al. 2026. “Guidance and Best Practices for Species Identification Using eDNA Metabarcoding – When Do You Call a Cod a Cod?” *Metabarcoding and Metagenomics* 10: e174450. <https://doi.org/10.3897/mbmg.10.174450>

Yang, Q., Q. Lin, J. Wu, et al. 2019. “The Complete Mitochondrial Genome Sequence of *Stichopus variegatus* (Echinodermata: Holothuroidea) and Phylogenetic Studies of Echinodermata.” *Mitochondrial DNA Part B* 4: 3244–3245. <https://doi.org/10.1080/23802359.2019.1669502>

---

## 项目资源

[完整结果](Data_S1/results/comparison_202612/) · [重叠与敏感性分析](Data_S1/results/revision/) · [共享序列的物种对](Data_S1/results/revision/shared_pairs.csv) · [参考矩阵](Data_S1/figures/reference_matrices/)

[A3 位置图](publications/submission/MiCucumber_positions_A3.pdf) · [分目热图](publications/submission/figures/Fig3_by_order.pdf) · [补充材料 Word 版](publications/submission/Supplementary.docx)

在仓库根目录运行 `python3 scripts/check_review.py` 和 `python3 scripts/check_december.py`。复现说明见 [Data S1](Data_S1/README.md)，稿件源文件与预印本存档见 [publications](publications/)。

[文件索引](PROJECT_FILES.md) · [引用 v1.8](CITATION.cff) · [版权](COPYRIGHT.md)
