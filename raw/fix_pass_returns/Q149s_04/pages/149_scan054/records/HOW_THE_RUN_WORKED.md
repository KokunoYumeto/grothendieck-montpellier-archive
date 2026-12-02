# How the run worked: Q149s_04_149_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_04_149_054

Page: cote 149, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:25 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=20
2026-12-02 15:41:33 UTC  CROP  P01 P01_c01.jpg scan_box=398,38,555,175 size=700x611
2026-12-02 15:41:34 UTC  CROP  P02 P02_c01.jpg scan_box=1503,66,1660,166 size=700x446
2026-12-02 15:41:34 UTC  CROP  P03 P03_c01.jpg scan_box=434,265,894,430 size=700x251
2026-12-02 15:41:34 UTC  CROP  P05 P05_c01.jpg scan_box=1194,712,1306,774 size=700x388
2026-12-02 15:41:34 UTC  CROP  P06 P06_c01.jpg scan_box=1561,686,1659,780 size=700x671
2026-12-02 15:41:34 UTC  CROP  P07 P07_c01.jpg scan_box=442,840,532,921 size=700x630
2026-12-02 15:41:35 UTC  CROP  P10 P10_c01.jpg scan_box=399,1058,838,1145 size=700x139
2026-12-02 15:41:35 UTC  CROP  P11 P11_c01.jpg scan_box=298,1146,468,1191 size=700x185
2026-12-02 15:41:35 UTC  CROP  P12 P12_c01.jpg scan_box=308,1483,653,1611 size=700x260
2026-12-02 15:41:35 UTC  CROP  P14 P14_c01.jpg scan_box=639,1638,819,1692 size=700x210
2026-12-02 15:41:35 UTC  CROP  P16 P16_c01.jpg scan_box=1488,1755,1658,1887 size=700x544
2026-12-02 15:41:36 UTC  CROP  P17 P17_c01.jpg scan_box=593,1944,877,2035 size=700x224
2026-12-02 15:41:36 UTC  CROP  P18 P18_c01.jpg scan_box=1117,2212,1291,2299 size=700x350
2026-12-02 15:41:36 UTC  CROP  P20 P20_c01.jpg scan_box=386,2304,821,2347 size=700x69
2026-12-02 15:41:36 UTC  CROP  P22 P22_c01.jpg scan_box=19,1426,327,1821 size=546x700
2026-12-02 15:42:55 UTC  CROP  P22 P22_c02.jpg scan_box=180,1402,408,1712 size=515x700 on=M01
2026-12-02 15:42:56 UTC  CROP  P20 P20_c02.jpg scan_box=1496,2226,1649,2347 size=700x554 on=G06
2026-12-02 15:44:04 UTC  READINGS  places=16 letters=19 seen_sha256=6a8f2727d23cd98df2de236056881ff39d3f88881a45a8c6641a1862ad07f57a
2026-12-02 15:45:24 UTC  CROP  P02 P02_c02.jpg scan_box=1111,69,1460,162 size=700x187 on=G01
2026-12-02 15:45:24 UTC  CROP  P03 P03_c02.jpg scan_box=885,258,1181,353 size=700x225 on=G01
2026-12-02 15:48:05 UTC  APPLY  places=16 changed=6 page_sha256=3c346843aa85e4f3269c1e889de76e1f1f1207df0f30adbc95d7bd1e38723281 answers_sha256=c5e30bc310b60236cd6c4adb9916d7de36285d81aa729c6454953c136d19265d unknown_commands=0
2026-12-02 15:48:05 UTC  DONE  all conditions hold
```
