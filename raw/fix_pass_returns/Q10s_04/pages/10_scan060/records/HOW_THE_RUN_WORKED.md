# How the run worked: Q10s_04_10_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_04_10_060

Page: cote 10, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:24 UTC.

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
| a letter | 1 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:51 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=34
2026-12-02 16:02:19 UTC  CROP  P02 P02_c01.jpg scan_box=510,266,574,321 size=700x602
2026-12-02 16:02:19 UTC  CROP  P05 P05_c01.jpg scan_box=1580,339,1679,397 size=700x410
2026-12-02 16:02:20 UTC  CROP  P10 P10_c01.jpg scan_box=613,679,696,769 size=646x700
2026-12-02 16:02:20 UTC  CROP  P12 P12_c01.jpg scan_box=1583,762,1679,825 size=700x459
2026-12-02 16:02:20 UTC  CROP  P14 P14_c01.jpg scan_box=1125,902,1192,977 size=625x700
2026-12-02 16:02:20 UTC  CROP  P17 P17_c01.jpg scan_box=269,1084,541,1174 size=700x232
2026-12-02 16:02:20 UTC  CROP  X01 X01_c01.jpg scan_box=1348,1041,1664,1108 size=700x148 on=G04
2026-12-02 16:02:21 UTC  CROP  P25 P25_c01.jpg scan_box=1138,1606,1420,1689 size=700x206
2026-12-02 16:02:21 UTC  CROP  P31 P31_c01.jpg scan_box=998,1897,1207,1962 size=700x218
2026-12-02 16:02:21 UTC  CROP  P32 P32_c01.jpg scan_box=1452,1898,1615,1966 size=700x292
2026-12-02 16:03:06 UTC  CROP  P31 P31_c02.jpg scan_box=1124,1902,1199,1961 size=700x551
2026-12-02 16:03:06 UTC  CROP  P24 P24_c01.jpg scan_box=269,1547,377,1596 size=700x318 on=G06
2026-12-02 16:04:17 UTC  READINGS  places=9 letters=10 seen_sha256=49cba5bf9c909daabd0664fedfd3cdfc6d0434a8c70c46a7382d37f6f74a0a8b
2026-12-02 16:26:18 UTC  APPLY  places=9 changed=5 page_sha256=55b32d3766931a85aecb332db3e4f7269856bbdd0310922ea4d9afc183b9649c answers_sha256=85f53f33e4e058e17921ec58b73d3b73af5f6173d7c581e616d626e886382c00 unknown_commands=0
2026-12-02 16:26:19 UTC  DONE  all conditions hold
2026-12-02 16:27:24 UTC  DONE  all conditions hold
```
