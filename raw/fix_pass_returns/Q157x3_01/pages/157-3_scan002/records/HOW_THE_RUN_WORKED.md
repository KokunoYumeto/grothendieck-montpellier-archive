# How the run worked: Q157x3_01_157-3_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_01_157-3_002

Page: cote 157-3, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:22 UTC  PLACES  places=8 pictures=1 his=0 placed_by_map=13
2026-12-03 15:13:30 UTC  CROP  P01 P01_c01.jpg scan_box=1324,67,1470,139 size=700x345
2026-12-03 15:13:31 UTC  CROP  P02 P02_c01.jpg scan_box=914,200,1234,282 size=700x179 on=page.jpg
2026-12-03 15:13:31 UTC  CROP  P03 P03_c01.jpg scan_box=1186,264,1359,362 size=700x397
2026-12-03 15:13:32 UTC  CROP  P05 P05_c01.jpg scan_box=14,70,316,145 size=700x174 on=page.jpg
2026-12-03 15:13:32 UTC  CROP  P08 P08_c01.jpg scan_box=14,222,587,271 size=700x60 on=page.jpg
2026-12-03 15:14:29 UTC  CROP  P08 P08_c02.jpg scan_box=557,222,1360,264 size=700x37 on=page.jpg
2026-12-03 15:14:30 UTC  CROP  P09 P09_c01.jpg scan_box=11,226,163,271 size=700x207 on=page.jpg
2026-12-03 15:14:30 UTC  CROP  P11 P11_c01.jpg scan_box=1203,283,1350,326 size=700x205
2026-12-03 15:14:31 UTC  CROP  P12 P12_c01.jpg scan_box=687,286,1178,331 size=700x64 on=page.jpg
2026-12-03 15:14:53 UTC  CROP  P08 P08_c03.jpg scan_box=215,222,687,267 size=700x67 on=page.jpg
2026-12-03 15:14:53 UTC  CROP  P12 P12_c02.jpg scan_box=884,286,1000,323 size=700x223 on=page.jpg
2026-12-03 15:15:33 UTC  READINGS  places=8 letters=8 seen_sha256=9f4cf2ec6ae397334074746e1d6a03cd09ce573bf7e6f2332ae2ac93f4a9fb6a
2026-12-03 15:17:44 UTC  APPLY  places=8 changed=6 page_sha256=8b2eb0de55e6436684d4bada6f0a5ce179a1474e52a6e7ae7a9d419028901b36 answers_sha256=f991fc630aeadaec1348011673311742fecb77076de1dcc389a8b6b4b8a650ed unknown_commands=0
2026-12-03 15:17:44 UTC  DONE  all conditions hold
```
