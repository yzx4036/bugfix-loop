# 定点修复记录：迭代 #02

## L1 许可证声明进入项目元数据

- `LICENSE:1-21`：占位文本整体替换为标准 MIT 许可证全文；版权行为 `LICENSE:3` → `Copyright (c) 2026 E_Ye`。
- `pyproject.toml:11`：删除两行许可证占位注释，新增 `license = {text = "MIT"}`（setuptools>=68 支持的 `[project]` 字段）；`dependencies = []`（`pyproject.toml:10`）保持不变。

判据读数：

- `tomllib.load(open("pyproject.toml","rb"))["project"]["license"]` → `{'text': 'MIT'}`；`dependencies` → `[]`。
- 根 `LICENSE`：首行 `MIT License`，`grep -c "Permission is hereby granted" LICENSE` → `1`，`grep -n "Copyright (c) 2026 E_Ye" LICENSE` → `3:Copyright (c) 2026 E_Ye`；两处许可证口径一致（均为 MIT）。
- `PYTHONPATH=src python3 -m unittest discover -s tests -q` → `Ran 54 tests`，`OK (skipped=2)`。
- wheel METADATA 的许可证字段未本地验证（本机无 `build`/`setuptools` 且禁止联网安装），由 CI `package` job 构建后确认。
