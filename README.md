# Decision Roundtable · 决策圆桌

**一个议题，一张决策卡。**

证据门禁型多席位决策评审 Skill：按职责设席（客户/产品/架构/交付/成本/
风险/评测/运营），先独立盲评防锚定，再交叉质询拆假设，分歧按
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
    A[决策契约<br/>选项/约束/可逆性/成功标准] --> B[按职责设席<br/>每席守一个指标]
    B --> C[盲评<br/>独立结论+改判条件]
    C --> D[交叉质询<br/>钢人化后攻前提]
    D --> E[分歧地图<br/>事实/价值/预测]
    E --> F[决策卡<br/>排序/P0·P1/门禁/止损]
    F --> G[用户拍板 A/B/C]
```

## 核心机制

- **职责席位**：席位是责任不是人设。不扮名人、不写 MBTI、不编名言。
- **盲评先行**：每席先独立结论（含「什么证据能让我改判」），再看别人；
  有并行子代理/多模型时并行分发。
- **证据等级 E0–E3**：实测/可靠二手/经验推断/猜测。结论置信度
  不得高于最弱关键证据。
- **分歧三分类**：事实之争查证，价值之争用户拍板，预测之争小实验验证。
- **异议保留**：少数派最强反对意见原文进决策卡，不被共识吞掉。
- **决策卡落地**：推荐排序、P0/P1、负责人、可判定门禁、止损线、复盘日期。

## 模式

| 模式 | 席位 | 适用 |
| --- | --- | --- |
| `quick` 快速 | 3 | 小决策、二选一 |
| `standard` 标准（默认） | 4–5 | 产品/工程/商业方案评审 |
| `deep` 深度 | 5–7 + 查证 | 不可逆、高成本决策 |
| `red-team` 红队 | 3–5 | 上线前、发布前、对外承诺前 |

## 安装

把 `skills/decision-roundtable/` 复制到你的 Agent 技能目录：

```bash
git clone https://github.com/xiyangsuna/decision-roundtable.git
cp -r decision-roundtable/skills/decision-roundtable ~/.claude/skills/
# 或 Codex / 其他支持 SKILL.md 的 Agent 对应目录
```

## 使用

```text
决策圆桌：下个版本先做团队协作还是离线模式？
圆桌评审一下这个技术选型方案
帮我拍板：副业先做闲鱼还是先做公众号？
用红队模式过一遍上线方案
```

节奏指令：`继续` / `深挖 X` / `加一席 X` / `查证 X` / `拍板 A` / `止`

完整示例见 [examples/product-decision.md](examples/product-decision.md)。

## 仓库结构

```text
skills/decision-roundtable/
├── SKILL.md                        # 主技能：铁律、模式、六步流程
└── references/
    ├── seat-catalog.md             # 席位目录与选席组合
    ├── evidence-and-gates.md       # 证据等级、门禁与止损写法
    └── templates.md                # 开场/盲评/质询/决策卡/存档模板
examples/product-decision.md        # 完整示例跑通
docs/design-notes.md                # 设计说明与原创性对照
scripts/validate.py                 # 结构校验（frontmatter/必需章节）
tests/test_validate.py              # 校验器测试
```

## 设计来源与致谢

结构方法论受 [lijigang/ljg-roundtable](https://github.com/lijigang/ljg-skills/tree/master/skills/ljg-roundtable)
（MIT）启发：主持人元认知角色、定义先行、发言回应前文、结构图收束、
用户指令控节奏。本项目将其从「思想探索型圆桌」原创改造为
「决策执行型圆桌」——职责席位替代真实人物，盲评与证据门禁替代
人物思想体系，决策卡替代全文存档。对照表见
[docs/design-notes.md](docs/design-notes.md)。

## 校验

```bash
python3 scripts/validate.py
python3 -m pytest tests/ -q   # 可选
```

## License

MIT
