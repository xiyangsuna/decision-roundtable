# Decision Roundtable · 决策圆桌

**一个议题，一张决策卡。**

意图先行、证据门禁型多席位决策评审 Skill：先做意图分析拆出真问题，
按难度（D1–D4）定 3–6 席，从利益方与失败模式现场拆解角色，
先独立盲评防锚定，再交叉质询拆假设，分歧按
事实/价值/预测分类处理，最后必须落到排序、P0/P1、负责人、验收门禁、
止损条件和用户拍板卡。

不是名人扮演秀，不是投票机。圆桌只做一件事：
把难决策拆成可问责的视角，产出能执行、能验收、能回滚的决定。

## 为什么需要它

单个模型给单个答案，常见三种死法：

1. **锚定**：先想好结论，再找理由——多视角只是换个说法重复同一观点。
2. **假共识**：几个「专家」说一样的话，看起来很稳，其实没交锋。
3. **只议不决**：分析很热闹，散场没有负责人、没有门禁、没有止损线。

决策圆桌用结构对治这三件事：盲评在前、异议保留、决策卡收尾。

## 流程

```mermaid
flowchart LR
    A0[意图分析<br/>真问题/难度D1-D4] --> A[决策契约<br/>选项/约束/可逆性/成功标准]
    A --> B[按难度拆席 3-6 席<br/>每席守一个指标]
    B --> C[盲评<br/>独立结论+改判条件]
    C --> D[交叉质询<br/>钢人化后攻前提]
    D --> E[分歧地图<br/>事实/价值/预测]
    E --> F[决策卡<br/>排序/P0·P1/门禁/止损]
    F --> G[用户拍板 A/B/C]
```

## 核心机制

- **身份量身定制（核心）**：每席身份从问题里长出来——具体到场景、
  利益位置与信息边界。卖课的客户和做工具的客户不是同一个人，
  禁止套固定人设模板。
- **职责席位**：席位是责任不是人设。不扮名人、不写 MBTI、不编名言。
- **何时开圆桌**：代价真实、视角冲突、证据不全，三者占二就开；
  事实查询、低成本可逆小事、已拍板的事不开。Agent 自行判断并提议。
- **盲评先行**：每席先独立结论（含「什么证据能让我改判」），再看别人；
  有并行子代理/多模型时并行分发。
- **证据等级 E0–E3**：实测/可靠二手/经验推断/猜测。结论置信度
  不得高于最弱关键证据。
- **分歧三分类**：事实之争查证，价值之争用户拍板，预测之争小实验验证。
- **异议保留**：少数派最强反对意见原文进决策卡，不被共识吞掉。
- **决策卡落地**：推荐排序、P0/P1、负责人、可判定门禁、止损线、复盘日期。
- **多模型路由**：盘点用户实际可用的 AI（Qoder CLI / 千问办公 / 豆包工作 /
  API 网关 / 点名的五个 AI），按能力画像把席位派给最相近的模型；
  冲突席位跨模型家族，盲评真并行，单模型有降级规则。

## 难度分级 → 席位数量

先意图分析，再按五维打分（代价/可逆性/不确定性/牵涉面/时间压力）
定难度，席位数随难度走，不凑数、不缺席：

| 难度 | 席位 | 轮次 | 典型场景 |
| --- | --- | --- | --- |
| D1 简单 | 3 | 盲评 + 一轮质询 | 二选一、小投入、可逆 |
| D2 标准 | 4 | 盲评 + 两轮质询 | 方案评审、功能排序 |
| D3 复杂 | 5 | 盲评 + 两轮 + 查证 | 跨领域、多方利益 |
| D4 关键 | 6（含红队席） | 盲评 + 三轮 + 查证 | 不可逆、高成本、对外承诺 |

角色不套模板：从利益方 → 失败模式 → 守护指标现场拆解，
产品/工程/商业/职业/家庭/健康等任何领域都能拆。

## 安装

一行命令（需要 Node.js 22.20+）：

```bash
npx skills add xiyangsuna/decision-roundtable
```

按提示选择要装到的 Agent（Claude Code / Codex / Cursor 等 75+）。
常用变体：

```bash
# 全局安装，所有项目可用
npx skills add xiyangsuna/decision-roundtable -g

# 指定 Agent，免交互
npx skills add xiyangsuna/decision-roundtable -g -a claude-code -y
npx skills add xiyangsuna/decision-roundtable -g -a codex -y

# 只看仓库里有哪些 skill
npx skills add xiyangsuna/decision-roundtable --list
```

手动安装也可以：把 `skills/decision-roundtable/` 复制到你的
Agent 技能目录（如 `~/.claude/skills/`）。

## 使用

```text
决策圆桌：下个版本先做团队协作还是离线模式？
圆桌评审一下这个技术选型方案
帮我拍板：副业先做闲鱼还是先做公众号？
用决策圆桌过一遍上线方案，难度拉满
```

节奏指令：`继续` / `深挖 X` / `加一席 X` / `查证 X` / `拍板 A` / `止`

完整示例见 [examples/product-decision.md](examples/product-decision.md)。

## 仓库结构

```text
skills/decision-roundtable/
├── SKILL.md                        # 主技能：铁律、模式、六步流程
└── references/
    ├── seat-catalog.md             # 席位目录与选席组合
    ├── model-routing.md            # 多模型盘点、画像与席位匹配
    ├── evidence-and-gates.md       # 证据等级、门禁与止损写法
    └── templates.md                # 开场/盲评/质询/决策卡/存档模板
examples/product-decision.md        # 完整示例跑通
docs/design-notes.md                # 设计说明
scripts/validate.py                 # 结构校验（frontmatter/必需章节）
tests/test_validate.py              # 校验器测试
```

## 校验

```bash
python3 scripts/validate.py
python3 -m pytest tests/ -q   # 可选
```

## License

MIT
