# K13 Sequence Alignment

SJSU CS/BIOL 123A final project

My partner, Kris Chaudhary, researched variation in the K13 gene and partial artemisinin resistance in *Plasmodium falciparum*, the parasite that causes malaria. I implemented the Needleman–Wunsch algorithm from scratch in Python to compare DNA sequences from end to end. We used it to examine a published K13 codon change from Kenya.

## How to run

With Python 3 installed, open a terminal in the folder containing `main.py` and run the command below. The script uses built-in Python features and includes all the input sequences.

```sh
python main.py
```

The script prints two aligned sequences and a score for each case, with the actual and expected values side by side.

## How the alignment works

1. **Dynamic programming.** Each cell in the score matrix stores the best score for aligning the first `i` characters of the first sequence with the first `j` characters of the second. The algorithm reuses those smaller answers to build up to the full alignment and avoids trying every possible alignment.
2. **Matrix initialization.** The top-left cell starts at `0` because both sequences are empty at that point. Along the first row and column, one sequence is still empty, so every character in the other sequence needs a gap. The scores go `0, -2, -4, ...` as the gap penalties add up.
3. **Scoring.** Each remaining cell takes the highest of three scores. A diagonal move pairs two characters and adds `+1` for a match or `-1` for a mismatch. An up move puts a gap in the second sequence, and a left move puts a gap in the first. Each gap adds `-2`.
4. **Traceback matrix.** I store the winning direction in a second matrix so I can recover the alignment that produced the score. If several directions tie, the code checks left first, then up, then diagonal.
5. **Traceback.** Starting at the bottom-right cell, I follow the saved directions back to the top-left, adding characters or gaps along the way. This builds both aligned sequences backward, so I reverse them before returning them with the final score.

## Testing

I used short synthetic sequences to check matches, mismatches, gaps in either sequence, and empty inputs. All seven synthetic cases produced the expected alignments and scores. A `-` marks a gap.

- All matches (`AAAA` and `AAAA`) → `AAAA` and `AAAA`, score `4`.
- All mismatches (`AAAA` and `TTTT`) → `AAAA` and `TTTT`, score `-4`.
- Shorter second sequence (`AGCT` and `AG`) → `AGCT` and `AG--`, score `-2`.
- Shorter first sequence (`AG` and `AGCT`) → `AG--` and `AGCT`, score `-2`.
- Empty second sequence (`AGCT` and `""`) → `AGCT` and `----`, score `-8`.
- Both sequences empty → both alignments empty, score `0`.
- Mixed matches and mismatches (`AGCG` and `ACGG`) → `AGCG` and `ACGG`, score `0`.

## K13 codon 533

As a control, I aligned the reference codon `GGT` against itself. It had three matches and scored `3`.

Schmedes et al. (2021) reported a `GGT` to `GGA` change at K13 codon 533 in a Kenyan sample. The script aligns `GGT` and `GGA` with two matches, one mismatch at the last base, and no gaps, for a score of `1` (`1 + 1 - 1`). Both codons encode glycine, so this is a synonymous substitution, also written `G533G`. [Appendix 1, Table 1](https://wwwnc.cdc.gov/eid/article/27/7/20-3230-app1.pdf)

The alignment shows where the sequences differ. Determining whether a mutation causes drug resistance requires biological evidence beyond the alignment.

## References

- Needleman, S. B., and Wunsch, C. D. (1970). *A general method applicable to the search for similarities in the amino acid sequence of two proteins.* [DOI 10.1016/0022-2836(70)90057-4](<https://doi.org/10.1016/0022-2836(70)90057-4>)
- Schmedes, S. E., et al. (2021). *Plasmodium falciparum kelch 13 mutations, 9 countries in Africa, 2014–2018.* Appendix 1, Table 1. [DOI 10.3201/eid2707.203230](https://doi.org/10.3201/eid2707.203230)
