"""Long-reference sensitivity and independent check of exact 16S matches."""
from compare import *
from collections import Counter

# The assignment of species and sequences follows the same frozen selection rule.
fasta,md=midori('16S')
hits=current_midori_hits()
a16=[*SD_ASSAYS,'16S LD','hol.11','Holo3']
selected=defaultdict(set)
breakdown=Counter((r['assay'],r['mismatches'],r['phylum'].rsplit('_',1)[0]) for r in hits if r['target']=='False')
write('nontarget_phyla.csv',[dict(assay=a,mismatches=e,phylum=p,labels=n) for (a,e,p),n in sorted(breakdown.items())])


for r in hits:
    if r['assay'] in a16:selected[r['assay'],int(r['mismatches'])].add(r['species'])
patterns={}
for a in a16:
    _,ff,rr=assays[a]
    patterns[a]=[]
    for f in ff:
        for r in rr:
            def expand(s):
                from Bio.Data.IUPACData import ambiguous_dna_values
                return ''.join(b if b in 'ACGT' else '['+ambiguous_dna_values[b]+']' for b in s)
            patterns[a].append(re.compile(expand(f)+'[ACGTNRYKMSWBDHV]{%d,%d}'%(max(50,150-len(f)-len(r)),500-len(f)-len(r))+expand(str(Seq(r).reverse_complement()))))
check=defaultdict(set)
long=set();targets=set()
with fasta.open() as fp:
    for key,seq in SimpleFastaParser(fp):
        sp=md[key]['species']
        if md[key]['target']:targets.add(sp)
        if len(seq)>=1200:long.add(sp)
        rc=str(Seq(seq).reverse_complement())
        for a,patterns_a in patterns.items():
            if any(p.search(seq) or p.search(rc) for p in patterns_a):check[a].add(sp)
res=[]
for a in a16:
    assert check[a]==selected[a,0],(a,len(check[a]^selected[a,0]))
    for e in range(3):
        kept=selected[a,e]&long
        res.append(dict(assay=a,mismatches=e,target=len(kept&targets),nontarget=len(kept-targets),
                        target_denominator=len(long&targets),other_denominator=len(long-targets)))
write('midori_1200.csv',res)
print('Independent exact-match check passed for all five 16S assays.')
