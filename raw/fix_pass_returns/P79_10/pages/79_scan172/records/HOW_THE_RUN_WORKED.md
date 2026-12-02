# How the run worked: P79_10_79_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_10_79_172

Page: cote 79, scan 172. Written by tools/done.py from out/progress.log, 2026-12-02 08:19:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:04 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=28
2026-12-02 08:12:28 UTC  CROP  P01 P01_c01.jpg scan_box=546,68,619,119 size=700x489
2026-12-02 08:12:29 UTC  CROP  P02 P02_c01.jpg scan_box=794,40,866,123 size=607x700
2026-12-02 08:12:29 UTC  CROP  P03 P03_c01.jpg scan_box=1078,50,1516,143 size=700x149
2026-12-02 08:12:29 UTC  CROP  P06 P06_c01.jpg scan_box=622,221,959,354 size=700x276
2026-12-02 08:12:29 UTC  CROP  P06 P06_c02.jpg scan_box=1063,209,1580,307 size=700x133
2026-12-02 08:12:29 UTC  CROP  P06 P06_c03.jpg scan_box=626,360,1096,520 size=700x238
2026-12-02 08:12:29 UTC  CROP  P07 P07_c01.jpg scan_box=300,524,752,635 size=700x172
2026-12-02 08:12:29 UTC  CROP  P09 P09_c01.jpg scan_box=788,613,1177,701 size=700x158
2026-12-02 08:12:29 UTC  CROP  P10 P10_c01.jpg scan_box=370,690,587,786 size=700x310
2026-12-02 08:12:30 UTC  CROP  P11 P11_c01.jpg scan_box=654,707,927,780 size=700x187
2026-12-02 08:12:30 UTC  CROP  P12 P12_c01.jpg scan_box=1414,682,1538,753 size=700x401
2026-12-02 08:12:30 UTC  CROP  P15 P15_c01.jpg scan_box=1436,775,1618,858 size=700x319
2026-12-02 08:12:30 UTC  CROP  P16 P16_c01.jpg scan_box=318,927,551,1005 size=700x234
2026-12-02 08:12:30 UTC  CROP  P17 P17_c01.jpg scan_box=636,910,757,984 size=700x428
2026-12-02 08:12:30 UTC  CROP  P22 P22_c01.jpg scan_box=647,1401,937,1479 size=700x188
2026-12-02 08:12:30 UTC  CROP  P24 P24_c01.jpg scan_box=497,1462,736,1548 size=700x252
2026-12-02 08:12:31 UTC  CROP  P27 P27_c01.jpg scan_box=1463,1617,1570,1697 size=700x523
2026-12-02 08:12:31 UTC  CROP  P28 P28_c01.jpg scan_box=627,1873,932,1964 size=700x209
2026-12-02 08:12:31 UTC  CROP  P28 P28_c02.jpg scan_box=1045,1855,1363,1976 size=700x266
2026-12-02 08:12:31 UTC  CROP  P28 P28_c03.jpg scan_box=287,2105,943,2293 size=700x201 on=page.jpg
2026-12-02 08:12:31 UTC  CROP  P28 P28_c04.jpg scan_box=918,2085,1582,2289 size=700x215 on=page.jpg
2026-12-02 08:13:51 UTC  READINGS  places=18 letters=35 seen_sha256=8c0cc2a1253bdb95a35c0a5092ec5d9918225f17f82f7a904b5072bd8fbf52f0
2026-12-02 08:14:11 UTC  CROP  P24 P24_c02.jpg scan_box=303,1394,751,1556 size=700x253
2026-12-02 08:17:03 UTC  APPLY  places=18 changed=3 page_sha256=506f6de3267d4ee2938f0d43be6c368f560a9d78053e7f014e8da0a8f2b64a12 answers_sha256=a02f5a6bb5a554b8faaafb5ad024c1fe7a5b3f61d2ae08ffdc775269b299f9ce unknown_commands=0
2026-12-02 08:17:03 UTC  DONE  all conditions hold
2026-12-02 08:19:18 UTC  DONE  all conditions hold
```
