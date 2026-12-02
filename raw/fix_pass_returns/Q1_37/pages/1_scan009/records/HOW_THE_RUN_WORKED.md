# How the run worked: Q1_37_1_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_37_1_009

Page: cote 1, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:27 UTC  PLACES  places=23 pictures=6 his=1 placed_by_map=40
2026-12-02 08:31:26 UTC  CROP  P02 P02_c01.jpg scan_box=415,126,649,194 size=700x203
2026-12-02 08:31:26 UTC  CROP  P03 P03_c01.jpg scan_box=717,116,1083,231 size=700x220
2026-12-02 08:31:27 UTC  CROP  P04 P04_c01.jpg scan_box=704,220,966,304 size=700x224
2026-12-02 08:31:27 UTC  CROP  P05 P05_c01.jpg scan_box=1204,206,1655,320 size=700x177
2026-12-02 08:31:27 UTC  CROP  P06 P06_c01.jpg scan_box=533,270,1225,386 size=700x117
2026-12-02 08:31:27 UTC  CROP  P07 P07_c01.jpg scan_box=459,429,652,509 size=700x290
2026-12-02 08:31:27 UTC  CROP  P08 P08_c01.jpg scan_box=284,505,1098,596 size=700x78
2026-12-02 08:31:27 UTC  CROP  P13 P13_c01.jpg scan_box=181,860,960,927 size=700x60
2026-12-02 08:31:28 UTC  CROP  P13 P13_c02.jpg scan_box=860,914,1057,999 size=700x302
2026-12-02 08:31:28 UTC  CROP  P15 P15_c01.jpg scan_box=744,998,870,1078 size=700x444
2026-12-02 08:31:28 UTC  CROP  P16 P16_c01.jpg scan_box=1140,971,1728,1063 size=700x110
2026-12-02 08:31:28 UTC  CROP  P17 P17_c01.jpg scan_box=545,1082,988,1216 size=700x212
2026-12-02 08:31:28 UTC  CROP  P18 P18_c01.jpg scan_box=394,1222,467,1325 size=496x700
2026-12-02 08:31:28 UTC  CROP  P20 P20_c01.jpg scan_box=915,1218,1540,1300 size=700x92
2026-12-02 08:31:28 UTC  CROP  P21 P21_c01.jpg scan_box=529,1321,701,1430 size=700x444
2026-12-02 08:31:29 UTC  CROP  P22 P22_c01.jpg scan_box=979,1310,1176,1391 size=700x288
2026-12-02 08:31:29 UTC  CROP  P27 P27_c01.jpg scan_box=1126,1515,1468,1583 size=700x139
2026-12-02 08:31:29 UTC  CROP  P31 P31_c01.jpg scan_box=703,1921,985,2005 size=700x209
2026-12-02 08:31:29 UTC  CROP  P34 P34_c01.jpg scan_box=598,2091,811,2161 size=700x230
2026-12-02 08:31:29 UTC  CROP  P36 P36_c01.jpg scan_box=687,2232,982,2332 size=700x237
2026-12-02 08:31:29 UTC  CROP  X01 X01_c01.jpg scan_box=880,1784,1024,1879 size=700x462 on=G05
2026-12-02 08:32:22 UTC  CROP  P13 P13_c03.jpg scan_box=470,868,586,925 size=700x344
2026-12-02 08:32:22 UTC  CROP  P13 P13_c04.jpg scan_box=902,833,1153,922 size=700x248
2026-12-02 08:32:22 UTC  CROP  P18 P18_c02.jpg scan_box=298,1222,464,1318 size=700x405
2026-12-02 08:32:23 UTC  CROP  P03 P03_c02.jpg scan_box=261,206,499,303 size=700x285
2026-12-02 08:32:23 UTC  CROP  P04 P04_c02.jpg scan_box=700,219,1133,302 size=700x134
2026-12-02 08:32:23 UTC  CROP  P36 P36_c02.jpg scan_box=1053,2253,1658,2316 size=700x73
2026-12-02 08:33:19 UTC  READINGS  places=23 letters=46 seen_sha256=e3eb0a017548fe6b86ac1abd89249a84c1bad18f68c05b3daa077233d2049814
2026-12-02 08:35:33 UTC  CROP  X02 X02_c01.jpg scan_box=1230,428,1717,513 size=700x122 on=G01
2026-12-02 08:35:33 UTC  CROP  P36 P36_c03.jpg scan_box=486,2250,617,2308 size=700x310 on=G06
2026-12-02 08:37:35 UTC  APPLY  places=23 changed=7 page_sha256=51edd1c0459fab9570c10453838537777f6fd6a503b6047ede16e03d34bfefde answers_sha256=c8d5ada3c5edf8302ae6930a1f6bbee7a7bf0000a8ad68b0b7731ae7b7b37af3 unknown_commands=0
2026-12-02 08:37:35 UTC  DONE  all conditions hold
2026-12-02 09:13:43 UTC  DONE  all conditions hold
```
