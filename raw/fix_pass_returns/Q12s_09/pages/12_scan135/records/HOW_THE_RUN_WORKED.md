# How the run worked: Q12s_09_12_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_09_12_135

Page: cote 12, scan 135. Written by tools/done.py from out/progress.log, 2026-12-02 16:38:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:55 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=20
2026-12-02 16:27:53 UTC  CROP  P08 P08_c01.jpg scan_box=489,887,717,1006 size=700x365 on=G03
2026-12-02 16:27:53 UTC  CROP  P08 P08_c02.jpg scan_box=848,893,1301,1004 size=700x172 on=G03
2026-12-02 16:27:54 UTC  CROP  P10 P10_c01.jpg scan_box=1251,1008,1436,1090 size=700x310 on=G03
2026-12-02 16:27:54 UTC  CROP  P14 P14_c01.jpg scan_box=557,1471,750,1559 size=700x319 on=G04
2026-12-02 16:27:54 UTC  CROP  P18 P18_c01.jpg scan_box=118,1534,363,1764 size=700x657 on=G05
2026-12-02 16:27:54 UTC  CROP  X01 X01_c01.jpg scan_box=97,532,404,714 size=700x415 on=G02
2026-12-02 16:29:25 UTC  CROP  X01 X01_c02.jpg scan_box=165,643,305,691 size=700x240 on=G02
2026-12-02 16:30:36 UTC  READINGS  places=4 letters=4 seen_sha256=b97bee6e66d8c26540450c52d7f96b2ca2251ec2453d2cb6f4e1c96a373005e8
2026-12-02 16:32:30 UTC  CROP  X02 X02_c01.jpg scan_box=727,1474,902,1549 size=700x300 on=G04
2026-12-02 16:32:30 UTC  CROP  X03 X03_c01.jpg scan_box=112,1898,298,2034 size=700x512 on=G06
2026-12-02 16:37:53 UTC  APPLY  places=4 changed=6 page_sha256=b87f9c14dc83a6e73e3f9a30e777469379737741995aa373d45ce54137fa431f answers_sha256=6715aeda914cf660c841a1c739db200f0e83d3d83c23798c1c1fc7b3cede7147 unknown_commands=0
2026-12-02 16:37:54 UTC  DONE  all conditions hold
2026-12-02 16:38:45 UTC  DONE  all conditions hold
```
