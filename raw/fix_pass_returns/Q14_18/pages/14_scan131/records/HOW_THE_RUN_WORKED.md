# How the run worked: Q14_18_14_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_18_14_131

Page: cote 14, scan 131. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:04:12 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=10
2026-12-02 12:05:32 UTC  CROP  P01 P01_c01.jpg scan_box=39,231,376,405 size=700x361
2026-12-02 12:05:32 UTC  CROP  P03 P03_c01.jpg scan_box=88,505,491,741 size=700x410 on=G02
2026-12-02 12:05:32 UTC  CROP  P04 P04_c01.jpg scan_box=636,392,1029,587 size=700x347 on=G01
2026-12-02 12:05:32 UTC  CROP  P04 P04_c02.jpg scan_box=626,551,1072,716 size=700x259
2026-12-02 12:05:33 UTC  CROP  P04 P04_c03.jpg scan_box=632,710,1057,988 size=700x458
2026-12-02 12:05:33 UTC  CROP  P05 P05_c01.jpg scan_box=314,982,478,1065 size=700x354
2026-12-02 12:05:33 UTC  CROP  P07 P07_c01.jpg scan_box=215,1196,468,1277 size=700x224
2026-12-02 12:05:33 UTC  CROP  P07 P07_c02.jpg scan_box=460,1168,686,1271 size=700x319
2026-12-02 12:05:33 UTC  CROP  P07 P07_c03.jpg scan_box=755,1156,1061,1259 size=700x236
2026-12-02 12:05:33 UTC  CROP  P08 P08_c01.jpg scan_box=371,1284,636,1370 size=700x227
2026-12-02 12:05:34 UTC  CROP  P08 P08_c02.jpg scan_box=337,1385,648,1465 size=700x180
2026-12-02 12:05:34 UTC  CROP  P09 P09_c01.jpg scan_box=144,1589,199,1644 size=700x700
2026-12-02 12:05:34 UTC  CROP  P10 P10_c01.jpg scan_box=744,1560,989,1631 size=700x203
2026-12-02 12:05:34 UTC  CROP  P10 P10_c02.jpg scan_box=331,1571,477,1642 size=700x340
2026-12-02 12:06:31 UTC  READINGS  places=14 letters=28 seen_sha256=fdecb6a2d255683ca16c2fc6a1a00477cc98680c0fd8e809ab7c9136b2c5c9fc
2026-12-02 12:08:26 UTC  CROP  P02 P02_c01.jpg scan_box=89,447,400,538 size=700x205
2026-12-02 12:08:26 UTC  CROP  P03 P03_c02.jpg scan_box=110,580,266,647 size=700x301 on=G02
2026-12-02 12:08:27 UTC  CROP  P04 P04_c04.jpg scan_box=534,559,687,662 size=700x471
2026-12-02 12:08:27 UTC  CROP  P16 P16_c01.jpg scan_box=894,808,1045,890 size=700x380 on=G02
2026-12-02 12:08:27 UTC  CROP  X01 X01_c01.jpg scan_box=332,1499,476,1559 size=700x292 on=G03
2026-12-02 12:09:55 UTC  APPLY  places=14 changed=6 page_sha256=9115324080413e4da48c68ceb6dd5d3cdb1ce01463fa07d738db36b15104421f answers_sha256=26367919ee3151a7fbcb5d600aee40f39fb2e7153448c55523c0da20b26d593d unknown_commands=0
2026-12-02 12:09:55 UTC  DONE  all conditions hold
2026-12-02 12:16:50 UTC  DONE  all conditions hold
```
