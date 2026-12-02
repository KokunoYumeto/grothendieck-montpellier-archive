# How the run worked: Q33_08_33_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_08_33_106

Page: cote 33, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:04 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=17
2026-12-02 11:48:17 UTC  CROP  P03 P03_c01.jpg scan_box=601,345,751,457 size=700x523
2026-12-02 11:48:17 UTC  CROP  P04 P04_c01.jpg scan_box=757,348,1084,500 size=700x325
2026-12-02 11:48:18 UTC  CROP  P05 P05_c01.jpg scan_box=1142,327,1382,445 size=700x344
2026-12-02 11:48:18 UTC  CROP  P06 P06_c01.jpg scan_box=251,617,824,718 size=700x123
2026-12-02 11:48:18 UTC  CROP  P08 P08_c01.jpg scan_box=1152,741,1469,858 size=700x258
2026-12-02 11:48:18 UTC  CROP  P08 P08_c02.jpg scan_box=572,761,1075,887 size=700x175
2026-12-02 11:48:19 UTC  CROP  P10 P10_c01.jpg scan_box=1351,992,1477,1094 size=700x567 on=G01
2026-12-02 11:48:19 UTC  CROP  P12 P12_c01.jpg scan_box=294,1236,941,1343 size=700x116
2026-12-02 11:48:19 UTC  CROP  P14 P14_c01.jpg scan_box=321,1412,690,1518 size=700x201 on=G02
2026-12-02 11:48:19 UTC  CROP  P15 P15_c01.jpg scan_box=1495,1386,1688,1505 size=700x432 on=G02
2026-12-02 11:48:19 UTC  CROP  P17 P17_c01.jpg scan_box=609,1856,1087,1978 size=700x179
2026-12-02 11:48:19 UTC  CROP  P18 P18_c01.jpg scan_box=382,729,465,825 size=605x700 on=G01
2026-12-02 11:48:20 UTC  CROP  P19 P19_c01.jpg scan_box=15,1434,483,1772 size=700x506 on=page.jpg
2026-12-02 11:48:20 UTC  CROP  P19 P19_c02.jpg scan_box=3,1630,463,1984 size=700x539 on=page.jpg
2026-12-02 11:48:20 UTC  CROP  P20 P20_c01.jpg scan_box=0,1949,517,2060 size=700x150 on=G03
2026-12-02 11:48:20 UTC  CROP  P20 P20_c02.jpg scan_box=502,1983,1026,2109 size=700x168 on=G03
2026-12-02 11:48:20 UTC  CROP  P20 P20_c03.jpg scan_box=1026,2004,1586,2188 size=700x230 on=G03
2026-12-02 11:48:20 UTC  CROP  P21 P21_c01.jpg scan_box=0,2049,183,2209 size=700x612 on=G03
2026-12-02 11:49:16 UTC  CROP  P16 P16_c01.jpg scan_box=1279,1675,1578,1796 size=700x283 on=G03
2026-12-02 11:49:56 UTC  READINGS  places=15 letters=28 seen_sha256=6355fc8f401b8ae5c90c89fef36225516a41b1334f311b0c0fc5a94f29656885
2026-12-02 11:51:10 UTC  CROP  P15 P15_c02.jpg scan_box=258,1593,614,1691 size=700x193 on=G02
2026-12-02 11:51:10 UTC  CROP  P21 P21_c02.jpg scan_box=238,2112,341,2193 size=700x550 on=G03
2026-12-02 11:53:34 UTC  APPLY  places=15 changed=5 page_sha256=f45590f04872cf724f3025eef413adbfd6e50af763e39879c44a4177fd868585 answers_sha256=662b025c239602f8413a4bf9f7c97012b42d7a4ab18a8928f8f18a3b89b9e877 unknown_commands=0
2026-12-02 11:53:34 UTC  DONE  all conditions hold
2026-12-02 12:13:47 UTC  DONE  all conditions hold
```
