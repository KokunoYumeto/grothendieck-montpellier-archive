# How the run worked: Q157x4_43_157-4_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_43_157-4_217

Page: cote 157-4, scan 217. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:09:14 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=17
2026-12-03 17:10:03 UTC  CROP  P01 P01_c01.jpg scan_box=440,101,656,173 size=700x233
2026-12-03 17:10:03 UTC  CROP  P04 P04_c01.jpg scan_box=693,624,855,719 size=700x410
2026-12-03 17:10:03 UTC  CROP  P06 P06_c01.jpg scan_box=1074,1040,1216,1116 size=700x375
2026-12-03 17:10:03 UTC  CROP  P08 P08_c01.jpg scan_box=731,1142,1024,1211 size=700x165
2026-12-03 17:10:04 UTC  CROP  P11 P11_c01.jpg scan_box=469,1298,1053,1394 size=700x115 on=G03
2026-12-03 17:10:04 UTC  CROP  P12 P12_c01.jpg scan_box=957,1475,1219,1588 size=700x302
2026-12-03 17:10:04 UTC  CROP  P12 P12_c02.jpg scan_box=846,1470,962,1559 size=700x537
2026-12-03 17:11:04 UTC  CROP  P15 P15_c01.jpg scan_box=187,1715,270,1876 size=361x700
2026-12-03 17:11:05 UTC  CROP  P15 P15_c02.jpg scan_box=268,1934,360,2154 size=293x700
2026-12-03 17:11:38 UTC  READINGS  places=7 letters=7 seen_sha256=198e71b2d0bf2010e0e5c253a24ba67bae737d93856a29f4c67383fe7b4c8049
2026-12-03 17:12:53 UTC  CROP  X01 X01_c01.jpg scan_box=1066,1828,1238,1909 size=700x330 on=G04
2026-12-03 17:13:34 UTC  APPLY  places=7 changed=7 page_sha256=28575867339ba85a791a1f7c3f043ffe3e730fe77e5a2107c5502d604d12426c answers_sha256=226442069f91418abbf271d55b09158fc1afd0f9b038e15a9510bd18c5be0262 unknown_commands=0
2026-12-03 17:13:34 UTC  DONE  all conditions hold
2026-12-03 17:19:17 UTC  DONE  all conditions hold
```
