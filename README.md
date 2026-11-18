# Reproducing data in "Noninvasive imaging-guided ultrasonic neurostimulation with arbitrary 2D patterns and its application for high-quality vision restoration" with a random number generator

**Summary**

- **868 of the 942 numeric cells** in six sheets of the paper's Source Data workbook equal the output of MATLAB's default random streams, to the 15 digits stored: 804 cells are `a + b*randn` after `rng(0)` and all 64 cells of Fig. 3c are `lo + width*rand` after `rng('default')`. The constants have one or two decimals (for example 55.2 + 15.3 z).
- The paper presents these sheets as the "Source Data" behind rat experiments and does not say they were simulated.
- All 560 values of Fig. 4g (seven frequency rows) are reproduced if a rule is added: take the absolute value, and add 1.5 when the result is below 2. 40 cells have a negative draw, 53 carry the +1.5.
- Different figures share stream positions (138), and two cells equal the generated value plus or minus exactly 10.
- The Dunnett p-values the paper reports for Fig. 1f (0.9828, <0.0001, 0.1516) are reproduced from the generated cells (0.9829, <0.0001, 0.1516).

## Paper

Lu G., Gong C., Sun Y., Qian X., Nair D. S. R., Li R., Zeng Y., Ji J., Zhang J., Kang H., Jiang L., Chen J., Chang C.-F., Thomas B. B., Humayun M. S., Zhou Q. "Noninvasive imaging-guided ultrasonic neurostimulation with arbitrary 2D patterns and its application for high-quality vision restoration." *Nature Communications* 2024; 15: 4481. [doi:10.1038/s41467-024-48683-6](https://doi.org/10.1038/s41467-024-48683-6) · [Europe PMC](https://europepmc.org/article/PMC/PMC11130148)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Source Data workbook (`41467_2024_48683_MOESM4_ESM.xlsx`) has one sheet per figure panel. The paper says: "All data generated in this study are provided in the Supplementary Information/Source Data file." The workbook's labels ("Extended Data Fig.") match no figure in the article text. Six sheets are transcribed here (`*.csv`, every row):

| csv | sheet | what the paper says it is |
|---|---|---|
| `fig1f.csv` | Fig 1f | "amplitudes of neuron responses", "n = 24 independent experiments from three animals", four groups |
| `fig3c.csv` | Fig. 3c | amplitude distribution of eight electrodes, "n = 8 independent experiments" |
| `fig4g.csv` | Fig. 4g | "Amplitudes of repetitive responses evoked by ultrasound at different center frequencies and frame rates. n = 8 animals" |
| `fig5e.csv` | Fig. 5e | "Mean lick rates in different stages on Day 8. n = 8 animals" |
| `ed4d.csv` | Extended Data Fig. 4d | a- and b-wave rows, Before/After stimulation; the text reports ERG "(Supplementary Fig. 17d, n = 8, s.d.)" |
| `ed4f.csv` | Extended Data Fig. 4f | GCL, INL, ONL rows (retinal layers), Unexposed/Exposed |

The Methods say "Three blind rats and three healthy rats were used in the initial validation of both light and ultrasound stimulation" and that signals were "stored for offline post-processing in MATLAB 2019b". The article's mentions of simulation concern ultrasound-field modelling, not these sheets. Category C.

## Finding

```matlab
% Lu et al. 2024 Source Data from MATLAB's default streams. Each matrix has the layout of its csv:
% X(r, c) is csv line r-1, column c-1 (0-based), the cell in Excel row r, column c (fig3c(2,2) is B2).
rng(0);         z = randn(4000, 1);    % randn stream after rng(0): draw p (0-based) is z(p+1)
rng('default'); u = rand(400, 1);      % rand stream, MT19937 seed 5489: draw p (0-based) is u(p+1)
rule = @(v) abs(v) + 1.5*(abs(v) < 2); % Fig. 4g rule: absolute value, then +1.5 when below 2
ed4d  = nan(5, 18);  ed4f  = nan(4, 19);  fig1f = nan(25, 4);   % Extended Data Fig. 4d, 4f; Fig 1f
fig3c = nan(9, 9);   fig4g = nan(7, 81);  fig5e = nan(3, 33);   % Fig. 3c, Fig. 4g, Fig. 5e
ed4d(2, 11:18) = 30.9 + 2.55*z(177:184); % Ext. Data Fig. 4d a-wave After, K2:R2; draws 176-183
ed4d(3, 2:9) = 21.4 + 1.5*z(105:112); % Ext. Data Fig. 4d b-wave Before, B3:I3; draws 104-111
ed4d(3, 12:18) = 22.62 + 3.0*z(122:128); % Ext. Data Fig. 4d b-wave After, L3:R3; draws 121-127
ed4d(4, 2:9) = 32.39 + 2.1*z(129:136); % Ext. Data Fig. 4d a-wave Before, B4:I4; draws 128-135
ed4d(4, 11:18) = 33.17 + 1.55*z(161:168); % Ext. Data Fig. 4d a-wave After, K4:R4; draws 160-167
ed4d(5, 2:9) = 21.82 + 2.0*z(137:144); % Ext. Data Fig. 4d b-wave Before, B5:I5; draws 136-143
ed4d(5, 11:18) = 22.12 + 2.05*z(169:176); % Ext. Data Fig. 4d b-wave After, K5:R5; draws 168-175
ed4f(2, 2:10) = 15.1 + 1.2*z(228:236); % Ext. Data Fig. 4f GCL Unexposed, B2:J2; draws 227-235
ed4f(2, 11:19) = 15.6 + 1.2*z(255:263); % Ext. Data Fig. 4f GCL Exposed, K2:S2; draws 254-262
ed4f(3, 2:10) = 27.4 + 3.1*z(237:245); % Ext. Data Fig. 4f INL Unexposed, B3:J3; draws 236-244
ed4f(3, 11:19) = 27.9 + 3.1*z(264:272); % Ext. Data Fig. 4f INL Exposed, K3:S3; draws 263-271
ed4f(4, 2:10) = 52.7 + 6.9*z(246:254); % Ext. Data Fig. 4f ONL Unexposed, B4:J4; draws 245-253
ed4f(4, 11:19) = 53.7 + 6.9*z(273:281); % Ext. Data Fig. 4f ONL Exposed, K4:S4; draws 272-280
fig1f(3:25, 1) = 54.7 + 15.3*z(301:323); % Fig 1f light healthy rat, A3:A25; draws 300-322
fig1f(2:25, 2) = 55.2 + 15.3*z(324:347); % Fig 1f US healthy rat, B2:B25; draws 323-346
fig1f(2:25, 3) = 7.0 + 1.3*z(396:419); % Fig 1f light blind rat, C2:C25; draws 395-418
fig1f(2:25, 4) = 46.2 + 15.3*z(372:395); % Fig 1f US blind rat, D2:D25; draws 371-394
fig3c(2:9, 2) = 0.1975 + 0.105*u(257:264); % Fig. 3c Channel 1, B2:B9; draws 256-263
fig3c(2:9, 3) = 2.5294947236220326 + 5.441010552755937*u(265:272); % Fig. 3c Channel 2, C2:C9; draws 264-271
fig3c(2:9, 4) = 11.877618497830541 + 12.744763004338886*u(273:280); % Fig. 3c Channel 3, D2:D9; draws 272-279
fig3c(2:9, 5) = 0.215 + 0.07*u(281:288); % Fig. 3c Channel 4, E2:E9; draws 280-287
fig3c(2:9, 6) = 0.68 + 0.14*u(289:296); % Fig. 3c Channel 5, F2:F9; draws 288-295
fig3c(2:9, 7) = 16.717366879724715 + 16.56526624055053*u(297:304); % Fig. 3c Channel 6, G2:G9; draws 296-303
fig3c(2:9, 8) = 2.3178070668353348 + 5.364385866329331*u(305:312); % Fig. 3c Channel 7, H2:H9; draws 304-311
fig3c(2:9, 9) = 0.18875 + 0.1225*u(313:320); % Fig. 3c Channel 8, I2:I9; draws 312-319
fig4g(1, 2:81) = rule(44.3 + 2.7*z(138:217)); % Fig. 4g 1 Hz, B1:CC1; draws 137-216
fig4g(2, 2:33) = rule(32.3 + 4.1*z(218:249)); % Fig. 4g 3 Hz, B2:AG2; draws 217-248
fig4g(2, 34:81) = rule(39.3 + 3.9*z(250:297)); % Fig. 4g 3 Hz, AH2:CC2; draws 249-296
fig4g(3, 2:33) = rule(21.3 + 5.2*z(298:329)); % Fig. 4g 5 Hz, B3:AG3; draws 297-328
fig4g(3, 34:81) = rule(40.1 + 3.9*z(330:377)); % Fig. 4g 5 Hz, AH3:CC3; draws 329-376
fig4g(4, 2:33) = rule(3.4 + 5.2*z(1610:1641)); % Fig. 4g 10 Hz, B4:AG4; draws 1609-1640
fig4g(4, 34:49) = rule(25.1 + 2.2*z(1642:1657)); % Fig. 4g 10 Hz, AH4:AW4; draws 1641-1656
fig4g(4, 50:81) = rule(37.1 + 3.9*z(1658:1689)); % Fig. 4g 10 Hz, AX4:CC4; draws 1657-1688
fig4g(5, 2:49) = rule(3.4 + 5.2*z(1690:1737)); % Fig. 4g 13 Hz, B5:AW5; draws 1689-1736
fig4g(5, 50:65) = rule(21.1 + 2.8*z(1738:1753)); % Fig. 4g 13 Hz, AX5:BM5; draws 1737-1752
fig4g(5, 66:81) = rule(34.1 + 5.9*z(1754:1769)); % Fig. 4g 13 Hz, BN5:CC5; draws 1753-1768
fig4g(6, 2:49) = rule(3.1 + 2.9*z(1770:1817)); % Fig. 4g 15 Hz, B6:AW6; draws 1769-1816
fig4g(6, 50:65) = rule(12.1 + 4.2*z(1818:1833)); % Fig. 4g 15 Hz, AX6:BM6; draws 1817-1832
fig4g(6, 66:81) = rule(19.9 + 2.9*z(1834:1849)); % Fig. 4g 15 Hz, BN6:CC6; draws 1833-1848
fig4g(7, 2:49) = rule(3.4 + 2.2*z(1930:1977)); % Fig. 4g 18 Hz, B7:AW7; draws 1929-1976
fig4g(7, 50:81) = rule(2.7 + 5.2*z(1978:2009)); % Fig. 4g 18 Hz, AX7:CC7; draws 1977-2008
fig5e(2, 10:33) = 0.57 + 0.2*z(3285:3308); % Fig. 5e Baseline, J2:AG2; draws 3284-3307
fig5e(3, 2:17) = 0.57 + 0.2*z(3309:3324); % Fig. 5e Anticipatory lick, B3:Q3; draws 3308-3323
ed4d(3, 11) = 22.62 + 3.0*z(121) - 10; % Ext. Data Fig. 4d b-wave After, K3:K3: draw 120 -10
fig1f(2, 1) = 54.7 + 15.3*z(300) + 10; % Fig 1f light healthy rat, A2:A2: draw 299 +10
format long; disp(fig3c(2:9, 2:9))   % Fig. 3c: repeats 1-8 (rows) by Channels 1-8 (columns)
```

- **Ranges.** Each randn block is a mean plus an SD times a draw, for example 44.3 ± 2.7 (Fig. 4g, 1 Hz) or 0.57 ± 0.2 (Fig. 5e). Fig. 4g rows are cut into blocks of 16 to 80 cells with different constants. `blocks.csv` lists all 43 blocks.
- **Stream positions.** The blocks follow each other in the stream: Fig. 4g rows 1, 3 and 5 Hz are draws 137-376 in order; 10, 13 and 15 Hz are 1609-1848; 18 Hz is 1929-2008; Fig. 1f is 299-322, 323-346, 371-394 and 395-418; Fig. 5e is 3284-3323.
- **Derived columns.** None; the Fig. 4g rule uses the unrounded draw. The paper does not say the values are simulated or random.

Run `python replay.py` (NumPy). It ends:

```
868 of 868 cells reproduced
```

Per sheet: Extended Data Fig. 4d 55 (+1 cell shifted by -10), 4f 54, Fig 1f 95 (+1 shifted by +10), Fig. 3c 64, Fig. 4g 560, Fig. 5e 40.

## Published vs generated values

Fig. 3c, Repeat 1 (all 868 cells are in `compare.csv`):

<table>
<tr><th rowspan="2">Channel</th><th colspan="2">Repeat 1</th></tr>
<tr><th>published</th><th>generated</th></tr>
<tr><td>Channel 1</td><td>0.268809231790904</td><td>0.268809231790904</td></tr>
<tr><td>Channel 2</td><td>3.0665892734736</td><td>3.0665892734736</td></tr>
<tr><td>Channel 3</td><td>18.1757482032192</td><td>18.1757482032192</td></tr>
<tr><td>Channel 4</td><td>0.217137866241325</td><td>0.217137866241325</td></tr>
<tr><td>Channel 5</td><td>0.792768519434156</td><td>0.792768519434156</td></tr>
<tr><td>Channel 6</td><td>32.9294724055055</td><td>32.9294724055055</td></tr>
<tr><td>Channel 7</td><td>5.11613810892366</td><td>5.11613810892366</td></tr>
<tr><td>Channel 8</td><td>0.307939382958573</td><td>0.307939382958573</td></tr>
</table>

Fig 1f, first two rows. Row 1 of "light healthy rat" is the generated value plus exactly 10:

<table>
<tr><th rowspan="2">row</th><th colspan="2">light healthy rat</th><th colspan="2">US healthy rat</th><th colspan="2">light blind rat</th><th colspan="2">US blind rat</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>29.2150113083575</td><td>19.2150113083575</td><td>50.7344903509703</td><td>50.7344903509703</td><td>6.72713346572773</td><td>6.72713346572773</td><td>49.140388346523</td><td>49.140388346523</td></tr>
<tr><td>2</td><td>55.9229857675661</td><td>55.9229857675661</td><td>59.8178238954934</td><td>59.8178238954934</td><td>4.79147669057561</td><td>4.79147669057561</td><td>33.6189128727603</td><td>33.6189128727603</td></tr>
</table>

Fig. 4g, row 15 Hz, cells that show the rule (first block, `3.1 + 2.9 z`):

<table>
<tr><th>cell (15 Hz)</th><th>stream position</th><th>3.1 + 2.9 z</th><th>published</th><th>generated</th></tr>
<tr><td>M6</td><td>1780</td><td>-0.5375</td><td>2.0375</td><td>2.0375</td></tr>
<tr><td>N6</td><td>1781</td><td>-0.3011</td><td>1.8011</td><td>1.8011</td></tr>
<tr><td>O6</td><td>1782</td><td>-1.1382</td><td>2.6382</td><td>2.6382</td></tr>
<tr><td>U6</td><td>1788</td><td>-2.8962</td><td>2.8962</td><td>2.8962</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Coverage.** Of 942 numeric cells, 868 reproduce, 2 are shifted by 10 and 72 do not. In Fig. 4g, 417 of 560 cells match a plain affine window; the rest need the absolute-value rule.
2. **Shared positions.** 138 of 666 used randn positions belong to two blocks: Fig. 4g (1 Hz) shares 31 with Extended Data Fig. 4d, Fig. 4g (3 Hz) shares 54 with Extended Data Fig. 4f, Fig. 4g (5 Hz) shares 53 with Fig 1f.
3. **Shift by 10.** Extended Data Fig. 4d, b-wave After, K3 (21.3440240921881) is the generated value minus 10.000000000000; Fig 1f, light healthy rat, row 1 (29.2150113083575) is the generated value plus 10.000000000000.
4. **Fig. 3c.** Each channel is uniform on an interval centred on 0.25, 5.25, 18.25, 0.25, 0.75, 25, 5 and 0.25. For channels 1, 4, 5 and 8 the half-width is 21%, 14%, 9.33% and 24.5% of the centre; for 2, 3, 6 and 7 it is 51.82%, 34.92%, 33.13% and 53.64%, fitted from the eight values (residual below 5e-14).
5. **The paper's statistics.** Fig 1f group means are 53.5, 52.4, 6.9 and 46.3. Dunnett against light healthy rats gives 0.9829, <0.0001 and 0.1516; the caption has 0.9828, <0.0001 and 0.1516. The reported p-values are consistent with an analysis of these numbers.
6. **Fig. 5e.** The matched cells are Baseline of Control_Blind, Normal and Blind (24) and Anticipatory lick of Control_Normal and Control_Blind (16). The Normal and Blind Anticipatory lick values (about 3) are not matched and equal the last row of Fig. 5d. Dunnett versus Control_Normal gives p = 0.0002 (Normal, Water lick) and <0.0001 (Normal and Blind, Anticipatory lick); the caption's "p = 0.002, 0.0018" matches no row.
7. **Other sheets.** `search_windows.py` (output in `screen/window_search.txt`) finds no affine image of the first 4000 randn or 16000 rand draws in Fig. 5b Day 1, 7 and 8, Fig. 5d, or Supplementary Fig. 11e.

## Not explained

- **Extended Data Fig. 4d (16 cells).** a-wave Before, B2:I2 (13 decimals), is not an affine image of any window in the first 4000 randn or 16000 rand draws. J2 (31.1793153277724) is H2 minus exactly 1. The ninth cell of each group (J3:J5, S2:S5) has one decimal and was not found in the stream. The a-wave After group K2:R2 does reproduce.
- **Fig. 5e (56 cells).** Baseline of Control_Normal (B2:I2), Anticipatory lick of Normal and Blind (R3:AG3) and all Water lick cells (B4:AG4) are not reproduced; several are repeating decimals (for example 2.56922222222222).
- **Stream gaps.** Draws 112-119, 419-1608, 1849-1928 and 2009-3283 are not used by any sheet; a Fig. 1f-sized run of 24 draws (347-370) is used only by Fig. 4g.
- **Why.** A placeholder table, an undisclosed simulation or undisclosed processing would each fit; nothing here decides, and the ±10 shifts and the abs-plus-1.5 rule need an explanation.

## Open checks

- No earlier version (dissertation, preprint) was found by a web search; not checked in a repository.
- The authors' code (github.com/gengxilu/UltrasoundRP) and the Figshare sample data were not downloaded or compared.
- The published figures were not compared with these values.
- `replay.m` was run in GNU Octave (with the exported randn stream), not in MATLAB itself.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- `rand` after `rng(0)` or `rng('default')` is MT19937 seeded with 5489 (NumPy `RandomState(5489).random_sample`). MATLAB's `randn` ziggurat is undocumented, so `matlab_randn_seed0.txt` holds the first 4000 values of `rng(0); randn(4000,1)` from MATLAB R2026b. `replay.py` also rebuilds them from the MT19937 words (256 layers, two words per draw) and agrees to 5e-15; 804 of 804 `randn` cells also match that rebuild at 1e-12 relative.
- A cell is reproduced within half the last of 15 stored digits; `compare.csv` has the unrounded generated values.
- The generated kit section below cannot replay the MATLAB `randn` blocks (it counts only the 64 Fig. 3c cells); `replay.py` covers them, and its positions are `randn` draws.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4d], row 'a-wave' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 176–183 | — of 8 |
| F1B2 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4d], row 'b-wave' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 136–143 | — of 8 |
| F1B3 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4d], row 'b-wave' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 168–175 | — of 8 |
| F1B4 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4d], row 'b-wave' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 104–111 | — of 8 |
| F1B5 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4d], row 'a-wave' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 128–135 | — of 8 |
| F2B1 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4f], row 'GCL' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 227–235 | — of 9 |
| F2B2 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4f], row 'GCL' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 254–262 | — of 9 |
| F2B3 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4f], row 'INL' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 236–244 | — of 9 |
| F2B4 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4f], row 'INL' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 263–271 | — of 9 |
| F2B5 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4f], row 'ONL' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 245–253 | — of 9 |
| F2B6 | 41467_2024_48683_MOESM4_ESM.xlsx [Extended Data Fig. 4f], row 'ONL' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 272–280 | — of 9 |
| F3B1 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig 1f], column 'US healthy rat' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 323–346 | — of 24 |
| F3B2 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig 1f], column 'light blind rat' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 395–418 | — of 24 |
| F3B3 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig 1f], column 'US blind rat' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 371–394 | — of 24 |
| F3B4 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig 1f], column 'light healthy rat' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 300–322 | — of 23 |
| F4B1 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 3c], column 'Channel 1' | `np.random.seed(5489)`, then `0.1975 + 0.105 * np.random.random_sample(264)` | `rng('default')`, then `0.1975 + 0.105 * rand(264, 1)` | 256–263 | 8 of 8 |
| F4B2 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 3c], column 'Channel 2' | `np.random.seed(5489)`, then `2.5294947236 + 5.4410105528 * np.random.random_sample(272)` | `rng('default')`, then `2.5294947236 + 5.4410105528 * rand(272, 1)` | 264–271 | 8 of 8 |
| F4B3 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 3c], column 'Channel 3' | `np.random.seed(5489)`, then `11.8776185 + 12.744763 * np.random.random_sample(280)` | `rng('default')`, then `11.8776185 + 12.744763 * rand(280, 1)` | 272–279 | 8 of 8 |
| F4B4 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 3c], column 'Channel 4' | `np.random.seed(5489)`, then `0.215 + 0.07 * np.random.random_sample(288)` | `rng('default')`, then `0.215 + 0.07 * rand(288, 1)` | 280–287 | 8 of 8 |
| F4B5 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 3c], column 'Channel 5' | `np.random.seed(5489)`, then `0.68 + 0.14 * np.random.random_sample(296)` | `rng('default')`, then `0.68 + 0.14 * rand(296, 1)` | 288–295 | 8 of 8 |
| F4B6 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 3c], column 'Channel 6' | `np.random.seed(5489)`, then `16.71736688 + 16.56526624 * np.random.random_sample(304)` | `rng('default')`, then `16.71736688 + 16.56526624 * rand(304, 1)` | 296–303 | 8 of 8 |
| F4B7 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 3c], column 'Channel 7' | `np.random.seed(5489)`, then `2.317807067 + 5.364385866 * np.random.random_sample(312)` | `rng('default')`, then `2.317807067 + 5.364385866 * rand(312, 1)` | 304–311 | 8 of 8 |
| F4B8 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 3c], column 'Channel 8' | `np.random.seed(5489)`, then `0.18875 + 0.1225 * np.random.random_sample(320)` | `rng('default')`, then `0.18875 + 0.1225 * rand(320, 1)` | 312–319 | 8 of 8 |
| F5B1 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '1 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 137–216 | — of 80 |
| F5B2 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '3 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 249–296 | — of 48 |
| F5B3 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '5 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 329–376 | — of 48 |
| F5B4 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '3 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 217–248 | — of 32 |
| F5B5 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '5 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 297–328 | — of 32 |
| F5B6 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '10 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1657–1688 | — of 32 |
| F5B7 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '10 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1641–1656 | — of 16 |
| F5B8 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '13 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1737–1752 | — of 16 |
| F5B9 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '13 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1753–1768 | — of 16 |
| F5B10 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '15 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1833–1848 | — of 16 |
| F5B11 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '15 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1769–1779 | — of 11 |
| F5B12 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '15 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1817–1825 | — of 9 |
| F5B13 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 4g], row '18 Hz' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1961–1968 | — of 8 |
| F6B1 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 5e], row 'Baseline' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3284–3307 | — of 24 |
| F6B2 | 41467_2024_48683_MOESM4_ESM.xlsx [Fig. 5e], row 'Anticipatory lick' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 3308–3323 | — of 16 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `fig1f.csv`, `fig3c.csv`, `fig4g.csv`, `fig5e.csv`, `ed4d.csv`, `ed4f.csv`, `fig5d.csv` | the published sheets, transcribed (`fig5d.csv` is used only in `checks.py`) |
| `matlab_randn_seed0.txt` | first 4000 values of `rng(0); randn(4000,1)` from MATLAB R2026b |
| `replay.py` | regenerates every claimed cell with NumPy, writes `compare.csv` and `blocks.csv`, exits non-zero on a mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | the consistency checks above (run `replay.py` first) |
| `search_windows.py`, `screen/window_search.txt` | window search over every sheet (needs `sources/`) |
| `compare.csv`, `blocks.csv` | published, generated and diff for each cell; the 43 blocks with their constants |
| `requirements.txt`, `.gitignore` | `sources/` (not committed): the workbook and article XML from the PMC Open Access bucket |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by the National Institutes of Health (NIH) under grant R01EY032229, R01EY028662, R01EY030126 (Q.Z.). Unrestricted Grant to the Department of Ophthalmology from Research to Prevent Blindness, New York, NY (M.S.H). Research reported in this publication was also supported by the National Eye Institute of the National Institutes of Health under Award Number P30EY029220 (M.S.H). The content is solely the responsibility of the authors and does not necessarily represent the official views of the National Institutes of Health. G. Lu disclosed the support for publication of this work from the Alfred E. Mann Innovation in Engineering Doctoral Fellowship. Parts of Figs. 2–5 and Supplementary Fig. 4 were created with BioRender.com."
