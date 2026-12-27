# MiCucumber reference comparison, 27 December 2026

This working revision extends the [November manuscript](https://github.com/GUIBA-EX/MiCucumber/tree/83d9449/publications/submission). [SD](../../sequences/SD.fasta) denotes the original 16S pair. [SD5](../../sequences/SD5.fasta) combines the same two primers with F29, R14 and R83. The 29 baseline pairs and three original lineage supplements retain their sequence identifiers. The old three-oligonucleotide formulation, SD plus the Dendrochirotida reverse primer, is called Legacy trio in the sensitivity table. The published v1.8 files and earlier result tables retain their historical terminology. Holo3 and hol.11 are external comparators. No laboratory validation of MiCucumber is reported.

## SD and SD5

SD and SD5 have the same inner boundaries. On AB525437.1 the forward site is 954–977 and the reverse site starts at 1156. It ends at 1178, 1179 or 1182 for R14, R0 or R83. The common-panel calculation uses the widest footprint. We score every allowed forward and reverse combination and take the union by accession at each threshold. At one mismatch per primer, SD5 matched 60 additional species relative to SD, with no losses. At two mismatches it added 28 species and one non-target label.

[Component checks](sd_sensitivity.csv) repeat the search on the full 174-species panel, the 169-species design subset without Apodida, and the non-target database. The 169-species subset and the 166-species common panel answer different questions. The latter includes all five Apodida but omits eight incomplete hol.11 records. The `omit_5prime_base` rows trim one base from the 5′ end of each oligonucleotide, scoring both the test and its SD baseline under this change. These comparisons assess the dependence on scoring rules. They cannot estimate actual amplification.

SD5 was selected in an exploratory search at fixed inner coordinates. It prioritised exact and one-mismatch retrieval, retained matches of the earlier three-oligonucleotide control and screened for additional non-target matches. Several formulations tied on target counts. The scripts below re-evaluate the selected sequences and their components. They do not repeat the entire candidate search. The design set, additional accessions and MIDORI2 screen informed selection and therefore do not provide independent validation.

## Reading the results

- [Full and common panels](by_order.csv) and [binary calls per accession](membership.csv) support Table 2, Fig. 2, Table S1 and Fig. S6. The 16S full panel has 174 species. The common set contains 166 with evaluable sites for all pairs. For COI the full set contains 274 representatives. The two markers are never pooled. The e0, e1 and e2 columns denote maximum mismatches per oligonucleotide. Equality at the final three bases is not imposed.
- [External 16S retrieval](external_31.csv) counts all 31 additional accessions, including short records. [Individual calls](external_membership.csv) can be joined to the [source panel](../external_panel/panel.csv) on accession. Their accession numbers differ from those in the representative panel. Species may recur and the records were consulted during selection. [Overlap](overlap.csv) records unions and differences between separate searches.
- [MIDORI2 counts](midori_summary.csv) use the published GB273 [input hashes](../specificity/manifest.json). Use [SD and SD5](sd_midori_hits.csv), [Holo3](holo3_midori_hits.csv) and [original calls](../specificity/midori_hits.csv) for LD, COI LD and hol.11 only. Exclude the historical 16S SD rows from that last file. [Non-target phyla](nontarget_phyla.csv) count labels, not sample reads. [Length sensitivity](midori_1200.csv) requires a reference sequence of at least 1,200 bp. Length cannot guarantee site availability.
- [Resolution](resolution.csv) counts distinct primer-free inserts carrying a single label. [Species sharing](species_sharing.csv) counts names involved in at least one shared sequence. [Record exclusions](insert_flow.csv), [collisions](collisions.csv) and [Holo3 inserts](holo3_inserts.csv) allow inspection. Use the [current SD and SD5 inserts](sd_inserts.csv), [LD, COI LD and hol.11 inserts](../resolution/target_inserts.csv) and [ordinary S inserts](../visualization/16S_S/target_inserts.csv).
- [SD and Holo3](sd_holo3_shared.csv) share 1,255 accessions and [427 identical groups](sd_holo3_partition.csv). [SD5 and Holo3](sd5_holo3_shared.csv) share 1,351 accessions and [490 identical groups](sd5_holo3_partition.csv). The [five-assay intersection](shared_inserts_panel.csv) has 455 records. [Group membership](partition_overlap.csv) is evaluated separately on this smaller set. No inference of sequence provenance is made.
- [COI accepted names](../complementarity/coi_worms_panel.csv) retain the original 274 accessions. The genus was updated for five rows and family for two of them using [six accepted records](worms_accepted.json) from [WoRMS](https://www.marinespecies.org/rest/AphiaRecordsByAphiaIDs?aphiaids%5B%5D=241991&aphiaids%5B%5D=530032&aphiaids%5B%5D=529433&aphiaids%5B%5D=1495289&aphiaids%5B%5D=1805101&aphiaids%5B%5D=1474372) on 27 December 2026. The status field describes the original query result. See [changes](taxonomy_changes.csv), [non-unique names](coi_name_conflicts.csv) and [sensitivity results](coi_sensitivity.csv). The alternate panel drops the three records with competing identifiers. It does not adjudicate specimen identity.
- Holo3 follows Manuputty et al. (2026), [Table 3](https://doi.org/10.3897/arphapreprints.e227713). The comparison here uses the MiCucumber panel and settings. The 827-record set in the Holo3 preprint has different inclusion criteria. hol.11 follows Licuanan and Matias (2022), [Table 1](https://doi.org/10.56899/151.03.14). The [2024 meeting programme](https://nissili.co.jp/cms/wp-content/uploads/2024/11/JCRS_NL103.pdf#page=8) establishes the earlier project presentation, without identifying individual primer sequences.

## Reproduction

Run from the repository root. The scripts were checked with Python 3.12, Biopython 1.87, Cutadapt 5.0, MAFFT 7.526 and primer3-py 2.4.0. CUTADAPT and MAFFT can point to separate executables. MAFFT 7.526 produced the SD, SD5, hol.11 and Holo3 alignments. The other matrices retain the original MAFFT 7.525 alignments. The plot scripts require Matplotlib, NumPy and Pillow. Use a working copy because recomputing results replaces the corresponding tables.

```sh
python3 scripts/check_review.py
python3 scripts/check_december.py
python3 scripts/review/compare.py panels
python3 scripts/review/insert_audit.py
python3 scripts/review/fetch_midori.py
python3 scripts/review/compare.py background
python3 scripts/review/length_check.py
python3 scripts/review/sd_sensitivity.py
python3 scripts/review/thermo.py
python3 scripts/render_submission_figures.py
python3 scripts/check_december.py
```

Only the fetch step requires network access. It can be skipped if both verified GB273 files are already in work/review/midori. The panel step searches the frozen inputs and cross-checks the original insert tables. The background step verifies both hashes, searches both markers, checks the unchanged assay counts and recomputes SD, SD5 and Holo3. The length check independently verifies exact 16S hits using nucleotide-pattern matching. The thermal calculation writes work/review/oligo_tm.csv for comparison with [Table 1 values](../complementarity/oligo_tm.csv). Figure 2 is generated by plot_comparison.py within the main renderer. See [the manuscript page](../../publications/README.md) for document formats and archive checks.
