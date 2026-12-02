# How the run worked: P79_06_79_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_06_79_151

Page: cote 79, scan 151. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:32 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=21
2026-12-02 08:12:43 UTC  CROP  P04 P04_c01.jpg scan_box=877,176,1098,238 size=700x196
2026-12-02 08:12:43 UTC  CROP  P06 P06_c01.jpg scan_box=505,274,825,343 size=700x151
2026-12-02 08:12:43 UTC  CROP  P08 P08_c01.jpg scan_box=270,357,630,436 size=700x154
2026-12-02 08:12:43 UTC  CROP  P10 P10_c01.jpg scan_box=557,522,729,622 size=700x407
2026-12-02 08:12:43 UTC  CROP  P10 P10_c02.jpg scan_box=954,470,1350,665 size=700x345
2026-12-02 08:12:44 UTC  CROP  P10 P10_c03.jpg scan_box=695,790,1094,888 size=700x172 on=G03
2026-12-02 08:12:44 UTC  CROP  P11 P11_c01.jpg scan_box=248,938,352,1028 size=700x606
2026-12-02 08:12:44 UTC  CROP  P12 P12_c01.jpg scan_box=254,1251,355,1330 size=700x548
2026-12-02 08:12:44 UTC  CROP  P13 P13_c01.jpg scan_box=1423,1191,1655,1273 size=700x247
2026-12-02 08:12:44 UTC  CROP  P14 P14_c01.jpg scan_box=260,1336,607,1422 size=700x173
2026-12-02 08:12:44 UTC  CROP  P17 P17_c01.jpg scan_box=633,1486,1195,1622 size=700x169
2026-12-02 08:12:44 UTC  CROP  P18 P18_c01.jpg scan_box=571,1735,1081,1942 size=700x284
2026-12-02 08:12:45 UTC  CROP  P18 P18_c02.jpg scan_box=1155,1699,1359,1946 size=578x700
2026-12-02 08:12:45 UTC  CROP  P18 P18_c03.jpg scan_box=1357,1702,1665,2135 size=498x700
2026-12-02 08:12:45 UTC  CROP  P20 P20_c01.jpg scan_box=606,2122,1106,2224 size=700x143
2026-12-02 08:12:45 UTC  CROP  P21 P21_c01.jpg scan_box=1456,2208,1603,2275 size=700x319
2026-12-02 08:14:09 UTC  READINGS  places=13 letters=25 seen_sha256=b6e0decc9522d264b879cbca05590a58bddb5d61fff4f9a81a32cfef856edff3
2026-12-02 08:16:31 UTC  APPLY  places=13 changed=8 page_sha256=1ed7a75e3d2e4bcc4e0da9fe17370462a3fb9b58ab7c108546f0ef046aad6ad0 answers_sha256=02036bd3e8347dd3da71510bc874943944b4e92508ff0841606aceac00e0c9c2 unknown_commands=0
2026-12-02 08:16:31 UTC  DONE  all conditions hold
2026-12-02 08:37:36 UTC  DONE  all conditions hold
```
