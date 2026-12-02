# How the run worked: Q161x4_05_161-4_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_05_161-4_029

Page: cote 161-4, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:32:03 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=27
2026-12-02 09:34:32 UTC  CROP  P03 P03_c01.jpg scan_box=1405,17,1711,134 size=700x268
2026-12-02 09:34:32 UTC  CROP  P04 P04_c01.jpg scan_box=404,137,479,192 size=700x513
2026-12-02 09:34:33 UTC  CROP  P06 P06_c01.jpg scan_box=1126,151,1268,203 size=700x256
2026-12-02 09:34:33 UTC  CROP  P08 P08_c01.jpg scan_box=1497,156,1654,220 size=700x285
2026-12-02 09:34:33 UTC  CROP  P11 P11_c01.jpg scan_box=244,222,544,276 size=700x126
2026-12-02 09:34:33 UTC  CROP  P12 P12_c01.jpg scan_box=1478,235,1678,295 size=700x210
2026-12-02 09:34:33 UTC  CROP  P15 P15_c01.jpg scan_box=394,555,516,616 size=700x350
2026-12-02 09:34:33 UTC  CROP  P16 P16_c01.jpg scan_box=1272,562,1519,655 size=700x264
2026-12-02 09:34:33 UTC  CROP  P16 P16_c02.jpg scan_box=643,559,1184,688 size=700x167
2026-12-02 09:34:34 UTC  CROP  P18 P18_c01.jpg scan_box=789,895,920,966 size=700x379
2026-12-02 09:34:34 UTC  CROP  P19 P19_c01.jpg scan_box=1183,907,1451,970 size=700x165
2026-12-02 09:34:34 UTC  CROP  P22 P22_c01.jpg scan_box=212,1819,307,1893 size=700x545
2026-12-02 09:34:34 UTC  CROP  P24 P24_c01.jpg scan_box=299,2045,372,2106 size=700x585
2026-12-02 09:34:34 UTC  CROP  P25 P25_c01.jpg scan_box=1059,2014,1160,2107 size=700x645
2026-12-02 09:34:34 UTC  CROP  P26 P26_c01.jpg scan_box=1298,1985,1493,2098 size=700x406
2026-12-02 09:34:34 UTC  CROP  P27 P27_c01.jpg scan_box=486,2129,836,2209 size=700x160
2026-12-02 09:34:35 UTC  CROP  P28 P28_c01.jpg scan_box=7,188,239,593 size=401x700 on=page.jpg
2026-12-02 09:36:05 UTC  CROP  P24 P24_c02.jpg scan_box=383,2018,579,2101 size=700x296
2026-12-02 09:36:05 UTC  CROP  P19 P19_c02.jpg scan_box=1081,894,1448,969 size=700x143
2026-12-02 09:37:29 UTC  CROP  P28 P28_c02.jpg scan_box=18,153,197,346 size=649x700 on=G01
2026-12-02 09:38:05 UTC  READINGS  places=19 letters=38 seen_sha256=2d063cb82fbcdfbf79a0de52a4f0687c9b0cf8844b7efacb498228cf3fffc934
2026-12-02 09:39:48 UTC  CROP  X01 X01_c01.jpg scan_box=200,1036,789,1480 size=700x528 on=page.jpg
2026-12-02 09:39:48 UTC  CROP  X02 X02_c01.jpg scan_box=773,1032,1260,1480 size=700x644 on=page.jpg
2026-12-02 09:39:49 UTC  CROP  X03 X03_c01.jpg scan_box=1252,1177,1700,1480 size=700x473 on=page.jpg
2026-12-02 09:42:46 UTC  APPLY  places=19 changed=7 page_sha256=377726d11de81ba22635c4309a7236b5299e415bd8c2648c631da632ae4034de answers_sha256=d438b222de93b85b33e1f07d7dc8573f8043b32c771bef86f84be2bbb178b6e2 unknown_commands=1
2026-12-02 09:42:46 UTC  DONE  all conditions hold
2026-12-02 09:48:25 UTC  APPLY  places=19 changed=7 page_sha256=377726d11de81ba22635c4309a7236b5299e415bd8c2648c631da632ae4034de answers_sha256=61d7db066eeae093f0339034bdb47551fc2a4b3841b801bd4efbd58102979cdb unknown_commands=1
2026-12-02 09:48:25 UTC  DONE  all conditions hold
2026-12-02 09:51:08 UTC  DONE  all conditions hold
```
