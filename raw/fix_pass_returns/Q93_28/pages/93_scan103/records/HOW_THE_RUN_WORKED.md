# How the run worked: Q93_28_93_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_28_93_103

Page: cote 93, scan 103. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 1 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 3 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:20 UTC  PLACES  places=20 pictures=8 his=0 placed_by_map=27
2026-12-02 12:00:13 UTC  CROP  P01 P01_c01.jpg scan_box=197,37,638,142 size=700x167 on=page.jpg
2026-12-02 12:00:13 UTC  CROP  P02 P02_c01.jpg scan_box=589,145,1199,204 size=700x68
2026-12-02 12:00:14 UTC  CROP  P03 P03_c01.jpg scan_box=363,196,874,262 size=700x90
2026-12-02 12:00:14 UTC  CROP  P03 P03_c02.jpg scan_box=812,182,1521,403 size=700x218 on=page.jpg
2026-12-02 12:00:14 UTC  CROP  P03 P03_c03.jpg scan_box=358,320,823,428 size=700x163
2026-12-02 12:00:14 UTC  CROP  P06 P06_c01.jpg scan_box=1130,505,1422,591 size=700x206
2026-12-02 12:00:15 UTC  CROP  P08 P08_c01.jpg scan_box=460,626,910,700 size=700x115
2026-12-02 12:00:15 UTC  CROP  P10 P10_c01.jpg scan_box=692,756,1169,834 size=700x114
2026-12-02 12:00:15 UTC  CROP  P11 P11_c01.jpg scan_box=737,897,1304,976 size=700x98
2026-12-02 12:00:15 UTC  CROP  P12 P12_c01.jpg scan_box=649,1024,1036,1140 size=700x210
2026-12-02 12:00:15 UTC  CROP  P12 P12_c02.jpg scan_box=961,969,1444,1040 size=700x103
2026-12-02 12:00:16 UTC  CROP  P13 P13_c01.jpg scan_box=311,1131,904,1189 size=700x68
2026-12-02 12:00:16 UTC  CROP  P15 P15_c01.jpg scan_box=1173,1126,1294,1176 size=700x289
2026-12-02 12:00:16 UTC  CROP  P16 P16_c01.jpg scan_box=314,1176,966,1289 size=700x121
2026-12-02 12:00:16 UTC  CROP  P16 P16_c02.jpg scan_box=554,1253,857,1386 size=700x307
2026-12-02 12:00:17 UTC  CROP  P17 P17_c01.jpg scan_box=810,1426,1378,1611 size=700x228
2026-12-02 12:00:17 UTC  CROP  P17 P17_c02.jpg scan_box=858,1618,1347,1722 size=700x149
2026-12-02 12:00:17 UTC  CROP  P18 P18_c01.jpg scan_box=515,1759,1007,1861 size=700x145
2026-12-02 12:00:17 UTC  CROP  P26 P26_c01.jpg scan_box=649,2170,947,2217 size=700x110
2026-12-02 12:00:17 UTC  CROP  P28 P28_c01.jpg scan_box=996,1254,1441,1443 size=700x297 on=G04
2026-12-02 12:00:18 UTC  CROP  P29 P29_c01.jpg scan_box=1038,1727,1527,1896 size=700x242 on=G07
2026-12-02 12:00:18 UTC  CROP  P30 P30_c01.jpg scan_box=68,1807,469,1999 size=700x335 on=G08
2026-12-02 12:01:37 UTC  CROP  P13 P13_c02.jpg scan_box=167,1092,787,1219 size=700x143 on=page.jpg
2026-12-02 12:01:37 UTC  CROP  P28 P28_c02.jpg scan_box=954,1289,1510,1551 size=700x330 on=page.jpg
2026-12-02 12:02:26 UTC  READINGS  places=20 letters=40 seen_sha256=1b0fc8079596dd2acecf6c322a38a5a96c697d8ef0769547e10f8dbb18354bc2
2026-12-02 12:04:42 UTC  CROP  P23 P23_c01.jpg scan_box=860,2056,1056,2112 size=700x200 on=G08
2026-12-02 12:06:13 UTC  CROP  X01 X01_c01.jpg scan_box=689,1130,886,1182 size=700x185 on=G04
2026-12-02 12:07:48 UTC  APPLY  places=20 changed=17 page_sha256=2e84c3010f21b1b327c333c705153d45ad0653b234ffe2eefa1aa89e93e561f5 answers_sha256=44b3a17571ec57a4c51a339d47349628b33a08d5a6a5073e16dec76dd1f15a42 unknown_commands=0
2026-12-02 12:07:48 UTC  DONE-NOT-YET  2 missing
2026-12-02 12:08:16 UTC  CROP  X02 X02_c01.jpg scan_box=298,1403,622,1469 size=700x143 on=G06
2026-12-02 12:08:17 UTC  CROP-REFUSED  P21 used=27 cap=24
2026-12-02 12:10:06 UTC  CROP  P20 P20_c01.jpg scan_box=1057,1909,1407,1983 size=700x148 on=G08
2026-12-02 12:10:50 UTC  APPLY  places=20 changed=17 page_sha256=2e84c3010f21b1b327c333c705153d45ad0653b234ffe2eefa1aa89e93e561f5 answers_sha256=d6933bedd4a669715aa61c7a08fb67b9a6d63f3d1c037f695a66df970f22410e unknown_commands=0
2026-12-02 12:10:50 UTC  DONE  all conditions hold
2026-12-02 12:17:24 UTC  DONE  all conditions hold
2026-12-02 12:19:22 UTC  DONE  all conditions hold
```
