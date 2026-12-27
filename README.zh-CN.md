![MiCucumber](figures/MiCucumber_overview_current.png)

# MiCucumber：海参环境 DNA 线粒体引物的计算设计与评估

**Fei Xia** · The University of Tokyo · xf@g.ecc.u-tokyo.ac.jp · [English](README.md) · [简体中文](README.zh-CN.md)

[修订论文工作稿 PDF](publications/submission/MiCucumber_revision.pdf) · [论文源稿](publications/submission/MiCucumber_revision.md) · [全部引物 FASTA](sequences/all_testing_primers.fasta) · [全部寡核苷酸 CSV](sequences/all_testing_primers.csv) · [补充引物表](publications/submission/supplementary_primers.csv)

[Word 稿件](publications/submission/MiCucumber_revision.docx) · [补充材料 PDF](publications/submission/Supplementary.pdf) · [引物对表](publications/submission/ESM_1.xlsx) · [完整序列表](publications/submission/ESM_2.xlsx) · [Fig. 1 A4](publications/submission/figures/Fig1_A4.pdf)

## 16S 短片段方案

[SD5（2F + 3R）](sequences/SD5.fasta) 为五条引物的组合。[SD（1F + 1R）](sequences/SD.fasta) 为原始简并引物对。SD5 保留 SD 两条引物，另加 F29、R14 和 R83。六种正反向配对的内部条形码区相同。早期树手目补充引物仅用作历史对照，两个文件均不包含该条原序列。

[四套详细方案](sequences/detailed_assays.fasta)还包括带 Elasipodida 补充引物的 16S LD 和 COI LD 引物对。完整目录包含 16S、12S 和 COI 共 29 对基础引物、3 条谱系补充引物及 SD5 的 5 条记录。66 条记录中有 61 种不同的序列。XS 至 XL 表示长度等级，D 表示简并。[16S 基础引物对](sequences/primer_pairs.csv) · [12S 与 COI 基础引物对](markers/12S_COI/candidates.csv)

## 2026 年 12 月 27 日修订稿

以 [2024 年日本珊瑚礁学会海报 P-45](https://nissili.co.jp/cms/wp-content/uploads/2024/11/JCRS_NL103.pdf#page=8) 记录项目沿革。本次用相同的序列筛选规则比较 MiCucumber、[hol.11](https://doi.org/10.56899/151.03.14) 和 [Holo3](https://doi.org/10.3897/arphapreprints.e227713)。本版为计算研究工作稿，旧版 [v1.8](publications/MiCucumber_preprint.pdf) 使用了不同的面板及匹配规则。

![主图 2，海参共同面板与非目标参考匹配](publications/submission/figures/figure2_coverage.png)

### 16S 共同面板

每格依次列出每条引物允许 0、≤1、≤2 个错配时的匹配数。174 条代表记录中，8 条未完整覆盖 hol.11 反向结合区。共同面板只保留其余 166 条。非目标统计来自MIDORI2 GB273 数据库，每个物种标签保留最长序列。

| 方案 | 共同面板（166） | 全部代表（174） | 非目标标签（118,998） |
|---|---:|---:|---:|
| MiCucumber 16S SD | 0 / 24 / 127 | 0 / 24 / 130 | 0 / 0 / 2 |
| MiCucumber 16S SD5 | 5 / 84 / 155 | 5 / 84 / 158 | 0 / 0 / 3 |
| MiCucumber 16S LD | 29 / 64 / 92 | 29 / 66 / 99 | 0 / 0 / 45 |
| hol.11 | 122 / 161 / 163 | 122 / 161 / 163 | 1 / 1,267 / 49,352 |
| Holo3 | 144 / 164 / 166 | 150 / 172 / 174 | 423 / 6,370 / 34,148 |

每端最多 1 个错配时，SD5 保留 SD 命中的全部 24 种，新增 60 种。每端最多 2 个错配时，SD5 与 LD 分别搜索后合计覆盖 174 种中的 166 种，均未命中 5 种无足目。筛选 SD5 时参考了排除无足目后的 169 种、额外记录及 MIDORI2 背景数据。若忽略每条引物的 5′ 首位，每端最多 2 个错配时，SD 的非目标标签从 2 增至 237，SD5 从 3 增至 261。结果受匹配规则影响，部分评价数据参与过筛选。[组分与 5′ 端敏感性核查](results/comparison_202612/sd_sensitivity.csv)

普通 S 引物对在 174 种中分别命中 5、26、110 种。COI LD 在单独的 274 种面板中分别命中 10、58、118 种，未命中 242,622 个 COI 非目标标签中的任何一个。

**共同记录的条形码比较**　SD5 和 Holo3 共同检出 158 个物种的 1,351 条无模糊碱基记录。两者按序列分组的结果完全一致，共 490 组。SD5 多出的 11 个碱基没有进一步拆分这些组。单对 SD 与 Holo3 共有 1,255 条记录，二者均形成相同的 427 组。

[比较数据与复现说明](results/comparison_202612/README.md) · [逐条判定](results/comparison_202612/membership.csv) · [共同记录](results/comparison_202612/sd5_holo3_shared.csv) · [分目结果](publications/submission/figures/FigS6.png) · [片段一致度](publications/submission/figures/figure3_identity.png) · [引物位置](publications/submission/figures/figure1_positions.png)

## 四套详细比较方案的序列

序列按 5′→3′ 方向书写，按所属方案分别列出。

| 方案 | 寡核苷酸 | 序列 |
|---|---|---|
| 16S SD | F | `TAAGAAAGACGARAAGACCCTRTC` |
| 16S SD | R | `GAGAAGATGACGCTGTTATCCCTR` |
| 16S SD5 | F0 | `TAAGAAAGACGARAAGACCCTRTC` |
| 16S SD5 | F29 | `TCAGAAAGACGAGAAGACCCTGTC` |
| 16S SD5 | R0 | `GAGAAGATGACGCTGTTATCCCTR` |
| 16S SD5 | R14 | `AGGAGATGACGCTGTTATCCCTG` |
| 16S SD5 | R83 | `TTAAAGGAGATTACGCTGTTATCCCTG` |
| 16S LD | F | `AGACTTGTATGAAYGGCRAAACMT` |
| 16S LD | F-Elasipodida | `AAACTAGTATGAATGGCTTTTCAT` |
| 16S LD | R | `CGCTGTTATCCCTGCRGT` |
| COI LD | F | `AAAATGCGAACYCCAGGARTWAC` |
| COI LD | R | `GGTTCTTGCTTWCCTCTRTARTG` |

## 参考片段分辨率

在可评价参考记录中，各方案仅对应一个物种的片段占所有不同片段的比例分别为 16S SD 417/427、SD5 480/490，16S LD 为 338/346，COI LD 为 666/683。Holo3 对应的全部记录为 507/518。详见[不同分类层级结果](results/comparison_202612/resolution.csv)和[共享序列](results/comparison_202612/collisions.csv)。

<details>
<summary>16S 基础引物对（不含谱系补充序列）</summary>

| 16S | F (5′–3′) | R (5′–3′) |
|---|---|---|
| XS | `AACTTTGGTTGGGGYAAC` | `TTTCCCCAATCCAACATCGA` |
| S | `CCAGAAAGACGAGAAGACCCTGTC` | `GAGGAGATAACGCTGTTATCCCTG` |
| SD | `TAAGAAAGACGARAAGACCCTRTC` | `GAGAAGATGACGCTGTTATCCCTR` |
| M | `AAACTTCTATTAACGTGAAGAA` | `GTTATCCCTGCGGTAACT` |
| MD | `AAACTTCTATTHAYGTGAAGAA` | `GTTATCCCTGCGGTAACT` |
| L | `AGACTCGTATGAACGGCAAAACCT` | `CGCTGTTATCCCTGCGGT` |
| LD | `AGACTTGTATGAAYGGCRAAACMT` | `CGCTGTTATCCCTGCRGT` |
| XL | `GGTCACGCCTGCCCAGTGGA` | `AAGATAACGCTGTTATCCCTGCGGTAACTT` |
| XLD | `GGTAACGCCTGCCCARTGGA` | `GAGATTACGCTGTTATCCCTGCGGTAACTD` |

</details>

<details>
<summary>先前比较与补充材料</summary>

[全部基础引物序列及先前错配梯度](publications/submission/supplementary_primers.csv) · [补充材料](publications/submission/Supplementary.pdf)

</details>

[旧版方法（v1.8）](docs/METHODS.zh-CN.md) · [著作权](COPYRIGHT.md) · [v1.8 引用信息](CITATION.cff) · [项目文件索引](PROJECT_FILES.md)
