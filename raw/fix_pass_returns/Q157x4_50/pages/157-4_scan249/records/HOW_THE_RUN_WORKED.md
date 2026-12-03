# How the run worked: Q157x4_50_157-4_249

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_50_157-4_249

Page: cote 157-4, scan 249. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:04 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=26
2026-12-03 15:15:06 UTC  CROP  P02 P02_c01.jpg scan_box=662,131,786,190 size=700x333
2026-12-03 15:15:06 UTC  CROP  P03 P03_c01.jpg scan_box=724,209,844,263 size=700x315
2026-12-03 15:15:06 UTC  CROP  P04 P04_c01.jpg scan_box=1177,176,1269,239 size=700x479
2026-12-03 15:15:06 UTC  CROP  P06 P06_c01.jpg scan_box=769,334,1091,421 size=700x189
2026-12-03 15:15:06 UTC  CROP  P10 P10_c01.jpg scan_box=477,679,715,742 size=700x185
2026-12-03 15:15:07 UTC  CROP  P12 P12_c01.jpg scan_box=1485,845,1651,928 size=700x350
2026-12-03 15:15:07 UTC  CROP  P16 P16_c01.jpg scan_box=803,1195,1146,1291 size=700x196
2026-12-03 15:15:07 UTC  CROP  P25 P25_c01.jpg scan_box=588,2048,843,2153 size=700x288
2026-12-03 15:16:06 UTC  CROP  P25 P25_c02.jpg scan_box=890,1997,1044,2107 size=700x500
2026-12-03 15:16:06 UTC  CROP  P10 P10_c02.jpg scan_box=488,671,791,741 size=700x162 on=G02
2026-12-03 15:16:40 UTC  READINGS  places=8 letters=8 seen_sha256=1011b9ce7c080d6ef31b9f6af7932c1bfc6dfe448aaa13477a7f29a967a5fccb
2026-12-03 15:18:04 UTC  CROP  X01 X01_c01.jpg scan_box=512,474,618,523 size=700x324 on=G01
2026-12-03 15:18:04 UTC  CROP  X02 X02_c01.jpg scan_box=1552,679,1637,723 size=700x362 on=G01
2026-12-03 15:18:04 UTC  CROP  X03 X03_c01.jpg scan_box=768,812,950,881 size=700x265 on=G01
2026-12-03 15:18:05 UTC  CROP  X04 X04_c01.jpg scan_box=1254,990,1667,1104 size=700x193 on=G02
2026-12-03 15:18:05 UTC  CROP  X05 X05_c01.jpg scan_box=623,1517,822,1595 size=700x274 on=G02
2026-12-03 15:20:32 UTC  APPLY-STOPPED  out/extra.tsv, row 3: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 15:20:40 UTC  APPLY  places=8 changed=12 page_sha256=16f9846a8ce20f163e582059b63634518c460fda9eb9cefb4886e4512e47127f answers_sha256=b5a6ece21865a28810ff0d83df2b53caf1c4605f4434838993aeeb248567cc50 unknown_commands=0
2026-12-03 15:20:40 UTC  DONE  all conditions hold
```
