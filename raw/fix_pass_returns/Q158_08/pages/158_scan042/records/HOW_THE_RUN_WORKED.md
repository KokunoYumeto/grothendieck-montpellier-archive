# How the run worked: Q158_08_158_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_08_158_042

Page: cote 158, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:36 UTC  PLACES  places=18 pictures=2 his=0 placed_by_map=28
2026-12-02 11:40:14 UTC  CROP  P02 P02_c01.jpg scan_box=535,198,809,313 size=700x294
2026-12-02 11:40:14 UTC  CROP  P03 P03_c01.jpg scan_box=470,299,635,369 size=700x297
2026-12-02 11:40:14 UTC  CROP  P08 P08_c01.jpg scan_box=1351,465,1449,522 size=700x407
2026-12-02 11:40:14 UTC  CROP  P10 P10_c01.jpg scan_box=993,658,1199,741 size=700x282
2026-12-02 11:40:14 UTC  CROP  P11 P11_c01.jpg scan_box=896,757,1041,869 size=700x541
2026-12-02 11:40:14 UTC  CROP  P12 P12_c01.jpg scan_box=530,877,943,983 size=700x180
2026-12-02 11:40:15 UTC  CROP  P15 P15_c01.jpg scan_box=220,1353,452,1461 size=700x326
2026-12-02 11:40:15 UTC  CROP  P18 P18_c01.jpg scan_box=330,1740,860,1874 size=700x177
2026-12-02 11:40:15 UTC  CROP  P18 P18_c02.jpg scan_box=868,1671,1237,1819 size=700x281
2026-12-02 11:40:15 UTC  CROP  P21 P21_c01.jpg scan_box=1308,1936,1414,2025 size=700x588
2026-12-02 11:40:15 UTC  CROP  P23 P23_c01.jpg scan_box=441,2103,581,2183 size=700x400
2026-12-02 11:40:15 UTC  CROP  P24 P24_c01.jpg scan_box=568,2079,745,2171 size=700x364
2026-12-02 11:40:16 UTC  CROP  P25 P25_c01.jpg scan_box=1308,2002,1466,2124 size=700x541
2026-12-02 11:40:16 UTC  CROP  P26 P26_c01.jpg scan_box=656,2162,816,2259 size=700x424
2026-12-02 11:40:16 UTC  CROP  P27 P27_c01.jpg scan_box=1087,2130,1220,2223 size=700x489
2026-12-02 11:40:16 UTC  CROP  P30 P30_c01.jpg scan_box=7,1578,319,2228 size=336x700
2026-12-02 11:41:45 UTC  READINGS  places=18 letters=33 seen_sha256=5cfdfc9de0af1f3f6300b671492145bcb888ee3086bf0543499777eb9de5f82f
2026-12-02 11:42:54 UTC  CROP  P02 P02_c02.jpg scan_box=215,220,505,293 size=700x176
2026-12-02 11:42:54 UTC  CROP  P12 P12_c02.jpg scan_box=366,909,629,994 size=700x226
2026-12-02 11:42:54 UTC  CROP  P18 P18_c03.jpg scan_box=220,1778,330,1876 size=700x624
2026-12-02 11:44:06 UTC  CROP  P15 P15_c02.jpg scan_box=961,1385,1334,1493 size=700x203
2026-12-02 11:45:30 UTC  APPLY  places=18 changed=6 page_sha256=b9e11bdeeca26fcfd20de405ef6f418b882825fa2986292cfe791456ee6b195f answers_sha256=ac4f5e2a2a79cc2a777f802cca0a8666e8286658fbac7826ee4563bd5948b0c9 unknown_commands=0
2026-12-02 11:45:30 UTC  DONE  all conditions hold
2026-12-02 11:46:07 UTC  APPLY  places=18 changed=7 page_sha256=3500d9937326e7a78fd4911b2852db75c41ce4407d2bed7416d42e1586cfdd66 answers_sha256=881175f9a37145c84a527413cc7ec11f3dd7e3f1747ed22be4b162da15ce9283 unknown_commands=0
2026-12-02 11:46:07 UTC  DONE  all conditions hold
2026-12-02 12:10:03 UTC  DONE  all conditions hold
2026-12-02 12:11:13 UTC  DONE  all conditions hold
```
