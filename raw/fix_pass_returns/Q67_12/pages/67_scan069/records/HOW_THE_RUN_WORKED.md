# How the run worked: Q67_12_67_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_12_67_069

Page: cote 67, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 12:49:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:22 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=21
2026-12-02 12:33:31 UTC  CROP  P01 P01_c01.jpg scan_box=1286,46,1587,165 size=700x277
2026-12-02 12:33:31 UTC  CROP  P03 P03_c01.jpg scan_box=694,246,1180,396 size=700x216
2026-12-02 12:33:31 UTC  CROP  P05 P05_c01.jpg scan_box=304,548,518,646 size=700x321
2026-12-02 12:33:32 UTC  CROP  P07 P07_c01.jpg scan_box=1059,763,1595,839 size=700x99
2026-12-02 12:33:32 UTC  CROP  P08 P08_c01.jpg scan_box=556,910,1108,1046 size=700x172
2026-12-02 12:33:32 UTC  CROP  P10 P10_c01.jpg scan_box=1088,1017,1313,1145 size=700x398
2026-12-02 12:33:32 UTC  CROP  P11 P11_c01.jpg scan_box=287,1265,388,1312 size=700x326
2026-12-02 12:33:32 UTC  CROP  P12 P12_c01.jpg scan_box=515,1207,698,1339 size=700x505
2026-12-02 12:33:32 UTC  CROP  P13 P13_c01.jpg scan_box=1255,1185,1364,1235 size=700x321
2026-12-02 12:33:33 UTC  CROP  P14 P14_c01.jpg scan_box=535,1301,928,1403 size=700x182
2026-12-02 12:33:33 UTC  CROP  P15 P15_c01.jpg scan_box=242,1321,924,1544 size=700x229 on=page.jpg
2026-12-02 12:33:33 UTC  CROP  P16 P16_c01.jpg scan_box=275,1631,493,1767 size=700x437
2026-12-02 12:33:33 UTC  CROP  P17 P17_c01.jpg scan_box=1242,1700,1563,1824 size=700x270
2026-12-02 12:33:33 UTC  CROP  P18 P18_c01.jpg scan_box=1337,1815,1524,1942 size=700x475
2026-12-02 12:33:33 UTC  CROP  P19 P19_c01.jpg scan_box=965,1904,1314,2051 size=700x295
2026-12-02 12:33:34 UTC  CROP  P20 P20_c01.jpg scan_box=1174,1947,1328,2040 size=700x423
2026-12-02 12:35:19 UTC  READINGS  places=17 letters=33 seen_sha256=b5204e1769ccabf56ab64c97f9e9bf63f7a6de37411dfbc2be19cf2f3e4436ed
2026-12-02 12:38:08 UTC  CROP  P06 P06_c01.jpg scan_box=719,691,828,745 size=700x347
2026-12-02 12:38:09 UTC  CROP  X01 X01_c01.jpg scan_box=752,2205,921,2275 size=700x290 on=G06
2026-12-02 12:38:09 UTC  CROP  P09 P09_c01.jpg scan_box=691,1041,864,1146 size=700x425
2026-12-02 12:40:31 UTC  APPLY  places=17 changed=8 page_sha256=dde8c58272eeec418103f938178b388008e53877a44acab092b93a3932b9b415 answers_sha256=da2d80014cf8ac4a7ae8948e8c16e3ceef11683d2da1a2283d6b7b69d511b106 unknown_commands=0
2026-12-02 12:40:31 UTC  DONE  all conditions hold
2026-12-02 12:49:18 UTC  DONE  all conditions hold
```
