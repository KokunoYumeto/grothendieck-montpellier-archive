# How the run worked: Q14_03_14_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_03_14_060

Page: cote 14, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:25:09 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-02 13:27:00 UTC  CROP  P02 P02_c01.jpg scan_box=201,335,412,424 size=700x295
2026-12-02 13:27:00 UTC  CROP  P03 P03_c01.jpg scan_box=332,526,428,590 size=700x467
2026-12-02 13:27:00 UTC  CROP  P04 P04_c01.jpg scan_box=359,608,775,698 size=700x151
2026-12-02 13:27:01 UTC  CROP  P05 P05_c01.jpg scan_box=221,718,411,817 size=700x365
2026-12-02 13:27:01 UTC  CROP  P06 P06_c01.jpg scan_box=1105,754,1597,881 size=700x181
2026-12-02 13:27:01 UTC  CROP  P07 P07_c01.jpg scan_box=361,923,676,1006 size=700x184
2026-12-02 13:27:01 UTC  CROP  P11 P11_c01.jpg scan_box=1032,1202,1618,1292 size=700x108
2026-12-02 13:27:01 UTC  CROP  P12 P12_c01.jpg scan_box=721,1318,966,1403 size=700x243
2026-12-02 13:27:01 UTC  CROP  P15 P15_c01.jpg scan_box=684,1607,939,1678 size=700x195 on=G05
2026-12-02 13:27:01 UTC  CROP  P15 P15_c02.jpg scan_box=1206,1570,1666,1659 size=700x135 on=G05
2026-12-02 13:27:02 UTC  CROP  P16 P16_c01.jpg scan_box=613,1650,743,1733 size=700x447 on=G05
2026-12-02 13:27:02 UTC  CROP  P19 P19_c01.jpg scan_box=524,1895,767,1976 size=700x233
2026-12-02 13:27:02 UTC  CROP  P19 P19_c02.jpg scan_box=586,1953,985,2041 size=700x154
2026-12-02 13:27:02 UTC  CROP  X01 X01_c01.jpg scan_box=965,64,1064,149 size=700x601 on=G01
2026-12-02 13:28:52 UTC  READINGS  places=11 letters=22 seen_sha256=2a1420f2ac754269dc0a7d8fa6c3e072033637d411b4e82faf72a5a29a11fc0e
2026-12-02 13:32:03 UTC  CROP  X02 X02_c01.jpg scan_box=991,599,1345,695 size=700x190 on=G02
2026-12-02 13:35:05 UTC  APPLY  places=11 changed=8 page_sha256=1e65a0cdcafc76cc1a732187a77f94a0a2632361e27935606657f0a6ea674d99 answers_sha256=a2613a4c7a514226803baaa754ffa843ad23fe4ee298dfd27aa872cace81baa2 unknown_commands=0
2026-12-02 13:35:05 UTC  DONE  all conditions hold
2026-12-02 13:37:41 UTC  APPLY  places=11 changed=8 page_sha256=1e65a0cdcafc76cc1a732187a77f94a0a2632361e27935606657f0a6ea674d99 answers_sha256=ee6f866131ae3d397dd73188785ec0961ec9fd18c3e0fb89f921c6eb0e374b60 unknown_commands=0
2026-12-02 13:37:41 UTC  DONE  all conditions hold
2026-12-02 13:39:16 UTC  DONE  all conditions hold
```
