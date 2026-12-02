# How the run worked: Q91_14_91_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_14_91_106

Page: cote 91, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 09:41:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:58:03 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=30
2026-12-02 09:23:04 UTC  CROP  P01 P01_c01.jpg scan_box=1169,116,1256,170 size=700x434
2026-12-02 09:23:04 UTC  CROP  P02 P02_c01.jpg scan_box=836,179,1433,266 size=700x102
2026-12-02 09:23:04 UTC  CROP  P03 P03_c01.jpg scan_box=591,222,727,304 size=700x422
2026-12-02 09:23:05 UTC  CROP  P06 P06_c01.jpg scan_box=1197,667,1293,736 size=700x503
2026-12-02 09:23:05 UTC  CROP  P08 P08_c01.jpg scan_box=997,786,1217,857 size=700x226
2026-12-02 09:23:05 UTC  CROP  P09 P09_c01.jpg scan_box=978,869,1247,932 size=700x164
2026-12-02 09:23:05 UTC  CROP  P10 P10_c01.jpg scan_box=1309,928,1472,1004 size=700x326
2026-12-02 09:23:05 UTC  CROP  P11 P11_c01.jpg scan_box=593,1026,701,1089 size=700x408
2026-12-02 09:23:05 UTC  CROP  P12 P12_c01.jpg scan_box=777,991,1115,1054 size=700x130
2026-12-02 09:23:06 UTC  CROP  P12 P12_c02.jpg scan_box=1089,984,1567,1049 size=700x95
2026-12-02 09:23:06 UTC  CROP  P14 P14_c01.jpg scan_box=847,1188,1488,1327 size=700x152
2026-12-02 09:23:06 UTC  CROP  P17 P17_c01.jpg scan_box=402,1459,589,1542 size=700x311
2026-12-02 09:23:06 UTC  CROP  P18 P18_c01.jpg scan_box=965,1436,1204,1512 size=700x223
2026-12-02 09:23:06 UTC  CROP  P18 P18_c02.jpg scan_box=1299,1390,1608,1489 size=700x224
2026-12-02 09:23:06 UTC  CROP  P21 P21_c01.jpg scan_box=1179,1674,1324,1759 size=700x410
2026-12-02 09:23:07 UTC  CROP  P22 P22_c01.jpg scan_box=383,1830,527,1909 size=700x384
2026-12-02 09:23:07 UTC  CROP  P22 P22_c02.jpg scan_box=1274,1798,1597,1871 size=700x158
2026-12-02 09:23:07 UTC  CROP  P23 P23_c01.jpg scan_box=548,1899,770,1982 size=700x262
2026-12-02 09:23:07 UTC  CROP  P30 P30_c01.jpg scan_box=1040,2062,1181,2142 size=700x397
2026-12-02 09:23:07 UTC  CROP  P31 P31_c01.jpg scan_box=83,251,278,567 size=432x700 on=page.jpg
2026-12-02 09:23:07 UTC  CROP  P32 P32_c01.jpg scan_box=15,974,373,1511 size=467x700 on=page.jpg
2026-12-02 09:24:24 UTC  READINGS  places=19 letters=37 seen_sha256=28387a735bb3a38d2ba6adeffb2dfa38bfddce5db5c4750ef00932eb7766e3cc
2026-12-02 09:25:45 UTC  CROP  P09 P09_c02.jpg scan_box=1267,863,1482,931 size=700x221
2026-12-02 09:25:45 UTC  CROP  X01 X01_c01.jpg scan_box=1049,2077,1181,2140 size=700x334 on=G05
2026-12-02 09:25:45 UTC  CROP  X02 X02_c01.jpg scan_box=869,1740,1077,1818 size=700x262 on=G05
2026-12-02 09:27:56 UTC  APPLY  places=19 changed=13 page_sha256=dcbc7e5040eb8ac9859e9ab198afe12379b8d0c6958bd1b5e4f03bf93156eb58 answers_sha256=dc1172c2e481d5933df361c49010564f9d0df14ef9b390fab2a2c348a08fcb17 unknown_commands=0
2026-12-02 09:27:56 UTC  DONE  all conditions hold
2026-12-02 09:40:43 UTC  APPLY  places=19 changed=13 page_sha256=dcbc7e5040eb8ac9859e9ab198afe12379b8d0c6958bd1b5e4f03bf93156eb58 answers_sha256=a2a3642eb9f653dab3da0fc7baca8b887a584530ebad527cef30d6c9e58bb05f unknown_commands=0
2026-12-02 09:40:43 UTC  DONE  all conditions hold
2026-12-02 09:41:54 UTC  DONE  all conditions hold
```
