# How the run worked: Q150s_01_150_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150s_01_150_004

Page: cote 150, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 14 |
| open | 17 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 13 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: P01 (none (G01 x0.78)), P58 (none (G03 x0.94)).

## The log

```
2026-12-02 15:46:27 UTC  PLACES  places=33 pictures=3 his=0 placed_by_map=60
2026-12-02 15:47:33 UTC  CROP  P02 P02_c01.jpg scan_box=491,30,916,129 size=700x163 on=G01
2026-12-02 15:47:33 UTC  CROP  P03 P03_c01.jpg scan_box=376,121,732,187 size=700x130 on=G01
2026-12-02 15:47:33 UTC  CROP  P03 P03_c02.jpg scan_box=742,121,1085,192 size=700x145 on=G01
2026-12-02 15:47:33 UTC  CROP  P10 P10_c01.jpg scan_box=168,555,234,631 size=608x700 on=G02
2026-12-02 15:47:33 UTC  CROP  P11 P11_c01.jpg scan_box=198,621,1114,682 size=700x47 on=G02
2026-12-02 15:47:34 UTC  CROP  P12 P12_c01.jpg scan_box=206,689,496,817 size=700x309 on=G02
2026-12-02 15:47:34 UTC  CROP  P16 P16_c01.jpg scan_box=182,967,723,1060 size=700x120 on=G02
2026-12-02 15:47:34 UTC  CROP  P18 P18_c01.jpg scan_box=272,1059,893,1121 size=700x70 on=G02
2026-12-02 15:47:34 UTC  CROP  P26 P26_c01.jpg scan_box=707,1690,1134,1769 size=700x130 on=G03
2026-12-02 15:47:34 UTC  CROP  P29 P29_c01.jpg scan_box=1596,87,1982,164 size=700x140 on=G01
2026-12-02 15:47:35 UTC  CROP  P30 P30_c01.jpg scan_box=1412,219,1789,286 size=700x124 on=G01
2026-12-02 15:47:35 UTC  CROP  P32 P32_c01.jpg scan_box=1739,274,2292,338 size=700x81 on=G01
2026-12-02 15:47:35 UTC  CROP  P36 P36_c01.jpg scan_box=1376,447,1866,537 size=700x129 on=G01
2026-12-02 15:47:35 UTC  CROP  P36 P36_c02.jpg scan_box=1858,445,2177,533 size=700x193 on=G01
2026-12-02 15:47:35 UTC  CROP  P37 P37_c01.jpg scan_box=1675,698,2108,779 size=700x131 on=G02
2026-12-02 15:47:36 UTC  CROP  P40 P40_c01.jpg scan_box=1510,828,2001,951 size=700x175 on=G02
2026-12-02 15:47:36 UTC  CROP  P41 P41_c01.jpg scan_box=1918,833,2445,944 size=700x147 on=G02
2026-12-02 15:48:19 UTC  CROP  P11 P11_c02.jpg scan_box=621,618,1112,680 size=700x88 on=G02
2026-12-02 15:48:20 UTC  CROP  P29 P29_c02.jpg scan_box=1990,114,2458,179 size=700x97 on=G01
2026-12-02 15:48:20 UTC  CROP  P39 P39_c01.jpg scan_box=1720,835,1931,899 size=700x212 on=G02
2026-12-02 15:48:20 UTC  CROP  P40 P40_c02.jpg scan_box=1380,878,1869,961 size=700x119 on=G02
2026-12-02 15:48:20 UTC  CROP  P41 P41_c02.jpg scan_box=1687,897,2228,991 size=700x122 on=G02
2026-12-02 15:48:20 UTC  CROP  P46 P46_c01.jpg scan_box=1885,1187,2115,1274 size=700x265 on=G02
2026-12-02 15:48:21 UTC  CROP  P47 P47_c01.jpg scan_box=2055,1187,2263,1272 size=700x286 on=G02
2026-12-02 15:48:21 UTC  CROP  P48 P48_c01.jpg scan_box=1484,1264,1699,1357 size=700x303 on=G02
2026-12-02 15:48:21 UTC  CROP  P49 P49_c01.jpg scan_box=1649,1267,1850,1343 size=700x265 on=G02
2026-12-02 15:48:21 UTC  CROP  P51 P51_c01.jpg scan_box=2001,1380,2499,1513 size=700x187 on=G02
2026-12-02 15:48:21 UTC  CROP  P54 P54_c01.jpg scan_box=1797,1604,2090,1658 size=700x129 on=G03
2026-12-02 15:48:21 UTC  CROP  P57 P57_c01.jpg scan_box=1913,1805,2072,1858 size=700x233 on=G03
2026-12-02 15:48:22 UTC  CROP  P59 P59_c01.jpg scan_box=2175,1857,2410,1905 size=700x143 on=G03
2026-12-02 15:48:22 UTC  CROP  P60 P60_c01.jpg scan_box=2360,1856,2523,1907 size=700x219 on=G03
2026-12-02 15:48:22 UTC  CROP  P61 P61_c01.jpg scan_box=2146,23,2515,101 size=700x148 on=G01
2026-12-02 15:48:22 UTC  CROP  P62 P62_c01.jpg scan_box=36,649,182,772 size=700x590 on=G02
2026-12-02 15:48:23 UTC  CROP  P64 P64_c01.jpg scan_box=24,1279,251,1376 size=700x299 on=G02
2026-12-02 15:48:23 UTC  CROP  P65 P65_c01.jpg scan_box=1248,1392,1440,1767 size=358x700 on=G02
2026-12-02 15:48:23 UTC  CROP  P67 P67_c01.jpg scan_box=1378,1382,1678,1541 size=700x371 on=G02
2026-12-02 15:48:54 UTC  CROP  P02 P02_c02.jpg scan_box=887,58,1288,143 size=700x148 on=G01
2026-12-02 15:48:55 UTC  CROP  P51 P51_c02.jpg scan_box=1447,1434,1968,1560 size=700x169 on=G02
2026-12-02 15:50:20 UTC  READINGS  places=33 letters=35 seen_sha256=58bc782892085b3f41d8bacbfe13364173f8e277abd6cadac2f6992d253ee3c0
2026-12-02 15:51:13 UTC  CROP  P19 P19_c01.jpg scan_box=621,1128,1055,1208 size=700x129 on=G02
2026-12-02 15:55:50 UTC  APPLY  places=33 changed=28 page_sha256=0f0deb2969e6bc202d85f2ffc5567578f2deb2c7cb5da1435fb806e71909a668 answers_sha256=87934311cf441200b79a7d53866d65b4492c65cdbdb2f464eee7bb8ee8b84a96 unknown_commands=0
2026-12-02 15:55:50 UTC  DONE  all conditions hold
2026-12-02 16:21:15 UTC  APPLY  places=33 changed=27 page_sha256=0d853893c93020ecf7e3f97e39517524fd0584add593d4b8d20a4f45f2991df5 answers_sha256=b7997130a0f54fe510199552df788e426c94533c5421ae924df613a4722751f5 unknown_commands=0
2026-12-02 16:21:15 UTC  DONE  all conditions hold
2026-12-02 16:30:33 UTC  DONE  all conditions hold
2026-12-02 16:33:29 UTC  DONE  all conditions hold
```
