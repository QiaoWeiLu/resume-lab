# 第 2 周复盘（2026.11.30 – 2026.12.06）

> 计划：第 2 周 = pytest（fixture、parametrize）+ 持续集成（GitHub Actions）。
> 实际：周一 11.30 建测试骨架并跑通 8 条；周二 12.01 fixture + parametrize 跑到 18 条；周三 12.02 缺课（未学）；周四 12.03 补齐 CI 全链路 + 周复盘；周五 12.04、周六 12.05 按个人安排不学习；周日 12.06 留作缓冲。

## 一、交付物与数字

| 项目 | 数据 |
|---|---|
| 本周提交 | 4 次（`6c7c682` fixture/parametrize → `7078116` 自写夹具练习 → `2d95090` CI workflow → `1ef73c5` README 徽章） |
| 测试用例 | 23 条全绿（`test_log_parse.py` 8 条 + `test_parametrize.py` 10 条 + `test_practice.py` 5 条） |
| 运行耗时 | 本地 0.21–0.51s |
| CI 状态 | 两次运行均 `completed / success`（`2d95090`、`1ef73c5`） |
| 新增文件 | `tests/conftest.py`、`tests/test_parametrize.py`、`tests/test_practice.py`、`.github/workflows/test.yml` |

可展示成果：**仓库首页挂绿色 CI 徽章**，点进去能看到每次 push 在 Ubuntu 上自动跑 23 条测试的运行记录与日志。

## 二、本周踩过的坑

| 类型 | 具体表现 | 处理 |
|---|---|---|
| `except` 分支留空 | `except UnicodeDecodeError:` 下一行直接是 `except FileNotFoundError:`，SyntaxError（红色波浪线落在**第二个** except 上） | 补 `pass`，语义是"捕获但不处理，继续往下走" |
| 测试函数假绿 | `if 条件: return True`，没有 assert；结论错也显示 PASSED，pytest 9 另报 `PytestReturnNotNoneWarning` | 改成 `assert`；并故意改错一次确认能 FAIL |
| 触发条件填错 | `branches: [resume-lab]` 填成仓库名而非分支名 | 改 `[main]`；**这类错不报警，只是永不触发** |
| PAT 权限不足 | push workflow 文件被 reject：`refusing to allow a Personal Access Token to create or update workflow ... without workflow scope` | 改走网页 Add file 提交，再本地 `git reset --hard origin/main` 对齐 |
| 目录重复创建 | `mkdir .github\workflows` 报 `DirectoryExist` | 不是错误，说明目录已在 |
| 概念误判 | 认为 fixture/parametrize "是别人写好的、自己只是用了" | 改为从零写 `test_practice.py`，独立完成夹具链式依赖 + 参数化 |

## 三、周复盘抽查五问（凭记忆答，不翻代码）

| 题 | 完成度 | 缺口 |
|---|---|---|
| 1. `conftest.py` 的 fixture 为何不用 import | 半对 | 只答"通过唯一函数名"（那是匹配机制）；漏了"`conftest.py` 是约定文件名 + 放在 `tests/` 下被 pytest 自动加载" |
| 2. 一条函数为何变 4 条用例；fixture 与 parametrize 各解决什么 | 半对 | 前半对；后半说不出区分，实际是 fixture=准备数据重复，parametrize=逻辑相同输入不同 |
| 3. CI 里为何必须 `python -m pytest` | 半对 | 答"在当前目录下运行"；根因是 `-m` 把当前目录加入 `sys.path`，`import tools` 才找得到 |
| 4. `branches: [resume-lab]` 写错的现象 | 不会 | 答"下面全是红线"；实际是 Actions 页面**什么都不出现**（不触发、不报错、不告警） |
| 5. `except ... pass` 与 `return ""` 的区别 | 完整 | 正确：pass 继续往下走（试 gbk），return 结束并返回空串；动作不同所以不能合并 |

**结论：1 题完整、3 题半对、1 题不会。半对等于不会——换种问法就答不出。**

### 五问的标准答案（补进笔记，下次直接看这里）

1. **`conftest.py` 是 pytest 的约定文件名**，放在 `tests/` 目录下会被自动加载，里面定义的 fixture 对该目录及其子目录下所有测试可见，所以不用 `import`。机制是"文件名约定 + 目录位置"，不是"函数名魔法"。
2. **fixture 解决"准备数据重复"**：一件事只做一次（解析样本日志），按参数名注入给多条用例，每条用例各拿一份（默认 function 作用域）。**parametrize 解决"逻辑相同、输入不同"**：一条函数跑 N 组数据，在收集阶段就登记成 N 个独立用例节点（报告里显示 `test_xxx[INFO-15]`），**失败互不牵连**。
3. `python -m pytest`：`-m` 把模块当脚本运行，同时**把当前工作目录加入 `sys.path`**。CI 的临时机器上若不这样跑，`from tools.log_parse import ...` 会报 `ModuleNotFoundError: No module named 'tools'`。
4. 现象是**完全没有动静**：Actions 页面没有新运行记录、没有红叉、没有报错。因为 `resume-lab` 不是分支名，`on.push.branches` 永远不满足，workflow 不被激活。**这类沉默错误比报错更难查**，排查顺序：先看 YAML 的 `branches` 是否等于 `git branch --show-current`。
5. `pass` 与 `return ""` 的选择取决于**后续是否还要继续**：utf-8 读失败后还要试 gbk，所以 `pass`；文件不存在后没有别的路径可试，所以 `return ""`。**异常类型处理动作相同时可以合并成元组 `except (A, B):`，动作不同必须拆开。**

## 四、本周三条可复用规则

1. **测试函数里不要 `return`，要 `assert`。** 没有断言的函数永远 PASSED；看到 `PytestReturnNotNoneWarning` 就说明写法错了。
2. **`except` 后面必须有语句。** 想让流程继续用 `pass`，想让函数退出用 `return`，两者不可混用来省缩进。
3. **配置类错误常常不报错、只沉默。** 分支名、Python 版本、工作目录这类"开关式"参数写错时，表现是"什么都没发生"，排查先看它是否真的被触发过。

## 五、英语（并行，非本周主线）

- 八句版已定稿，11.30 录音经转写核对：六句清晰；两处走形——`lane detection` 被识别成 `line detection`、`Python scripts for log analysis` 被识别成含 `person scraps`。
- 已确认为发音问题而非内容问题，练法固定为：`lane`/`line` 交替念、`scripts` 结尾三辅音单独练。
- 12.03 复练未录音，只做顺读。**验收标准：整段脱稿、两处不再走形。**

## 六、第 3 周计划（2026.12.07 起）

- 主线：从"写测试"转入"用例管理与自动化执行"——测试数据外置、用例参数化组织、失败重跑与报告汇总。
- 固定节奏：默写热身（10 分钟）→ 当天代码任务（60–90 分钟）→ 自检与提交；**周日固定留缓冲**。
- 待清项：15 个测试术语过一遍（`test case` / `defect` / `regression` / `traceability` / `severity` / `priority` / `smoke` / `sanity` / `boundary` / `equivalence partition` 等）。
