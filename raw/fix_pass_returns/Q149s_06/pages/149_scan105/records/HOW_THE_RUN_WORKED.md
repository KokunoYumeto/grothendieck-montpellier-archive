# How the run worked: Q149s_06_149_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_06_149_105

Page: cote 149, scan 105. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:25:01 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=16
2026-12-02 16:25:32 UTC  CROP  P02 P02_c01.jpg scan_box=1215,297,1298,377 size=700x675
2026-12-02 16:25:32 UTC  CROP  P05 P05_c01.jpg scan_box=1123,593,1214,673 size=700x615
2026-12-02 16:25:32 UTC  CROP  P06 P06_c01.jpg scan_box=1187,716,1320,796 size=700x421
2026-12-02 16:25:32 UTC  CROP  P10 P10_c01.jpg scan_box=1443,1215,1606,1321 size=700x455
2026-12-02 16:25:33 UTC  CROP  P11 P11_c01.jpg scan_box=1432,1262,1628,1380 size=700x421
2026-12-02 16:25:33 UTC  CROP  P13 P13_c01.jpg scan_box=1206,1810,1273,1944 size=350x700
2026-12-02 16:25:33 UTC  CROP  P14 P14_c01.jpg scan_box=235,2077,342,2193 size=646x700
2026-12-02 16:25:33 UTC  CROP  P14 P14_c02.jpg scan_box=731,2042,908,2162 size=700x475
2026-12-02 16:25:33 UTC  CROP  P15 P15_c01.jpg scan_box=1083,2047,1264,2173 size=700x487
2026-12-02 16:25:33 UTC  CROP  P16 P16_c01.jpg scan_box=1261,2173,1346,2290 size=509x700
2026-12-02 16:25:34 UTC  CROP  P07 P07_c01.jpg scan_box=569,863,1277,993 size=700x129 on=G03
2026-12-02 16:25:34 UTC  CROP  P02 P02_c02.jpg scan_box=1469,291,1575,382 size=700x601
2026-12-02 16:25:34 UTC  CROP  P10 P10_c02.jpg scan_box=1292,1241,1618,1385 size=700x309
2026-12-02 16:26:31 UTC  READINGS  places=10 letters=13 seen_sha256=5387c65640d7a33b493f36e0d79a3d487ea7be87ddacf507d01082aaa357cf24
2026-12-02 16:29:02 UTC  APPLY  places=10 changed=6 page_sha256=bcc381a63454e5a0f1ffc1f15dee0a358655239cd7ac04b1879fda55fe30a8d2 answers_sha256=1ac8f33714f6c69c05bcfab05a4da02625e69551f59e2863d2057a729bc49c6a unknown_commands=0
2026-12-02 16:29:02 UTC  DONE  all conditions hold
2026-12-02 16:30:00 UTC  DONE  all conditions hold
```
