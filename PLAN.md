# 策士 (Academic CSO) — 学术策略官

> 对标 Sakana AI Marlin — Virtual CSO for Academic Research
> 当 AI 把执行力成本打下来后，比拼的是战略判断力

**Status**: 🏗️ v1.0 构建中  
**Tagline**: "选题之前，先选战场"

---

## Thesis

Sakana AI 的 Marlin 证明了：**长时自主战略分析 agent 有真实商业需求**。它在 2026 年 6 月以 SaaS 形式发布，300 名 beta 用户来自金融、咨询、企业战略部门，定价 ¥150,000-400,000/月。

Marlin 回答的问题："我们应该进入这个市场吗？""为什么竞争对手增长这么快？"

学术领域的等价问题同样真实且未被解决：
- "以我的能力组合，下一个 6 个月应该主攻什么方向？"
- "这个 niche 会被 scoop 吗？我应该现在进还是等？"
- "投在方向 A vs B vs C，哪个 ROI 最高？"

**AI 降低执行力成本 → 战略判断力成为科研人的核心稀缺资源。**

### 为什么是现在

1. **Marlin 验证了市场** — 企业愿意为战略 AI agent 付费
2. **学术界的执行力 AI 化正在发生** — lit review、hypothesis generation 已有成熟 agent
3. **但战略层空白** — 没人做"选题之前的战场选择"
4. **科研人的焦虑真实** — 博士生/PI 在方向选择上的试错成本极高（6-12 个月）

---

## 核心架构

### 五阶段自主战略分析

```
Phase 1: Profile Construction    → "我是谁，我能做什么"
Phase 2: Landscape Mapping       → "领域格局什么样"（对标 Marlin 的长时间自主检索）
Phase 3: Competitive Intelligence → "谁在做，他们有多快"
Phase 4: Niche Ranking           → "哪个空白是我能赢的"
Phase 5: Strategic Roadmap       → "怎么走，什么时候进/退"
```

### 对标 Marlin 的关键差异

| 维度 | Marlin (商业) | 策士 (学术) |
|------|-------------|-----------|
| 目标用户 | C-suite, 企业战略 | 博士生, PI, 研究组 |
| 输入 | 商业战略问题 | 研究者画像 + 学术战略问题 |
| 检索范围 | 市场数据, 行业报告 | arXiv/bioRxiv/PubMed/预印本 |
| 竞争分析 | 企业竞争对手 | 研究组竞争态势 |
| 输出 | 100+ 页报告 + 执行摘要 | 战略定位报告 + 路线图 |
| 定价 | ¥150,000-400,000/月 | 开源 (MIT) |
| 技术 | AB-MCTS + 多LLM | Hermes Agent + delegate_task 多agent并行 |

### 复用 Marlin 的架构思路，不照搬

- **AB-MCTS** 的核心思想 → 广度优先扫描 + 深度优先钻探 + 动态剪枝
- **多 LLM 协作** → delegate_task 并行启动多个分析 agent
- **长时间自主运行** → cron job + 中间检查点
- **结构化输出** → 标准化的五阶段报告模板

---

## 技术栈

- **Agent 框架**: Hermes Agent + academic-cso skill
- **多 Agent 并行**: delegate_task (conductor 模式)
- **文献检索**: web_search + web_extract (arXiv, bioRxiv, PubMed)
- **引擎代码**: Python 3.x (纯数据处理, 不依赖外部 API)
- **可视化**: Streamlit (战略仪表盘)
- **定时任务**: Hermes cron

---

## 与其他 Academic GStack 技能的协同

```
策士 (L4 战略)
  ├─→ lit-reviewer      "搜一下这个方向的文献"
  ├─→ hypothesis-generator "从文献提取可检验假说"
  ├─→ novelty-checker   "这个想法新颖吗？"
  ├─→ pi-reviewer       "这个方向值得投入吗？"
  ├─→ grant-scout        "有匹配的基金吗？"
  └─→ lab-strategist     "多项目怎么排期"
```

策士是 L4 层——它调用 L1-L3 的技能作为工具，但不替代它们。

---

## MVP 范围

### v1.0 (当前)

- [x] academic-cso skill (SKILL.md) — agent 行为定义
- [ ] Python 引擎代码 (5 模块) — Phase 1-5 的数据模型和分析逻辑
- [ ] Streamlit 仪表盘 — 交互式战略分析界面
- [ ] Cron 模板 — 月度战略 review 自动运行
- [ ] 首次实战 — 跑一次完整战略分析

### v1.1 (未来)

- [ ] 竞争者自动追踪（arXiv alert → 竞争者动态更新）
- [ ] 领域热度自动监测（趋势曲线）
- [ ] 多研究者对比（"我和竞争对手的能力对比"）
- [ ] 基金匹配引擎（grant-scout 集成）
- [ ] 历史决策回顾（"3 个月前推荐的 niche，现在怎么样了？"）

### 不做 (scope cut)

- ❌ 实时数据流（不是 Bloomberg Terminal）
- ❌ 自动实验设计（那是 method-designer 的活）
- ❌ 论文写作（那是 paper-drafter 的活）
- ❌ SaaS 化（开源项目，不做付费墙）

---

## 商业模式

开源 MIT。没有付费墙。

收入可能来自：
- 咨询服务（"帮你的实验室做一次战略分析"）
- 定制化 cron job 设置
- 企业版（带数据安全、私有部署）

但目前阶段：**先做到有用，再想赚钱。**

---

## 竞争格局

| 产品 | 定位 | 差异 |
|------|------|------|
| Sakana Marlin | 商业 CSO | 不做学术，¥150K+/月 |
| OpenAI Deep Research | 通用信息聚合 | 无战略判断层 |
| Elicit / Consensus | 文献搜索+摘要 | 无战略分析 |
| Semantic Scholar | 文献发现 | 无竞争情报 |
| **策士** | **学术战略 CSO** | **唯一做"选题决策"的** |

---

## 风险

1. **领域知识门槛** — AI 对具体学术领域的理解可能不够深 → 需要研究者 review 输出
2. **竞争情报滞后** — 预印本 ≠ 已发表，时间差可能误导 → 标注不确定性
3. **用户过高期望** — "AI 帮我选方向"听起来像魔法 → 明确标注"辅助决策，不是替代判断"
4. **文献幻觉** — LLM 可能编造论文 → 强制文献验证步骤

---

## Why Now

- Marlin 2026.06 刚发布，验证了战略 agent 的市场需求
- 学术 AI agent 生态正在成熟（lit-reviewer, hypothesis-generator 等已完成）
- 博士生的方向选择焦虑是真实痛点
- 开源 + MIT 许可 = 低门槛扩散

---

## Inspirations

- Sakana AI Marlin — Virtual CSO for business
- Google Co-Scientist (Nature 2026) — 多 agent 科学发现
- "The AI Scientist" (Lu et al., 2024) — 自动化科研流水线
- Alex Hormozi — "选 niche = 选战场"
