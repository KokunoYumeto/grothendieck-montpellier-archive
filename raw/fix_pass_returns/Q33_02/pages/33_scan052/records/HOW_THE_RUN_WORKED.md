# How the run worked: Q33_02_33_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_02_33_052

Page: cote 33, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G05 x0.95)).

## The log

```
2026-12-02 11:42:03 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=28
2026-12-02 11:49:27 UTC  CROP  P01 P01_c01.jpg scan_box=276,83,473,155 size=700x256
2026-12-02 11:49:27 UTC  CROP  P02 P02_c01.jpg scan_box=1103,82,1301,130 size=700x170
2026-12-02 11:49:27 UTC  CROP  P03 P03_c01.jpg scan_box=392,140,532,204 size=700x320
2026-12-02 11:49:28 UTC  CROP  P04 P04_c01.jpg scan_box=782,125,929,182 size=700x271
2026-12-02 11:49:28 UTC  CROP  P05 P05_c01.jpg scan_box=1186,116,1509,197 size=700x176
2026-12-02 11:49:28 UTC  CROP  P05 P05_c02.jpg scan_box=1502,134,1714,230 size=700x317
2026-12-02 11:49:28 UTC  CROP  P06 P06_c01.jpg scan_box=1141,181,1556,239 size=700x98
2026-12-02 11:49:28 UTC  CROP  P07 P07_c01.jpg scan_box=280,283,354,358 size=691x700
2026-12-02 11:49:28 UTC  CROP  P08 P08_c01.jpg scan_box=1219,277,1286,361 size=558x700
2026-12-02 11:49:29 UTC  CROP  P11 P11_c01.jpg scan_box=1044,500,1252,573 size=700x246
2026-12-02 11:49:29 UTC  CROP  P12 P12_c01.jpg scan_box=337,579,534,649 size=700x249
2026-12-02 11:49:29 UTC  CROP  P13 P13_c01.jpg scan_box=279,649,488,724 size=700x251
2026-12-02 11:49:29 UTC  CROP  P15 P15_c01.jpg scan_box=1164,648,1303,733 size=700x428
2026-12-02 11:49:29 UTC  CROP  P16 P16_c01.jpg scan_box=1107,705,1181,769 size=700x605
2026-12-02 11:49:29 UTC  CROP  P18 P18_c01.jpg scan_box=1100,811,1233,884 size=700x384
2026-12-02 11:49:29 UTC  CROP  P19 P19_c01.jpg scan_box=1024,1010,1151,1087 size=700x424
2026-12-02 11:49:30 UTC  CROP  P20 P20_c01.jpg scan_box=1080,1160,1274,1213 size=700x191
2026-12-02 11:49:30 UTC  CROP  P21 P21_c01.jpg scan_box=838,1228,1500,1324 size=700x102
2026-12-02 11:49:30 UTC  CROP  P22 P22_c01.jpg scan_box=628,1375,898,1453 size=700x202
2026-12-02 11:49:30 UTC  CROP  P23 P23_c01.jpg scan_box=822,1516,1167,1637 size=700x246
2026-12-02 11:49:30 UTC  CROP  P24 P24_c01.jpg scan_box=361,1647,447,1709 size=700x505
2026-12-02 11:49:30 UTC  CROP  P25 P25_c01.jpg scan_box=571,1721,764,1843 size=700x442
2026-12-02 11:49:30 UTC  CROP  P25 P25_c02.jpg scan_box=771,1717,891,1813 size=700x560
2026-12-02 11:49:31 UTC  CROP  P25 P25_c03.jpg scan_box=979,1718,1203,1837 size=700x372
2026-12-02 11:49:31 UTC  CROP  P26 P26_c01.jpg scan_box=620,1843,1201,1914 size=700x86
2026-12-02 11:49:31 UTC  CROP  P27 P27_c01.jpg scan_box=1262,1822,1402,1885 size=700x315
2026-12-02 11:52:12 UTC  CROP  P21 P21_c02.jpg scan_box=839,1231,1157,1325 size=700x207
2026-12-02 11:52:12 UTC  CROP  X01 X01_c01.jpg scan_box=710,801,992,917 size=700x288 on=G02
2026-12-02 11:52:12 UTC  CROP  P05 P05_c03.jpg scan_box=1592,148,1652,225 size=545x700
2026-12-02 11:53:15 UTC  READINGS  places=24 letters=47 seen_sha256=b674809db3f829fda94f0985769ccd318c3922e15386e9b0ce622756fb0b10d1
2026-12-02 11:59:14 UTC  APPLY  places=24 changed=19 page_sha256=1b0cfc587c9bc40cc10038221221fb9a79077ac20929f83add41295b8349fbf1 answers_sha256=13e80c3ba716f9f7454ad2fe3bf10670df96ac0cbdd207572bf100e26ed59456 unknown_commands=0
2026-12-02 11:59:14 UTC  DONE  all conditions hold
2026-12-02 12:03:54 UTC  APPLY  places=24 changed=19 page_sha256=1b0cfc587c9bc40cc10038221221fb9a79077ac20929f83add41295b8349fbf1 answers_sha256=13e80c3ba716f9f7454ad2fe3bf10670df96ac0cbdd207572bf100e26ed59456 unknown_commands=0
2026-12-02 12:03:54 UTC  DONE  all conditions hold
2026-12-02 12:08:45 UTC  DONE  all conditions hold
```
