# MiCucumber 海参环境 DNA 宏条形码引物

**Fei Xia** · The University of Tokyo · xf@g.ecc.u-tokyo.ac.jp · [English](README.md) · [简体中文](README.zh-CN.md)

**2026 年 12 月 27 日预印本工作稿** · [正文 PDF](publications/submission/MiCucumber_revision.pdf) · [Word](publications/submission/MiCucumber_revision.docx) · [Markdown](publications/submission/MiCucumber_revision.md) · [补充材料](publications/submission/Supplementary.pdf) · [数据与代码](Data_S1/) · [本稿引用](publications/submission/MiCucumber.bib)

MiCucumber 收录 17 对基础引物。16S 有 9 对，覆盖 XS 至 XL 五个长度组。12S 有 8 对候选引物，覆盖 XS 至 L 四个长度组。正文表 1 和表 2 共有 42 个命名条目，对应 39 条不同序列。

[配对与参考产物长度](Data_S1/sequences/MiCucumber_pairs_with_spans.csv) · [FASTA](Data_S1/sequences/all_testing_primers.fasta) · [CSV](Data_S1/sequences/all_testing_primers.csv) · [A3 位置图](publications/submission/MiCucumber_positions_A3.pdf) · [分目热图](publications/submission/figures/Fig3_by_order.pdf)

## 全球协作测试

欢迎各地研究团队在同一批样品中优先比较 S、[SD](Data_S1/sequences/SD.fasta) 和 [SD5](Data_S1/sequences/SD5.fasta)，分享检出、漏检及非目标结果，为后续修订提供依据。S 为非简并单对，SD 为简并单对，SD5 在 SD 基础上增加三条引物。三组引物的短 16S 条形码边界相同。讨论 4.1 提出了跨地区比较建议。我们也欢迎分类学家和博物馆合作扩充有凭证标本的区域参考库。

## 16S 参考序列匹配

各格依次为完全匹配、每条引物最多 1 个错配和最多 2 个错配时的累计数量。完整面板覆盖七个目。共同面板排除了 8 条对照引物结合位点不完整的记录。S 只评估了目标匹配。所有数值均为计算结果。

| 16S 方案 | 完整面板（174 种） | 共同面板（166 种） | 非目标标签（118,998 个） |
|---|---:|---:|---:|
| S | 5 / 26 / 110 | 5 / 26 / 109 | 未筛查 |
| SD | 0 / 24 / 130 | 0 / 24 / 127 | 0 / 0 / 2 |
| SD5 | 5 / 84 / 158 | 5 / 84 / 155 | 0 / 0 / 3 |
| LD | 29 / 66 / 99 | 29 / 64 / 92 | 0 / 0 / 45 |
| SD5 与 LD 去重合计 | 31 / 111 / 166 | 31 / 109 / 158 | 0 / 0 / 48 |

最多 1 个错配时，S 和 SD 共有 4 种匹配。SD5 覆盖 SD 的全部 24 种及 S 的 26 种中的 24 种。最多 2 个错配时，SD5 和 LD 两次独立搜索去重后合计覆盖 174 种中的 166 种，分属六个目。LD 额外覆盖的 8 种中有 7 种属于 Elasipodida。两组均未匹配无足目的 5 种。将引物首个 5′ 碱基排除在计分之外，SD5 非目标匹配由 3 个增至 261 个。

SD5 的 490 种不同条形码中有 480 种只对应一个种名，158 个物种中有 19 个共享条形码。对 455 个共同登录号进行[配对比较](Data_S1/results/revision/shared_pairs.csv)时，SD、SD5 和 LD 仍有相同的 7 对物种共享条形码。

[全部比较](Data_S1/results/comparison_202612/) · [交集与敏感性分析](Data_S1/results/revision/) · [参考矩阵](Data_S1/figures/reference_matrices/)

![图 2　五组 16S 引物的目标和非目标匹配](publications/submission/figures/Fig2.png)

## 复核

在仓库根目录运行 `python3 scripts/check_review.py` 和 `python3 scripts/check_december.py`。输入数据、代码和复算说明见 [Data S1](Data_S1/README.md)。[稿件目录](publications/)提供排版源文件和已发布的 v1.8。项目曾在 [2024 年日本珊瑚礁学会会议](https://nissili.co.jp/cms/wp-content/uploads/2024/11/JCRS_NL103.pdf#page=8)以 P-45 海报展示。

[文件索引](PROJECT_FILES.md) · [v1.8 引用](CITATION.cff) · [著作权](COPYRIGHT.md)
