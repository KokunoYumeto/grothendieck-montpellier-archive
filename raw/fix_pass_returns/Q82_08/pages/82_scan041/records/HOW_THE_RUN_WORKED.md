# How the run worked: Q82_08_82_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_08_82_041

Page: cote 82, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:33 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-02 11:40:40 UTC  CROP  P02 P02_c01.jpg scan_box=704,347,976,450 size=700x265
2026-12-02 11:40:41 UTC  CROP  P03 P03_c01.jpg scan_box=1174,353,1496,433 size=700x174
2026-12-02 11:40:41 UTC  CROP  P04 P04_c01.jpg scan_box=527,473,942,558 size=700x143
2026-12-02 11:40:41 UTC  CROP  P05 P05_c01.jpg scan_box=647,632,1005,749 size=700x229
2026-12-02 11:40:41 UTC  CROP  P05 P05_c02.jpg scan_box=519,774,946,858 size=700x138 on=G02
2026-12-02 11:40:41 UTC  CROP  P06 P06_c01.jpg scan_box=1201,633,1628,771 size=700x226
2026-12-02 11:40:42 UTC  CROP  P06 P06_c02.jpg scan_box=462,896,953,1023 size=700x181
2026-12-02 11:40:42 UTC  CROP  P08 P08_c01.jpg scan_box=394,1353,512,1434 size=700x481
2026-12-02 11:40:42 UTC  CROP  P11 P11_c01.jpg scan_box=1213,1441,1511,1547 size=700x249
2026-12-02 11:40:42 UTC  CROP  P12 P12_c01.jpg scan_box=1033,1503,1262,1614 size=700x339
2026-12-02 11:40:42 UTC  CROP  P13 P13_c01.jpg scan_box=1495,1536,1623,1604 size=700x372
2026-12-02 11:40:43 UTC  CROP  P14 P14_c01.jpg scan_box=439,1679,830,1775 size=700x172
2026-12-02 11:40:43 UTC  CROP  P15 P15_c01.jpg scan_box=1438,1647,1657,1764 size=700x374
2026-12-02 11:40:43 UTC  CROP  P17 P17_c01.jpg scan_box=1419,1826,1644,1936 size=700x342
2026-12-02 11:40:43 UTC  CROP  P18 P18_c01.jpg scan_box=597,1949,1166,2098 size=700x183
2026-12-02 11:40:43 UTC  CROP  P19 P19_c01.jpg scan_box=1442,2238,1611,2321 size=700x344
2026-12-02 11:41:51 UTC  READINGS  places=14 letters=28 seen_sha256=84a768bae04b1f833ac6f810a3052a0aae81d86cacf01e77766888fb4404676f
2026-12-02 11:43:32 UTC  CROP  P05 P05_c03.jpg scan_box=524,770,624,853 size=700x581 on=G02
2026-12-02 11:43:32 UTC  CROP  P15 P15_c02.jpg scan_box=994,1649,1230,1729 size=700x237
2026-12-02 11:45:07 UTC  APPLY  places=14 changed=3 page_sha256=372ee9555fdb8af5900f762a34e99393ecbf94b1ee83b1776f4e76112d55b0f6 answers_sha256=43542c9aa001f9f586357a070a6d263f5cb2a015a3f36078b34034dc67c34e9d unknown_commands=0
2026-12-02 11:45:07 UTC  DONE  all conditions hold
2026-12-02 12:10:32 UTC  DONE  all conditions hold
```
