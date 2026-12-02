# How the run worked: Q23_02_23_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_02_23_025

Page: cote 23, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:30 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 12:23:17 UTC  CROP  P01 P01_c01.jpg scan_box=899,56,985,149 size=647x700
2026-12-02 12:23:17 UTC  CROP  P03 P03_c01.jpg scan_box=1339,178,1635,282 size=700x246
2026-12-02 12:23:17 UTC  CROP  P03 P03_c02.jpg scan_box=237,228,351,333 size=700x645
2026-12-02 12:23:17 UTC  CROP  P04 P04_c01.jpg scan_box=542,357,774,449 size=700x278
2026-12-02 12:23:17 UTC  CROP  P04 P04_c02.jpg scan_box=1202,379,1534,469 size=700x190
2026-12-02 12:23:17 UTC  CROP  P05 P05_c01.jpg scan_box=475,624,1027,753 size=700x164
2026-12-02 12:23:18 UTC  CROP  P05 P05_c02.jpg scan_box=1035,646,1502,757 size=700x166
2026-12-02 12:23:18 UTC  CROP  P06 P06_c01.jpg scan_box=416,753,735,836 size=700x182
2026-12-02 12:23:18 UTC  CROP  P08 P08_c01.jpg scan_box=1298,729,1414,848 size=682x700
2026-12-02 12:23:18 UTC  CROP  P09 P09_c01.jpg scan_box=1374,753,1573,848 size=700x334
2026-12-02 12:23:18 UTC  CROP  P10 P10_c01.jpg scan_box=295,850,635,932 size=700x169
2026-12-02 12:23:19 UTC  CROP  P11 P11_c01.jpg scan_box=460,974,931,1087 size=700x168 on=G03
2026-12-02 12:23:19 UTC  CROP  P11 P11_c02.jpg scan_box=988,973,1585,1083 size=700x129 on=G03
2026-12-02 12:23:19 UTC  CROP  P12 P12_c01.jpg scan_box=435,1154,596,1229 size=700x326
2026-12-02 12:23:19 UTC  CROP  P13 P13_c01.jpg scan_box=1358,1168,1536,1232 size=700x252
2026-12-02 12:23:19 UTC  CROP  P14 P14_c01.jpg scan_box=515,1362,791,1472 size=700x279
2026-12-02 12:23:19 UTC  CROP  P14 P14_c02.jpg scan_box=795,1357,1126,1470 size=700x239
2026-12-02 12:23:20 UTC  CROP  P15 P15_c01.jpg scan_box=758,1493,848,1554 size=700x474
2026-12-02 12:23:20 UTC  CROP  P16 P16_c01.jpg scan_box=1129,1483,1379,1556 size=700x204
2026-12-02 12:23:20 UTC  CROP  P16 P16_c02.jpg scan_box=349,1586,675,1665 size=700x170
2026-12-02 12:23:20 UTC  CROP  P19 P19_c01.jpg scan_box=375,1905,791,1981 size=700x128
2026-12-02 12:23:21 UTC  CROP  P20 P20_c01.jpg scan_box=395,2070,615,2135 size=700x207
2026-12-02 12:23:21 UTC  CROP  P22 P22_c01.jpg scan_box=19,339,415,808 size=591x700
2026-12-02 12:23:21 UTC  CROP  P23 P23_c01.jpg scan_box=34,1330,179,1514 size=552x700
2026-12-02 12:25:41 UTC  READINGS  places=19 letters=38 seen_sha256=02c96f33d3db58c71a72eac7852882da88605b0814f523b2021c78eeb42a94bc
2026-12-02 12:28:39 UTC  CROP  P07 P07_c01.jpg scan_box=942,741,1275,859 size=700x248
2026-12-02 12:31:08 UTC  APPLY  places=19 changed=11 page_sha256=38ddb40a75f9586013348b27f6ffeaebc5b6e0edce049c8a873f0ccfa50b306a answers_sha256=7ca03852ce745a7d6fa9e78e812853edb4a1eb1e91b6e4705e3a3b80d872bdd0 unknown_commands=0
2026-12-02 12:31:08 UTC  DONE  all conditions hold
2026-12-02 13:08:48 UTC  DONE  all conditions hold
```
