# How the run worked: Q157x4_65_157-4_326

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_65_157-4_326

Page: cote 157-4, scan 326. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:46 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 15:58:08 UTC  CROP  P02 P02_c01.jpg scan_box=572,195,897,271 size=700x164
2026-12-03 15:58:08 UTC  CROP  P05 P05_c01.jpg scan_box=574,1166,683,1230 size=700x411
2026-12-03 15:58:08 UTC  CROP  P06 P06_c01.jpg scan_box=1045,1156,1251,1215 size=700x200
2026-12-03 15:58:08 UTC  CROP  P08 P08_c01.jpg scan_box=294,1421,861,1564 size=700x177 on=G03
2026-12-03 15:58:09 UTC  CROP  P09 P09_c01.jpg scan_box=760,1462,1008,1609 size=700x415 on=G03
2026-12-03 15:58:09 UTC  CROP  P10 P10_c01.jpg scan_box=999,1544,1381,1687 size=700x262
2026-12-03 15:58:09 UTC  CROP  P11 P11_c01.jpg scan_box=291,1760,631,1887 size=700x261
2026-12-03 15:58:09 UTC  CROP  P14 P14_c01.jpg scan_box=930,1927,1142,2015 size=700x291
2026-12-03 15:58:10 UTC  CROP  P14 P14_c02.jpg scan_box=309,1988,409,2090 size=686x700
2026-12-03 15:58:10 UTC  CROP  P15 P15_c01.jpg scan_box=558,2073,689,2138 size=700x347
2026-12-03 15:58:10 UTC  CROP  P17 P17_c01.jpg scan_box=1182,2093,1308,2175 size=700x456 on=G04
2026-12-03 15:58:11 UTC  CROP  P18 P18_c01.jpg scan_box=1376,2173,1502,2260 size=700x483 on=G04
2026-12-03 15:59:31 UTC  READINGS  places=9 letters=9 seen_sha256=d0a8f2abf29aab9e859a08a964e12b82238fadfcab14572a3c3e0e6da3ff7a29
2026-12-03 16:01:18 UTC  APPLY  places=9 changed=5 page_sha256=fa8d75197ee7f6ecf8db2bb80d1d955f7320f9524e1765ceb4dee060d82668b4 answers_sha256=ed21b9e296951a5df38a856aae74cbcca8c03b7885aef39e3914a9fa2336777a unknown_commands=0
2026-12-03 16:01:18 UTC  DONE  all conditions hold
```
