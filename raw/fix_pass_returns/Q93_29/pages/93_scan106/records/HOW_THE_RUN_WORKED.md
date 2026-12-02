# How the run worked: Q93_29_93_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_29_93_106

Page: cote 93, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:29 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=22
2026-12-02 08:54:50 UTC  CROP  P01 P01_c01.jpg scan_box=1259,7,1392,114 size=700x563 on=page.jpg
2026-12-02 08:54:50 UTC  CROP  P02 P02_c01.jpg scan_box=550,32,770,128 size=700x305
2026-12-02 08:54:50 UTC  CROP  P02 P02_c02.jpg scan_box=834,34,996,126 size=700x398
2026-12-02 08:54:50 UTC  CROP  P03 P03_c01.jpg scan_box=329,116,379,171 size=636x700
2026-12-02 08:54:50 UTC  CROP  P04 P04_c01.jpg scan_box=220,167,469,260 size=700x261
2026-12-02 08:54:50 UTC  CROP  P05 P05_c01.jpg scan_box=221,285,677,378 size=700x143
2026-12-02 08:54:51 UTC  CROP  P07 P07_c01.jpg scan_box=792,636,952,753 size=700x512 on=G02
2026-12-02 08:54:51 UTC  CROP  P08 P08_c01.jpg scan_box=930,704,1028,776 size=700x514 on=G02
2026-12-02 08:54:51 UTC  CROP  P09 P09_c01.jpg scan_box=1065,706,1389,836 size=700x281 on=G02
2026-12-02 08:54:51 UTC  CROP  P10 P10_c01.jpg scan_box=523,797,752,865 size=700x208 on=G02
2026-12-02 08:54:51 UTC  CROP  P11 P11_c01.jpg scan_box=598,865,939,948 size=700x170 on=G02
2026-12-02 08:54:51 UTC  CROP  P15 P15_c01.jpg scan_box=243,1178,639,1299 size=700x214 on=M01
2026-12-02 08:54:52 UTC  CROP  P16 P16_c01.jpg scan_box=638,1149,1125,1286 size=700x197 on=M01
2026-12-02 08:54:52 UTC  CROP  P17 P17_c01.jpg scan_box=243,1278,652,1367 size=700x152 on=M01
2026-12-02 08:54:52 UTC  CROP  P19 P19_c01.jpg scan_box=851,1569,1430,1676 size=700x129 on=M01
2026-12-02 08:54:52 UTC  CROP  P20 P20_c01.jpg scan_box=606,1714,919,1790 size=700x170 on=M01
2026-12-02 08:54:52 UTC  CROP  P21 P21_c01.jpg scan_box=842,1775,1307,1930 size=700x233 on=M01
2026-12-02 08:54:52 UTC  CROP  X01 X01_c01.jpg scan_box=243,1369,633,1447 size=700x140 on=M01
2026-12-02 08:56:18 UTC  READINGS  places=16 letters=32 seen_sha256=0c6702377431e574c7f8517a20afa82b410ff253129bcf621b6e1b9914e7fbf9
2026-12-02 08:57:44 UTC  CROP  X01 X01_c02.jpg scan_box=1368,1087,1461,1144 size=700x429 on=M01
2026-12-02 08:57:44 UTC  CROP  P21 P21_c02.jpg scan_box=243,1828,810,1914 size=700x106 on=M01
2026-12-02 09:00:20 UTC  APPLY  places=16 changed=9 page_sha256=500acc6c59ad7fcc3fc6895aee1393e30e1e77ebce3096222a5fe3a3a0045294 answers_sha256=2a88879b519b63aa161bc83d59f85004efa5f8c2fc6735d5c4bc70e85958beec unknown_commands=0
2026-12-02 09:00:20 UTC  DONE  all conditions hold
2026-12-02 09:48:11 UTC  DONE  all conditions hold
```
