[English](README.md) · **简体中文**

# MiCucumber 海参环境 DNA 宏条形码线粒体 PCR 引物组：计算评估覆盖 6 个目 166 种

**Fei Xia**

东京大学新领域创成科学研究科先端生命科学专攻，日本千叶县柏市 277-8561

*通讯作者* [xf@g.ecc.u-tokyo.ac.jp](mailto:xf@g.ecc.u-tokyo.ac.jp)

[PDF](publications/submission/MiCucumber_revision.pdf) · [Word](publications/submission/MiCucumber_revision.docx) · [稿件源文件](publications/submission/MiCucumber_revision.md) · [补充材料](publications/submission/Supplementary.pdf) · [Data S1](Data_S1/) · [引用此版本](publications/submission/MiCucumber.bib)

**引物** · [引物对及片段长度](Data_S1/sequences/MiCucumber_pairs_with_spans.csv) · [FASTA](Data_S1/sequences/all_testing_primers.fasta) · [CSV](Data_S1/sequences/all_testing_primers.csv) · [SD](Data_S1/sequences/SD.fasta) · [SD5](Data_S1/sequences/SD5.fasta)

**目录** · [摘要](#摘要) · [引言](#1-引言) · [材料与方法](#2-材料与方法) · [结果](#3-结果) · [讨论](#4-讨论) · [结论](#5-结论) · [参考文献](#参考文献) · [项目资源](#项目资源)

## 摘要

一些海参潜伏在泥沙中，目视调查时容易漏检，近缘种之间也常难以区分。为利用环境 DNA（eDNA）宏条形码调查海参纲（Holothuroidea），我们开发了 MiCucumber 引物组，包括 17 对线粒体 16S 和 12S 引物。我们利用 174 种海参的参考序列，通过计算分析比较了界定同一段 16S 短条形码的三组引物。每条引物最多允许 1 个错配时，非简并引物对 S 和简并引物对 SD 分别匹配 26 种和 24 种，两者仅有 4 种重合。在 SD 的基础上增加 3 条引物后，覆盖范围扩大到 84 种，新增物种主要来自 Holothuriida 和 Dendrochirotida。在这一阈值下，由 5 条引物组成的 SD5 未匹配 MIDORI2 中的任何一个非目标物种标签（共 118,998 个）。每条引物最多允许 2 个错配时，SD5 匹配了 158 种海参和 3 个非目标标签。用长片段 16S 引物组 LD 单独检索，又增加了 8 种海参，其中 7 种属于 Elasipodida。两次检索合计匹配 6 个目的 166 种海参（166/174，95.4%）和 48 个非目标标签。比较同一批 455 条记录时，LD 比 SD5 区分出更多序列类型，但共享条形码的仍是同样的 7 对物种。我们建议在野外调查中平行比较 S、SD 和 SD5，并与分类学家合作，复核物种鉴定，扩充区域参考序列库。

**关键词** 海参纲 · 环境 DNA · 宏条形码 · 线粒体 DNA · 引物特异性 · DNA 条形码

## 1 引言

糙海参（*Holothuria scabra*）会潜入泥沙，潜水调查时很容易漏掉。E et al.（2023）在中国涠洲岛周边海域利用环境 DNA（eDNA）调查糙海参的分布，并评估幼参增殖放流的效果。将调查对象从一个物种扩展到整个海参群落，就需要从同一份样品中辨认多个物种。利用 eDNA 宏条形码分析海参释放到海水中的 DNA，有望了解哪些海参在同一地点共存。

eDNA 调查能检出哪些物种，部分取决于引物的选择（Chen et al. 2025）。海水中混有多种生物的 DNA，研究人员已使用类群特异性引物开展鱼类、珊瑚和鲸类调查（Miya et al. 2015, McCartin et al. 2024, Ushio et al. 2025）。海参引物既要兼顾海参纲七个目之间的序列差异（Miller et al. 2017），又要尽量减少其他动物 DNA 的扩增。

要根据序列鉴定物种，还需要有相应的参考库。Martino et al.（2025）在威尼斯潟湖调查时，检出了当地已知 15 种棘皮动物中的 8 种。在未检出的物种中，有 3 种海参当时在 GenBank 中缺少 16S 参考序列。即使有标本可供比对，近缘海参有时仍然很难区分（Uthicke et al. 2010, Lizano et al. 2024）。

已有研究提出了几个适合作为海参条形码的线粒体区段（Licuanan and Matias 2022）。将引物移至更保守的位置，可能同时改变它所匹配的物种和条形码内的变异位点（Ficetola et al. 2010）。因此，我们想知道，在保留同一段条形码的前提下，物种覆盖范围能扩大多少。

我们开发了针对线粒体 16S 和 12S 的 MiCucumber 引物组（表 1、2）。利用 174 种海参的参考序列，我们比较了界定同一段 16S 短条形码的三组引物，随后考察了一段较长且与其部分重叠的区段能否覆盖更多物种，或区分共享短条形码的物种。我们邀请世界各地的研究人员结合当地物种名录测试 MiCucumber，并根据各地的调查结果持续改进引物。

**表 1.** MiCucumber 线粒体 16S 和 12S 引物对。产物长度包含两端引物，以 *Apostichopus japonicus* 线粒体基因组（AB525437.1）为参考。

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

XS、S、M、L 和 XL 表示同一基因内的相对产物长度。D 表示相应引物对的简并版本。16S 的 XS 引物对也含有简并碱基。16S 覆盖情况见表 3，12S 引物位置见图 S2。

**表 2.** 16S SD5 的 5 条组成引物（第 1–5 行）及针对不同海参类群的 3 条引物（第 6–8 行）。F 和 R 分别表示正向和反向引物。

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

F0 和 R0 分别是 SD 的正向和反向引物（表 1）。表 1 和表 2 共列出 42 个条目，对应 39 条不同序列（Data S1）。SD5 及其不同子集的覆盖情况见表 3 和表 S3。

## 2 材料与方法

### 2.1 引物组与参考序列

MiCucumber 包括线粒体 16S rRNA 基因引物 9 对、12S rRNA 基因引物 8 对（表 1）。以 *Apostichopus japonicus*（AB525437.1）为参考，16S 和 12S 的预测产物长度分别为 191–396 bp 和 176–346 bp（图 1、图 S2）。物种覆盖率和条形码共享情况均基于 16S 评估。

在 1,848 条公开的 16S 记录中，253 条未鉴定到种，83 条缺少可供比较的区段，6 条种名尚未厘清（S1 节）。我们将其余 1,506 条记录按物种分组，依据完整区段数、碱基模糊程度和比对覆盖范围排序，为 174 个物种各选出 1 条代表序列。引物错配数不参与排序。

我们用 MAFFT（Katoh and Standley 2013）比对序列，并将引物位点映射到 AB525437.1（图 1）。完整的结合位点须跨越两端边界，覆盖参考位点长度的至少 90%，且不含模糊碱基。多条引物组成的引物组以各结合位点的最外侧边界为准。

### 2.2 16S 短片段与长片段

非简并引物对 S 和简并引物对 SD 在 AB525437.1 上界定同一段长 178 bp 的条形码（位置 978–1155）。SD5 在 SD 的基础上增加 1 条正向和 2 条反向引物（表 2）。6 种正反向组合的条形码边界相同。LD 包含 1 条针对 Elasipodida 的补充正向引物，界定的条形码较长（位置 892–1151），与短条形码部分重叠。

我们用 6 个目的 169 种海参筛选 SD5，在最终评估中加入 5 种无足目海参。筛选时考虑了 3′ 端末 3 个碱基的匹配情况、完全匹配和每条引物最多 1 个错配时的覆盖率，以及与另外 31 条记录和 MIDORI2 非目标序列的匹配情况（S2 节）。我们用 Primer3（Untergasser et al. 2012）估算熔解温度，逐一移除 SD5 中的引物，评估各自的贡献（表 S1、S3）。

我们将 SD、SD5 和 LD 与 hol.11（Licuanan and Matias 2022）和 Holo3（[Manuputty et al. 2026，预印本](https://doi.org/10.3897/arphapreprints.e227713)）进行比较。8 条代表序列缺少完整的 hol.11 反向引物结合位点，其余 166 种构成五组引物的共同参考集（表 S2）。S 用作海参纲内部比较的基准。

### 2.3 目标与非目标匹配

我们用 Cutadapt 5.0（Martin 2011）在两条链上搜索成对出现的全长引物匹配。每条引物的错配上限分别设为 0、1 和 2。各位置权重相同，兼容的简并碱基计为匹配。排除含插入或缺失的比对，要求产物长 150–500 bp，两引物间的序列至少长 50 bp。每个阈值下，每条记录在每组引物中只计一次。对 SD 和 SD5 另作一次检索，计分时排除每条引物 5′ 端的首个碱基。

我们将 SD、SD5、LD 及两对参照引物与 MIDORI2 GB273 中的线粒体 16S 序列进行比对（Leray et al. 2022）。每个物种标签保留最长记录，等长时保留首条。统计海参纲以外的匹配，单独统计其他棘皮动物，并对长度至少 1,200 bp 的记录重复分析（表 S4、S5）。合并 SD5 与 LD 各自的检索结果时，每个物种或标签只计一次。

![MiCucumber 16S 扩增区域](publications/submission/figures/Fig1.png)

**图 1.** MiCucumber 的 5 个 16S 区段在 *Apostichopus japonicus*（AB525437.1）上的位置。箭头表示正向（F）与反向（R）引物位点。图示 31 条序列涵盖 7 个目、21 个科。颜色表示各位置上所示碱基在全部 174 条代表序列中的频率。缺口计入分母，因此在不完整序列的两端，碱基频率可能降低。白色表示缺口或模糊碱基。

### 2.4 条形码共享与序列一致性

比较条形码时，我们在全部 1,848 条记录中重新检索，每条引物最多允许 2 个错配。保留已鉴定到种且引物之间不含模糊碱基的序列，统计仅对应一个种名的条形码数和至少与另一物种共享一条条形码的物种数。剔除一条曾以两个种名报道的记录后重复统计（S4 节）。比较不同区段时，仅使用图 2 中五组引物共同匹配的记录。计算两两序列一致性时，每个匹配的代表物种取一条比对后的条形码，并排除任一序列出现缺口的位置。

## 3 结果

### 3.1 16S 引物组的物种覆盖率

S 和 SD5 各完全匹配 5 种海参，两组没有重合。SD 没有完全匹配的物种（表 3）。每条引物最多允许 1 个错配时，S 匹配 26 种，SD 匹配 24 种，只有 4 种重合。SD5 匹配 84 种，其中包括 SD 匹配的全部 24 种和 S 匹配的 26 种中的 24 种。这 84 种中有 40 种与 S 和 SD 均不匹配（Data S1）。与 SD 相比，SD5 新增 35 种 Holothuriida、23 种 Dendrochirotida 和 2 种 Synallactida。在另外 31 条记录中，S、SD 和 SD5 分别匹配 1、4 和 9 条（表 S2）。

在相同阈值下，LD 在 SD5 之外又匹配了 21 种 Holothuriida 和 6 种 Elasipodida。每条引物最多允许 2 个错配时，SD5 匹配 158 种，LD 匹配 99 种，其中 91 种重合。仅与 LD 匹配的 8 种包括 7 种 Elasipodida 和 1 种 Holothuriida。两组合计覆盖 174 种中的 166 种（95.4%），分属 6 个目。5 种无足目海参与这两组引物均不匹配（图 S1）。

在 166 种海参组成的共同参考集中，每条引物最多允许 2 个错配时，SD、SD5 和 LD 分别匹配 127、155 和 92 种。SD5 和 LD 合计匹配其中的 158 种（95.2%）。两对参照引物 hol.11 和 Holo3 分别匹配 163 和 166 种（图 2A）。

![目标覆盖率与非目标匹配](publications/submission/figures/Fig2.png)

**图 2.** 五组 16S 引物与海参和其他动物序列的匹配情况。（A）五组引物结合位点均完整的 166 种海参的覆盖率。（B）MIDORI2 GB273 中 118,998 个非目标物种标签的匹配数。B 图纵轴采用 log₁₀（计数 + 1）变换，刻度标注原始数值。连线表示同一组引物在三个错配阈值下的结果。

### 3.2 非目标匹配与计分规则的影响

**表 3.** 174 种海参的覆盖率和 118,998 个非目标标签的匹配数。百分比以 174 种海参为分母。每条引物最多允许 1 个错配时，SD、SD5 和 LD 均未匹配非目标标签。末行合并 SD5 与 LD 的检索结果，每个物种或标签只计一次。所有计数均按引物全长计分。

| 16S 方案 | 完全匹配 | ≤1 个错配 | ≤2 个错配 | 非目标（≤2） |
| --- | ---: | ---: | ---: | ---: |
| S | 5 (2.9%) | 26 (14.9%) | 110 (63.2%) | 未筛查 |
| SD | 0 (0.0%) | 24 (13.8%) | 130 (74.7%) | 2 |
| SD5 | 5 (2.9%) | 84 (48.3%) | 158 (90.8%) | 3 |
| LD | 29 (16.7%) | 66 (37.9%) | 99 (56.9%) | 45 |
| SD5 或 LD | 31 (17.8%) | 111 (63.8%) | 166 (95.4%) | 48 |

每条引物最多允许 2 个错配时，SD 匹配了蔓足类 *Capitulum mitella* 和双壳类 *Chionopsis intapurpurea*。SD5 还匹配了另一种双壳类 *Tapes platyptycha*。LD 匹配 39 个节肢动物和 6 个脊索动物标签，与 SD5 合计匹配 48 个非目标标签。在海参纲以外的 1,079 个棘皮动物标签中，三组引物均无匹配（表 S4、S5）。

在这一阈值下，hol.11 和 Holo3 分别匹配 49,352 和 34,148 个非目标标签（图 2B）。将比较范围限定为长度至少 1,200 bp 的 33,551 条非目标记录时，hol.11 匹配 20,808 条，Holo3 匹配 16,045 条，SD5 匹配 1 条（表 S4）。

每条引物最多允许 1 个错配时，分别从 SD5 中移除 F29、R14 或 R83，174 种海参中的匹配数由 84 种降至 51、57 或 83 种（表 S3）。每条引物最多允许 2 个错配时，若计分时忽略每条引物 5′ 端的首个碱基，海参匹配数由 158 种升至 160 种，非目标匹配数由 3 个标签升至 261 个。

### 3.3 物种间的条形码共享

S、SD 和 SD5 分别对应 379、427 和 490 种不同的条形码（表 S6）。与 SD5 匹配的 1,351 条记录涵盖 158 种海参，其中 65 种各只有 1 条记录。490 种条形码中，480 种（98.0%）仅对应一个种名。其余 10 种共享条形码出现在 87 条记录中，涉及 158 种海参中的 19 种（12.0%）。各目内序列的两两一致性见图 3。

图 2 中五组引物共同匹配的 455 条记录来自 75 种海参。对这批记录，LD 可区分出 270 种条形码，SD 和 SD5 各为 230 种。三组引物中共享条形码的 7 对物种完全相同，共涉及 13 种海参（表 4）。

**表 4.** 图 2 中五组引物共同匹配的 455 条记录（75 种）中，物种间共享条形码的情况。两条引物之间每种不同的序列只计一次。末列为至少与另一物种共享一条条形码的物种比例。

| 引物组 | 不同序列数 | 仅对应一个种名 | 对应多个种名 | 共享序列的物种比例 |
| --- | --- | --- | --- | --- |
| 16S SD | 230 | 223 | 7 | 13/75 |
| 16S SD5 | 230 | 223 | 7 | 13/75 |
| 16S LD | 270 | 263 | 7 | 13/75 |
| hol.11 | 244 | 238 | 6 | 12/75 |
| Holo3 | 230 | 223 | 7 | 13/75 |

![各目内的 SD5 序列一致性](publications/submission/figures/Fig3.png)

**图 3.** 海参纲 6 个目中各目内 SD5 条形码的两两序列一致性。每条引物最多允许 2 个错配时，共匹配 158 种，每种选取 1 条序列。两轴的分类顺序相同。实线框和虚线框分别标示科和属（McCartin et al. 2024）。图中标出了物种数较多的科。所有面板使用同一色标（50–100%）。

## 4 讨论

### 4.1 物种覆盖率与特异性

每条引物最多允许 1 个错配时，S 和 SD 匹配的物种数几乎相同，两者却只有 4 种重合。两对引物界定的条形码边界完全相同，因此物种名单的差异来自引物结合位点。SD5 的覆盖范围比任何一对单独使用时都更广，尤其是在 Holothuriida 和 Dendrochirotida 中。由于条形码区段保持不变，三组引物对应的序列可以直接比较。

对深海群落调查而言，LD 的价值可能比总体覆盖率的增幅所显示的更大。每条引物最多允许 2 个错配时，LD 新增的 8 种海参中有 7 种属于 Elasipodida。该目 22 种海参中，单用 SD5 匹配 14 种，合并两次检索结果后可匹配 21 种。在天皇海山链，Elasipodida 是采获物种最丰富的两个目之一（Kremenetskaia et al. 2026）。

在共同参考集中，每条引物最多允许 2 个错配时，两对参照引物匹配的海参种数均多于 SD5。两对参照引物还各自匹配了数百个其他棘皮动物标签，SD5 则未匹配其中任何一个。SD5 的非目标匹配数对 5′ 端的计分方式尤为敏感。忽略每条引物的首个碱基后，非目标匹配增加 258 个标签，海参却仅增加 2 种。在水生无脊椎动物调查中，目标类群的读数占比有时低于数据库比对所提示的比例（Chen et al. 2025）。

### 4.2 利用短条形码鉴定物种

在海洋鱼类中，较长的线粒体条形码可以区分部分共享短条形码的近缘种（Doorenspleet et al. 2025）。比较同一批 455 条海参记录时，LD 比 SD5 多区分出 40 种序列类型。两个区段的长度和位置都有差异，但共享条形码的仍是同样的 7 对物种。

条形码共享在多大程度上影响鉴定，取决于样品中有哪些物种。Ushio et al.（2025）在开发 μCeta 时，使用 4 组候选引物都能扩增鲸类组织 DNA。但在水族馆水样中，由于条形码的种间变异太小，其中 3 组各自至少误判了 1 种。SD5 匹配了 158 种海参，近八分之一的物种与其他物种共享条形码，而这些共享条形码仅占不同序列类型的 2%。

有时，单条参考记录就会影响我们对共享条形码的判断。同一种条形码出现在 55 条 *Isostichopus badionotus* 记录和 1 条标为 *Stichopus horrens* 的记录（MN128376.1）中。Yang et al.（2019）将后一条记录报道为 *Stichopus variegatus*，Drake et al.（2021）则将其列为 *S. horrens*。复核凭证标本有助于厘清这两个属的海参是否确实共享该条形码（S4 节）。

对于各自只有 1 条记录的 65 种海参，我们对其 SD5 条形码的地理变异还知之甚少。Torres et al.（2026）在海洋腹足类 Gastro16 研究中利用博物馆藏品扩充参考库，为填补这类空缺提供了实例。海参分类学家可以将参考序列与标本、照片和骨片装片关联起来，记录不同地点的种内变异。当物种界限发生变化时，也可据此复核原有鉴定（Watts et al. 2026）。

### 4.3 MiCucumber 的跨区域评估

我们建议优先在同一批样品中平行比较 S、SD 和 SD5，考察参考序列中观察到的覆盖差异能否在当地海参群落中重现。参考 Kogayu et al.（2023）使用 MiFish 的研究，我们建议采用 KOD One PCR Master Mix（TOYOBO）开展这一比较。组成已知的模拟群落可用于判断各组引物漏检了哪些物种，海水样品还能反映其他动物的序列读数占比。

水生昆虫引物 fwhF2/EPTDr2n 在瑞士 92 条河流中的评估，展示了比较不同区系的价值（Leese et al. 2021, Brantschen et al. 2022）。我们邀请各大洋的研究团队分享每组引物的检出名录，同时注明当地已知分布却未检出的物种。若不同海域反复漏检相同谱系，就可以据此修订 MiCucumber。再用新样品比较前后版本，便能检验一个地区的改进能否推广至其他海域。

## 5 结论

SD5 保留了同一段 16S 短条形码，扩大了 MiCucumber 对不同海参类群的覆盖范围。较长的 LD 区段额外覆盖的物种主要属于 Elasipodida，仍有同样的 7 对物种无法区分。要判断海水中的 DNA 能鉴定出哪些海参，还需结合当地物种名录和凭证标本。

## 数据可用性

Data S1 提供引物目录、各登录号的结果和分析脚本。每条记录均列出带版本号的登录号、种名及是否纳入分析的决定（Takahashi et al. 2025）。源数据见 [MiCucumber 仓库](https://github.com/GUIBA-EX/MiCucumber/tree/d9f920800dfaacf6c5a5b88dc1e1f5f4bcdffc52)和 [MIDORI2 GB273](https://doi.org/10.5281/zenodo.22685701)。

## 声明

**伦理声明**　本研究使用公开序列，未开展新的动物采样或测序。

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
