# TQ3506 Board Tester · TQ3506 多接口主板

**测试台与改版复核** · [主页故事](https://leoxsir.github.io/#13-tq3506) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 主板改版后，旧测试台还能用吗？

我用 Windows 电脑跑测试，Linux 板端负责实际操作。主板改过一版以后，原来能跑完的测试也得重新对照图纸。尤其是供电和 USB，旧报告里打过勾的地方，新板上还得再看一遍。

## 设计

主板包含三路降压电源、LAN9514I、三路百兆网络和 EC801E。Windows 测试台通过配置模板配合 Linux 板端服务生成报告。

## 我怎么检查

V1.0 测试台对应 9 月版图纸。对照 10 月的电源和 USB 修订，把原有测试按可复用、需调整、新增三类重新登记。

## 代码摘录

[report.py](report.py)

从测试台 common.py 提取测试项、结果封装和范围检查。使用 Python 3.9+ 执行 `python3 report.py`，输出一份待人工检查的示例报告，不访问任何硬件。

## 还要确认什么

新版覆盖率与整机验收仍待确认。

---

**Does the old test bench still fit the new board?**

A Windows workstation runs the tests and a Linux service handles the board. After a revision, I had to map the tests back to the schematic, especially around power and USB. A pass on the old board only tells me about that revision.
