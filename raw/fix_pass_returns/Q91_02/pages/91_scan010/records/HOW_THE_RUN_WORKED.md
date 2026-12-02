# How the run worked: Q91_02_91_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_02_91_010

Page: cote 91, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:03 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=26
2026-12-02 11:31:10 UTC  CROP  P02 P02_c01.jpg scan_box=837,79,1036,127 size=700x169
2026-12-02 11:31:10 UTC  CROP  P03 P03_c01.jpg scan_box=390,147,493,231 size=700x571
2026-12-02 11:31:11 UTC  CROP  P04 P04_c01.jpg scan_box=1006,130,1276,165 size=700x91
2026-12-02 11:31:11 UTC  CROP  P07 P07_c01.jpg scan_box=852,271,918,332 size=700x647
2026-12-02 11:31:11 UTC  CROP  P08 P08_c01.jpg scan_box=1464,275,1587,324 size=700x279
2026-12-02 11:31:11 UTC  CROP  P09 P09_c01.jpg scan_box=956,302,1293,371 size=700x143
2026-12-02 11:31:11 UTC  CROP  P12 P12_c01.jpg scan_box=299,562,488,636 size=700x274
2026-12-02 11:31:11 UTC  CROP  P13 P13_c01.jpg scan_box=1303,566,1666,677 size=700x214
2026-12-02 11:31:12 UTC  CROP  P15 P15_c01.jpg scan_box=1144,898,1381,973 size=700x222
2026-12-02 11:31:12 UTC  CROP  P17 P17_c01.jpg scan_box=1163,1012,1357,1079 size=700x242
2026-12-02 11:31:12 UTC  CROP  P18 P18_c01.jpg scan_box=680,1195,794,1254 size=700x362
2026-12-02 11:31:12 UTC  CROP  P19 P19_c01.jpg scan_box=311,1289,913,1384 size=700x110
2026-12-02 11:31:12 UTC  CROP  P21 P21_c01.jpg scan_box=999,1369,1244,1467 size=700x280
2026-12-02 11:31:12 UTC  CROP  P22 P22_c01.jpg scan_box=970,1483,1232,1559 size=700x203
2026-12-02 11:31:13 UTC  CROP  P23 P23_c01.jpg scan_box=468,1832,566,1881 size=700x350
2026-12-02 11:31:13 UTC  CROP  P25 P25_c01.jpg scan_box=1131,1943,1313,2013 size=700x269
2026-12-02 11:31:13 UTC  CROP  P26 P26_c01.jpg scan_box=998,2027,1271,2112 size=700x218
2026-12-02 11:32:16 UTC  CROP  P26 P26_c02.jpg scan_box=564,2046,727,2116 size=700x301
2026-12-02 11:33:06 UTC  READINGS  places=17 letters=34 seen_sha256=a5bdd923157386c16192e41bb993adad32a372a3c36aee25af1041a8ad281f70
2026-12-02 11:43:39 UTC  APPLY  places=17 changed=8 page_sha256=d8c9cb1a82e7fbe4b92ace741ee0d385a14b7f22f2bace65cb815711ae33da52 answers_sha256=02caa84ec49ccb3a11488cd02f6404172bddc66029f4fff5006d66b22ee6cb00 unknown_commands=0
2026-12-02 11:43:39 UTC  DONE  all conditions hold
2026-12-02 13:08:45 UTC  DONE  all conditions hold
```
