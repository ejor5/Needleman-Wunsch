# K13 Sequence Alignment

For our SJSU CS/BIOL 123A final project, my partner Kris Chaudhary studied how variation in the K13 gene relates to partial artemisinin resistance in *Plasmodium falciparum*, the parasite that causes malaria. I implemented the Needleman–Wunsch algorithm from scratch in Python to align two DNA sequences from end to end.

## How to run

From the folder containing `main.py`, run the following command with Python 3. The script includes all input sequences and uses no external packages.

```sh
python main.py
```

The script displays the actual and expected alignments side by side and checks each score against the expected value.

## How the alignment works

The algorithm uses dynamic programming. Each cell in the score matrix holds the best score for aligning a prefix of each sequence. Reusing those scores lets me build up to the full alignment without trying every possible arrangement. The first row and column start at `0` and decrease by `2` per step because aligning a sequence with an empty one requires a gap for every base.

For each remaining cell, I compare three possible moves and keep the highest score. A diagonal move aligns two bases and adds `+1` for a match or `-1` for a mismatch. An upward move adds a gap to the second sequence, and a leftward move adds a gap to the first. Each gap adds `-2` to the score.

I record the direction that produced each score in a separate traceback matrix. Starting at the bottom-right cell, I follow those directions back to the top-left cell, collecting bases and gaps from the end of each sequence. I reverse the two strings to get the final alignment.

## Testing

I used seven synthetic cases to test matches, mismatches, gaps in either sequence, and empty inputs. Each case produced the expected alignment and score. A `-` represents a gap and `""` represents an empty sequence.

- `AAAA` / `AAAA` aligned without gaps (score `4`).
- `AAAA` / `TTTT` aligned without gaps (score `-4`).
- `AGCT` / `AG` aligned as `AGCT` / `AG--` (score `-2`).
- `AG` / `AGCT` aligned as `AG--` / `AGCT` (score `-2`).
- `AGCT` / `""` aligned as `AGCT` / `----` (score `-8`).
- `""` / `""` produced an empty alignment (score `0`).
- `AGCG` / `ACGG` aligned without gaps (score `0`).

## K13 codon 533

As a control, I aligned the reference codon `GGT` with itself and got a score of `3`. I then compared `GGT` with `GGA`, the K13 codon 533 variant Schmedes et al. (2021) reported in a Kenyan sample. The alignment scored `1`, with two matches, one mismatch, and no gaps. Both codons encode glycine, so this is a synonymous substitution (`G533G`). [Appendix 1, Table 1](https://wwwnc.cdc.gov/eid/article/27/7/20-3230-app1.pdf)

The alignment identifies the nucleotide substitution. Determining whether a mutation causes drug resistance requires additional biological evidence.

## References

- Needleman and Wunsch (1970). [DOI 10.1016/0022-2836(70)90057-4](<https://doi.org/10.1016/0022-2836(70)90057-4>)
- Schmedes et al. (2021), Appendix 1, Table 1. [DOI 10.3201/eid2707.203230](https://doi.org/10.3201/eid2707.203230)
