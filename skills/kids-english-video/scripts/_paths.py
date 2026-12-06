#!/usr/bin/env python3
"""两个根的约定（**唯一权威定义**，见 kid-english/README.md §5）。

- work 根（入库件）：brief.json、剧本 script*.md、海报 pageNNN.png、
                    character/ref.png、storyboard/qa.json
- tmp 根（产物，不入库）：storyboard/shotNN.png + sheet.png、character/{turnaround,expressions}.png、
                    clips/、parts/、subs/、voice/、music/、review/、final/、_batch_log/

两者同级，都在分类目录下：`<分类>/work/pageNNN/` 与 `<分类>/tmp/pageNNN/`。
脚本一律用 work 根当 `--root`，产物根用 `--tmp`（缺省 = `<root>/../tmp`）。
"""
from __future__ import annotations

from pathlib import Path


def tmp_root(work_root, override: str = "") -> Path:
    """产物根：--tmp 优先；否则统一产物根 `<kid-english>/tmp/<系列>/`（存在即用）；
    再否则退回老布局 `<work 根>/../tmp`。

    统一产物根让「全部产物」集中在一处，便于整目录打包上传网盘：
    `kid-english/tmp/<系列>/pageNNN/`。
    """
    if override:
        return Path(override)
    wr = Path(work_root).resolve()
    series = wr.parent.name if wr.name == "work" else wr.name
    unified = wr.parent.parent / "tmp" / series
    if unified.is_dir():
        return unified
    return wr.parent / "tmp"


def add_tmp_arg(ap) -> None:
    ap.add_argument("--tmp", default="", help="产物根目录（缺省 <root>/../tmp）")