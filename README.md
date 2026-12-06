# Python 练习

纯代码仓库（GitHub: `Kflho/python-exercises`），本目录就是代码根（相当于 `src/`）。**只放 Python 语言练习**，和线性系统无关。

| 路径 | 是什么 |
|---|---|
| `ex_01/` | 第 1 批练习（`py_01_*.py`，跟着教程走） |
| `ex_02/` | 下一批练习（`.gitkeep` 占位，空目录进不了 git） |
| `.venv/` | 练习环境，只用标准库；不想建就直接用系统 Python |

练习脚本不 import 任何第三方包，环境干净到可以不建。

## 线性系统的东西去哪了

算法库、课程练习、实验已经迁到 study 项目：

```text
D:\data\local\study\postgraduate\lessons\linear_system\projects
  linear_system_utils\   算法库（能控性、Smith 型、极点配置、解耦、Riccati、输出调节）
  exercises\             课程练习（ls_NN/ex_M）
  experiments\           课程实验（Simulink + Python 设计脚本）
  .venv\                 那边的运行环境：numpy / sympy / scipy / matplotlib
```

那边的脚本用它自己的 `.venv` 跑，和本仓库不再有关系。

## 环境

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe ex_01\py_01_1.py
```
