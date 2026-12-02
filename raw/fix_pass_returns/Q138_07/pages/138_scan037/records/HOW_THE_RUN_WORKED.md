# How the run worked: Q138_07_138_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_07_138_037

Page: cote 138, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:43:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:12:06 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=20
2026-12-02 12:13:09 UTC  CROP  P01 P01_c01.jpg scan_box=446,257,844,384 size=700x223
2026-12-02 12:13:10 UTC  CROP  P01 P01_c02.jpg scan_box=1067,255,1496,407 size=700x248
2026-12-02 12:13:10 UTC  CROP  P05 P05_c01.jpg scan_box=614,905,697,1001 size=605x700
2026-12-02 12:13:10 UTC  CROP  P06 P06_c01.jpg scan_box=975,866,1211,949 size=700x246
2026-12-02 12:13:10 UTC  CROP  P07 P07_c01.jpg scan_box=1056,904,1180,988 size=700x474
2026-12-02 12:13:11 UTC  CROP  P09 P09_c01.jpg scan_box=1271,903,1351,1001 size=571x700
2026-12-02 12:13:11 UTC  CROP  P10 P10_c01.jpg scan_box=1012,1014,1539,1103 size=700x118
2026-12-02 12:13:11 UTC  CROP  P12 P12_c01.jpg scan_box=227,1576,483,1683 size=700x293
2026-12-02 12:13:11 UTC  CROP  P13 P13_c01.jpg scan_box=1225,1699,1555,1789 size=700x191
2026-12-02 12:13:12 UTC  CROP  P14 P14_c01.jpg scan_box=1013,1811,1210,1911 size=700x355
2026-12-02 12:13:12 UTC  CROP  P15 P15_c01.jpg scan_box=674,1924,935,2005 size=700x217
2026-12-02 12:13:12 UTC  CROP  P17 P17_c01.jpg scan_box=230,2045,676,2162 size=700x184
2026-12-02 12:13:12 UTC  CROP  P19 P19_c01.jpg scan_box=1209,2033,1473,2134 size=700x268
2026-12-02 12:13:12 UTC  CROP  P20 P20_c01.jpg scan_box=876,2167,1245,2254 size=700x165
2026-12-02 12:15:01 UTC  CROP  P01 P01_c03.jpg scan_box=960,39,1614,175 size=700x146 on=page.jpg
2026-12-02 12:15:02 UTC  CROP  P10 P10_c02.jpg scan_box=518,1122,1108,1246 size=700x147 on=page.jpg
2026-12-02 12:15:02 UTC  READINGS  places=15 letters=29 seen_sha256=49fb8cae155d927ab49ed045d1b7dc943ece8ce6c46a065be435d0669f36c72c
2026-12-02 12:16:21 UTC  CROP  X01 X01_c01.jpg scan_box=666,999,753,1100 size=603x700 on=G02
2026-12-02 12:17:54 UTC  APPLY  places=15 changed=7 page_sha256=a318d27215bfcd5b0dd455fedaf5ced1a4747a3e9b341da5ce436fda6979f756 answers_sha256=0a70a266b330ef0111753abb660b79f19d48ab14f7aa198334cc7d9dafe3aa5c unknown_commands=0
2026-12-02 12:17:54 UTC  DONE  all conditions hold
2026-12-02 12:43:32 UTC  DONE  all conditions hold
```
