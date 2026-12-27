Working preprint · 27 December 2026 · Not peer reviewed

# MiCucumber — in silico design and evaluation of mitochondrial primers for sea cucumber eDNA metabarcoding

Fei Xia

Department of Integrated Bioscience, Graduate School of Frontier Sciences, The University of Tokyo, Kashiwa 277-8561, Chiba, Japan

*Correspondence: Fei Xia, xf@g.ecc.u-tokyo.ac.jp*

## Abstract

Primer choice affects which sea cucumbers an environmental DNA survey can detect and how well the recovered barcodes distinguish species. We compared a degenerate mitochondrial 16S primer pair (MiCucumber SD) with a five-oligonucleotide pool (SD5) targeting the same insert. With at most one mismatch per primer, SD matched 24 of 174 species and SD5 matched 84. Neither matched any of 118,998 non-target species labels in MIDORI2. Among 166 species with complete binding regions for all comparators, SD5 matched 155 at up to two mismatches per primer and Holo3 matched all 166. At this threshold, SD5 matched three non-target labels and Holo3 matched 34,148. On the 1,351 accessions shared by SD5 and Holo3, the two assays grouped records identically into 490 distinct barcodes. A separate cytochrome c oxidase subunit I assay matched 118 of 274 representatives. The SD5 design used the reference data evaluated here. Experimental comparisons are needed to establish how these differences affect recovery from environmental samples.

**Keywords** Holothuroidea · Environmental DNA · Metabarcoding · Primer specificity · Mitochondrial barcodes

## Introduction

Sea cucumbers contribute to sediment processing and are harvested for food and other products. International trade in several teatfish species, including *Holothuria fuscogilva*, *H. nobilis* and *H. whitmaei*, is regulated under Appendix II of the Convention on International Trade in Endangered Species of Wild Fauna and Flora (CITES 2026). Reference-based primer evaluation can guide the development of surveys of harvested populations and their associated sea cucumber assemblages. Genetic methods support identification in a group with cryptic morphology, variable appearance and difficult-to-observe habitats. Mitochondrial sequences have been used to identify commercial species and investigate the taxonomy of Stichopodidae (Uthicke et al. 2010; Byrne et al. 2010; Wen et al. 2011). Xing et al. (2021) developed a short COI barcode for identifying sea cucumber products.

Environmental DNA can provide a complementary way to characterize assemblages without collecting every organism. A COI TaqMan assay has been applied to monitoring the sea cucumber *Holothuria scabra* in coastal waters (E et al. 2023). Short regions can be useful when template DNA is fragmented, but the chosen primer-binding sites and reference library constrain which taxa can be detected and identified. The MiFish 12S primers for fishes and Anth-28S primers for anthozoans illustrate taxon-focused marker development (Miya et al. 2015; McCartin et al. 2024).

Licuanan and Matias (2022) proposed short 16S barcodes for echinoderms, including hol.11 for sea cucumbers. The MiCucumber project was presented at the 2024 meeting of the Japanese Coral Reef Society (Xia et al. 2024). A recent preprint describes Holo3 and reports results from tissues, mock communities and field samples (Manuputty et al. 2026). When two assays target overlapping regions of 16S, do they differ mainly in the species they recover or in the ability to distinguish those species?

We asked whether adding oligonucleotides to a degenerate pair could increase retrieval without changing the intervening barcode. We then compared target coverage, non-target matching and barcode resolution across assays (Ficetola et al. 2010, 2024). We evaluated three MiCucumber 16S formulations and one cytochrome c oxidase subunit I (COI) pair in detail. The catalogue contains 29 baseline pairs across 16S, 12S and COI (Online Resources 1 and 2).

## Materials and methods

### Reference panels

The 16S collection contained 1,848 records. After excluding 253 without species identifications, 83 without an evaluable window and six with unresolved names, we chose one representative per species by window completeness, sequence quality and reference coverage. This retained 174 species and set aside 1,332 additional records for the representative analysis. We used the archived GBIF and NCBI name audit and retained the original order assignments. Some sequences came from an earlier MiStar collection for which the search date and complete query were unavailable.

For COI, 283 of 357 representatives from 5,681 eligible records spanned both L binding sites in the archived alignment. We reconciled names against WoRMS (WoRMS Editorial Board 2026) using the classification of Miller et al. (2017) as context. Four names lacked an exact species match. Collapsing redundant names left 274 representatives. We retained the original first exact match after removal of subgeneric names, audited the accepted genus and family, and repeated the counts excluding names associated with multiple valid AphiaIDs (Online Resource 3).

### Candidate selection and comparators

S and L denote short and long windows and D denotes degeneracy. The SD pair targets the short 16S window. SD5 retains both SD primers and adds one forward and two reverse oligonucleotides (Table 1). All six forward–reverse combinations share the same inner binding boundaries. The 16S LD assay includes a forward supplement for Elasipodida. We also evaluated the ordinary S pair and compared the MiCucumber assays with hol.11 and Holo3.

We selected SD5 using 169 representatives from six orders, excluding the five Apodida from this design step. We examined variation at the SD sites, compatibility at the final three bases and the effect of varying the outer primer boundaries. For each direction, the screen considered up to three oligonucleotides with at most six concrete sequences after expanding degenerate codes. We favoured pools that preserved matches to the earlier three-oligonucleotide formulation, improved exact and one-mismatch retrieval and limited additional non-target matches (Online Resource 3). We returned all five Apodida to the full comparison. The MIDORI2 screen and additional accessions also informed selection.

Primer3 melting temperatures were computed for each concrete variant at 50 nM, with 50 mM monovalent cations, 1.5 mM divalent cations and 0.6 mM dNTPs (Untergasser et al. 2012). For 16S, we mapped the comparator sites to the same gene-relative coordinates as the MiCucumber windows (Fig. 1). Both sites had to be spanned, contain no ambiguous bases and retain at least 90% of the reference length as nucleotides. We report retrieval on the entire panel and compare assays on the intersection of evaluable records.

In the final comparison, SD comprised one forward and one reverse primer. We considered all combinations of the four forward and two reverse sequence variants of SD. The SD5 pool contained five forward and four reverse variants. We assessed the contribution of each component by removing one oligonucleotide at a time and repeating the search. For the additional reverse primer R83, we also compared its full sequence with the shorter form used in the earlier formulation.

**Table 1.** Primer sequences (5′–3′), numbers of concrete variants and calculated melting temperatures. Spans include primers on AB525437.1. For SD5 the span depends on the reverse primer. F0 and R0 are the SD pair. F (Elas.) is the Elasipodida supplement. Comparator sequences follow Licuanan and Matias (2022) and Manuputty et al. (2026).

| Assay | Primer | Sequence | Variants | Tm (°C) | Span (bp) |
|---|---|---|---:|---:|---:|
| 16S SD | F | TAAGAAAGACGARAAGACCCTRTC | 4 | 56.23–59.78 | 226 |
| 16S SD | R | GAGAAGATGACGCTGTTATCCCTR | 2 | 59.72–61.03 | 226 |
| 16S SD5 | F0 | TAAGAAAGACGARAAGACCCTRTC | 4 | 56.23–59.78 | 225–229 |
| 16S SD5 | F29 | TCAGAAAGACGAGAAGACCCTGTC | 1 | 61.82 | 225–229 |
| 16S SD5 | R0 | GAGAAGATGACGCTGTTATCCCTR | 2 | 59.72–61.03 | 226 |
| 16S SD5 | R14 | AGGAGATGACGCTGTTATCCCTG | 1 | 61.81 | 225 |
| 16S SD5 | R83 | TTAAAGGAGATTACGCTGTTATCCCTG | 1 | 60.90 | 229 |
| 16S LD | F | AGACTTGTATGAAYGGCRAAACMT | 8 | 57.41–62.60 | 302 |
| 16S LD | F (Elas.) | AAACTAGTATGAATGGCTTTTCAT | 1 | 54.82 | 302 |
| 16S LD | R | CGCTGTTATCCCTGCRGT | 2 | 57.06–59.81 | 302 |
| COI LD | F | AAAATGCGAACYCCAGGARTWAC | 8 | 57.69–61.37 | 293 |
| COI LD | R | GGTTCTTGCTTWCCTCTRTARTG | 8 | 54.61–59.25 | 293 |
| hol.11 | F | AGACGAGAAGACCCTGTC | 1 | 55.21 | 267 |
| hol.11 | R | CAATCCAACATCGAGGTC | 1 | 52.80 | 267 |
| Holo3 | F | GAGAAGACCCTGTCGAGCTT | 1 | 59.11 | 205 |
| Holo3 | R | GCTGTTATCCCTGCGGTA | 1 | 56.41 | 205 |

### Reference matching

Cutadapt 5.0 (Martin 2011) searched both orientations for a full-length forward primer linked to the reverse complement of the reverse primer. At each threshold we permitted up to zero, one or two mismatches per primer, counted IUPAC-compatible bases as matches and disallowed indels. No additional restriction was applied to the final three bases in this comparison. We required a primer-free insert of at least 50 bp and a product of 150–500 bp for 16S or 100–500 bp for COI. We searched every forward–reverse combination within each formulation and counted each accession once. To test sensitivity to the full-length rule, we repeated the SD and SD5 searches after dropping the first 5′ base of each oligonucleotide. A separate retrieval check used 31 additional 16S accessions screened for overlap with prior project inputs (Online Resource 3).

For MIDORI2 GB273 (Leray et al. 2022), we retained the longest sequence for each species label from each SINTAX unique-sequence file, keeping the first record on ties. We applied the same matching rules and classified hits by the Holothuroidea class label. To examine the influence of short references we repeated the 16S counts for sequences of at least 1,200 bp.

### Reference-insert comparisons

We searched all 1,848 16S and 5,681 COI records at up to two mismatches per primer. We retained unambiguous primer-free inserts with assigned species names and required an exact WoRMS species match for COI. We counted distinct inserts carrying only one label at each taxonomic rank. Each insert counted once, regardless of the number of records. We also counted species sharing at least one insert with another species.

To control for differences in the accessions recovered, we repeated the comparison on records shared across SD, SD5, LD, hol.11 and Holo3. We also compared Holo3 separately with each short degenerate formulation. For each comparison we tested whether the sets of accessions grouped by identical insert were the same in both directions. Identity plots use one matched representative per species, MAFFT alignments (Katoh and Standley 2013) and positions without gaps in either sequence.

![16S alignment and five primer length classes](figures/Fig1.png){width=174mm}

**Fig. 1** Five 16S primer windows on the *Apostichopus japonicus* reference AB525437.1. Colours show the frequency of each displayed base among all 174 aligned sequences, including gaps in the denominator. White marks gaps or ambiguous bases. Grey rows separate orders. Arrows mark forward and reverse sites. The 31 illustrated species represent 21 families. Selection criteria and accessions are given in Online Resource 3 and the figure source table.

## Results

### Target retrieval

At one mismatch per primer, SD5 retained all 24 SD matches and added 60 species, including 35 Holothuriida, 23 Dendrochirotida and two Synallactida. At two mismatches, SD matched 130 of 174 representatives and SD5 matched 158 (Table 2). LD matched 99, of which 91 also matched SD5. The union of these separate SD5 and LD searches contained 166 of 174 species. Holo3 matched all 174, including the five Apodida missed by all three MiCucumber formulations. The ordinary S pair matched 5, 26 and 110 species across the three thresholds (Fig. S6).

**Table 2.** Reference retrieval by order. Each cell gives the counts for exact matching, ≤1 and ≤2 mismatches per primer. SD, SD5, LD, hol.11 and Holo3 use the 174-species 16S panel. Eight lack a complete hol.11 window (Table S1). COI uses a separate panel.

| Order | 16S n | SD | SD5 | LD | hol.11 | Holo3 | COI n | COI LD |
|---| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Apodida | 5 | 0/0/0 | 0/0/0 | 0/0/0 | 0/2/4 | 1/3/5 | 19 | 0/1/1 |
| Dendrochirotida | 36 | 0/1/21 | 1/24/35 | 0/4/9 | 19/35/35 | 29/36/36 | 86 | 1/18/30 |
| Elasipodida | 22 | 0/0/14 | 0/0/14 | 0/6/15 | 4/14/14 | 9/22/22 | 38 | 0/0/2 |
| Holothuriida | 77 | 0/15/64 | 4/50/76 | 29/56/72 | 68/77/77 | 77/77/77 | 82 | 8/26/58 |
| Molpadida | 4 | 0/1/4 | 0/1/4 | 0/0/0 | 4/4/4 | 4/4/4 | 8 | 0/4/5 |
| Persiculida | 4 | 0/0/2 | 0/0/3 | 0/0/0 | 2/4/4 | 4/4/4 | 9 | 0/0/1 |
| Synallactida | 26 | 0/7/25 | 0/9/26 | 0/0/3 | 25/25/25 | 26/26/26 | 32 | 1/9/21 |
| Total | 174 | 0/24/130 | 5/84/158 | 29/66/99 | 122/161/163 | 150/172/174 | 274 | 10/58/118 |

Eight records lacked the full hol.11 reverse site. On the common panel of 166 species, the numbers matched exactly were zero for SD, five for SD5 and 144 for Holo3. At up to two mismatches per primer, SD matched 127, SD5 155, LD 92, hol.11 163 and Holo3 166 (Fig. 2). COI LD matched 118 of 274 representatives, including one of 19 Apodida. Excluding three records with conflicting taxonomic identifiers gave 115 of 271.

![Target and non-target counts](figures/Fig2.png){width=174mm}

**Fig. 2** Counts at three mismatch thresholds. A, common 16S panel after excluding incomplete binding regions. B, MIDORI2 species labels outside Holothuroidea. Points show counts on a linear scale in A and a log-transformed scale in B. Labels give the original counts, including zero.

### Non-target matching

Neither SD nor SD5 matched a non-target label at up to one mismatch per primer. At two mismatches SD matched *Capitulum mitella* and *Chionopsis intapurpurea*. SD5 also matched *Tapes platyptycha* (Table 3). LD matched 39 arthropod and six chordate labels. Holo3 had 423 exact non-target matches, including 292 other echinoderms, 128 molluscs and three hemichordates. At two mismatches, Holo3 matched 34,148 non-target labels and hol.11 matched 49,352. Restricting the comparison to longer references retained this contrast (Table S2).

Removing F29 or R14 from SD5 reduced retrieval at one mismatch from 84 species to 51 or 57, respectively. Removing R83 reduced it to 83. Replacing R83 with the shorter reverse supplement retained all three target counts but raised the number of non-target labels at two mismatches from three to eight.

**Table 3.** MIDORI2 species labels matched at each threshold. Each cell gives target / non-target counts. The lrRNA database included 216 Holothuroidea and 118,998 other labels. COI included 357 and 242,622, respectively.

| Assay | Exact | ≤1 mismatch | ≤2 mismatches |
|---| ---: | ---: | ---: |
| 16S SD | 0 / 0 | 26 / 0 | 153 / 2 |
| 16S SD5 | 6 / 0 | 87 / 0 | 179 / 3 |
| 16S LD | 30 / 0 | 70 / 0 | 115 / 45 |
| hol.11 | 140 / 1 | 190 / 1,267 | 193 / 49,352 |
| Holo3 | 166 / 423 | 199 / 6,370 | 202 / 34,148 |
| COI LD | 10 / 0 | 55 / 0 | 121 / 0 |

### Reference-insert resolution

Of 490 distinct SD5 inserts, 480 carried a single species name. Nineteen of the 158 species shared at least one insert with another species. On all 1,351 accessions with unambiguous SD5 and Holo3 inserts, the Holo3 sequence lay inside the SD5 insert. The additional six bases at one end and five at the other did not split any of the 490 groups. Holo3 recovered 47 additional unambiguous records. The separate comparison of SD with Holo3 also yielded identical groups on their 1,255 shared accessions (427 groups).

Among 455 records shared by all five focal 16S assays, LD distinguished 270 insert sequences, hol.11 distinguished 244 and SD, SD5 and Holo3 each distinguished 230. Despite the greater number of distinct LD sequences, 13 of 75 species shared at least one insert with another species for each of LD, SD, SD5 and Holo3 (Table S3). Figures 3 and S5 show pairwise identities.

![Pairwise identity matrices for representative matched inserts](figures/Fig3.png){width=174mm}

**Fig. 3** Pairwise identity of primer-free 16S SD5 inserts, shown separately for each represented order. Species are ordered by family, genus and species. Solid black boxes delineate families and dashed boxes delineate genera, following McCartin et al. (2024). Families represented by at least two species and 8% of a panel are labelled. All families are labelled in panels with four or fewer species. Only unambiguous inserts are included and gap-containing sites are excluded pairwise. All panels share a 50–100% identity scale. Apodida is absent because no representative matched this assay. Other primer matrices are provided in Online Resource 3, Fig. S5.

## Discussion

Changing the primer mixture affected which species were represented even when the sequenced interval was fixed. Adding three oligonucleotides to SD more than tripled retrieval at one mismatch per primer. Yet only five species matched SD5 exactly. Holo3 recovered a broader range of sea cucumbers at every threshold and matched more non-target mitochondrial sequences. On accessions recovered by both SD5 and Holo3, the extra 11 bases of the SD5 insert provided no additional discrimination. This conclusion depends on comparing the same records across assays.

The first two positions of the SD forward primer mismatched 138 and 100 representatives, respectively (Fig. S4). When we omitted the first 5′ base of every primer and repeated the searches, the number of non-target labels at two mismatches rose from two to 237 for SD and from three to 261 for SD5. Thus the low counts depend on the full-length criterion. A fixed mismatch limit also allows a larger fraction of differences in shorter primers and gives no weight to mismatch position. Competition among oligonucleotides in SD5 could further affect experimental recovery.

LD recovered eight species missed by SD5 at two mismatches per primer, but its exact matches were confined to Holothuriida. COI LD offers a protein-coding comparison, consistent with earlier efforts to develop COI primers for echinoderms (Hoareau and Boissin 2010). Its zero non-target count applies only to the COI database and filters used here. The two marker databases differ in taxonomic composition and sequence completeness, which limits comparisons across genes.

Apodida illustrates the limits of sequence matching. Although Holo3 matched all five Apodida representatives at the most permissive threshold, only one matched exactly. Manuputty et al. (2026) reported no amplification for three tested Apodida taxa. These observations concern different samples. They caution against inferring field detection from reference coverage. The design panel also contributed to candidate selection, MIDORI2 excludes bacterial rRNA, and the relative abundance of environmental templates is unknown. Reference matches cannot predict the fraction of reads assigned to a taxon.

## Conclusions

The five-oligonucleotide SD5 pool increased the number of species matched relative to the SD pair without changing the barcode region. SD5 and Holo3 retrieved different sets of references but distinguished the same sequence groups on shared accessions. Comparisons in tissues, mock communities and environmental samples are needed to test the effects of primer composition and mismatch position on recovery.

## Data availability and declarations

Online Resources 1–3 contain the catalogue and supplementary analyses. The MiCucumber project is hosted at https://github.com/GUIBA-EX/MiCucumber. The accompanying analysis includes scripts and accession-level results (results/comparison_202612). MIDORI2 GB273 is available at https://doi.org/10.5281/zenodo.22685701.

**Ethics approval** This computational study used public sequence records and involved no new animal sampling.

**Use of generative AI** Generative AI assisted with scripting and manuscript drafting. The author is responsible for verifying the analyses, interpretation and manuscript.

## References

Byrne M, Rowe F, Uthicke S (2010) Molecular taxonomy, phylogeny and evolution in the family Stichopodidae (Aspidochirotida: Holothuroidea) based on COI and 16S mitochondrial DNA. Molecular Phylogenetics and Evolution 56:1068–1081. https://doi.org/10.1016/j.ympev.2010.04.013

CITES (2026) Appendices I, II and III. Convention on International Trade in Endangered Species of Wild Fauna and Flora. https://cites.org/eng/app/appendices.php. Accessed 14 Nov 2026

E Z, Luo P, Ren C, Cheng C, Pan W, Jiang X, Jiang F, Ma B, Yu S, Zhang X, Chen T, Hu C (2023) Applications of environmental DNA (eDNA) in monitoring the endangered status and evaluating the stock enhancement effect of tropical sea cucumber *Holothuria scabra*. Marine Biotechnology 25:778–789. https://doi.org/10.1007/s10126-023-10239-y

Ficetola GF, Coissac E, Zundel S, Riaz T, Shehzad W, Bessière J, Taberlet P, Pompanon F (2010) An in silico approach for the evaluation of DNA barcodes. BMC Genomics 11:434. https://doi.org/10.1186/1471-2164-11-434

Ficetola GF, Guerrieri A, Cantera I, Bonin A (2024) In silico assessment of 18S rDNA metabarcoding markers for the characterization of nematode communities. PLOS ONE 19:e0298905. https://doi.org/10.1371/journal.pone.0298905

Hoareau TB, Boissin E (2010) Design of phylum-specific hybrid primers for DNA barcoding: addressing the need for efficient COI amplification in the Echinodermata. Molecular Ecology Resources 10:960–967. https://doi.org/10.1111/j.1755-0998.2010.02848.x

Katoh K, Standley DM (2013) MAFFT multiple sequence alignment software version 7: improvements in performance and usability. Molecular Biology and Evolution 30:772–780. https://doi.org/10.1093/molbev/mst010

Leray M, Knowlton N, Machida RJ (2022) MIDORI2: a collection of quality controlled, preformatted, and regularly updated reference databases for taxonomic assignment of eukaryotic mitochondrial sequences. Environmental DNA 4:894–907. https://doi.org/10.1002/edn3.303

Licuanan AM, Matias AMA (2022) In silico evaluation of the taxonomic resolution and coverage of the COI region and alternative barcode markers for echinoderms. Philippine Journal of Science 151:955–968. https://doi.org/10.56899/151.03.14

Manuputty GD, Kanbe T, Araki H, Sakata MK (2026) Development and evaluation of newly designed eDNA metabarcoding primers for Holothuroidea. ARPHA Preprints e227713. https://doi.org/10.3897/arphapreprints.e227713

Martin M (2011) Cutadapt removes adapter sequences from high-throughput sequencing reads. EMBnet.journal 17:10–12. https://doi.org/10.14806/ej.17.1.200

McCartin L, Saso E, Vohsen SA, Pittoors N, Demetriades P, McFadden CS, Quattrini AM, Herrera S (2024) Nuclear eDNA metabarcoding primers for anthozoan coral biodiversity assessment. PeerJ 12:e18607. https://doi.org/10.7717/peerj.18607

Miller AK, Kerr AM, Paulay G, Reich M, Wilson NG, Carvajal JI, Rouse GW (2017) Molecular phylogeny of extant Holothuroidea (Echinodermata). Molecular Phylogenetics and Evolution 111:110–131. https://doi.org/10.1016/j.ympev.2017.02.014

Miya M, Sato Y, Fukunaga T, Sado T, Poulsen JY, Sato K, Minamoto T, Yamamoto S, Yamanaka H, Araki H, Kondoh M, Iwasaki W (2015) MiFish, a set of universal PCR primers for metabarcoding environmental DNA from fishes: detection of more than 230 subtropical marine species. Royal Society Open Science 2:150088. https://doi.org/10.1098/rsos.150088

Untergasser A, Cutcutache I, Koressaar T, Ye J, Faircloth BC, Remm M, Rozen SG (2012) Primer3—new capabilities and interfaces. Nucleic Acids Research 40:e115. https://doi.org/10.1093/nar/gks596

Uthicke S, Byrne M, Conand C (2010) Genetic barcoding of commercial Bêche-de-mer species (Echinodermata: Holothuroidea). Molecular Ecology Resources 10:634–646. https://doi.org/10.1111/j.1755-0998.2009.02826.x

Wen J, Hu C, Zhang L, Fan S (2011) Genetic identification of global commercial sea cucumber species on the basis of mitochondrial DNA sequences. Food Control 22:72–77. https://doi.org/10.1016/j.foodcont.2010.06.010

WoRMS Editorial Board (2026) World Register of Marine Species. https://www.marinespecies.org. Accessed 12 Nov and 27 Dec 2026

Xia F et al. (2024) MiCucumber, a set of universal PCR primers for metabarcoding environmental DNA from sea cucumbers. Poster P-45, 27th Annual Meeting of the Japanese Coral Reef Society, Miyazaki. Newsletter of Japanese Coral Reef Society 103:8. https://nissili.co.jp/cms/wp-content/uploads/2024/11/JCRS_NL103.pdf

Xing RR, Hu RR, Wang N, Zhang JK, Ge YQ, Chen Y (2021) Authentication of sea cucumber products using NGS-based DNA mini-barcoding. Food Control 129:108199. https://doi.org/10.1016/j.foodcont.2021.108199
