# 🎯 策士 — 学术策略官

> **对标 Sakana AI Marlin — Virtual CSO for Academic Research**
> AI 把执行力成本打下来后，战略判断力成为稀缺资源。

**Tagline**: 选题之前，先选战场。

---

## 策士是什么？

策士是一个**自主学术战略 agent**——对标 Sakana AI 的 Marlin（Virtual CSO for business），做学术版。

它回答每个研究者面对、但没有 AI 工具回答的问题：
**"以我的能力组合、当前领域格局和竞争态势——我接下来应该主攻什么方向？"**

### 为什么需要策士？

AI agent 已经能做文献综述、假说生成、甚至论文初稿。执行力在被 commoditize。剩下的稀缺资源：
- **Niche 选择**——哪个问题值得投入 6 个月？
- **竞争时机**——会不会被 scoop？
- **能力-策略匹配**——凭什么你能赢？

---

## 快速开始

```bash
# 克隆
git clone https://github.com/SpencerRaw/academic-cso.git
cd academic-cso

# 安装
pip install -r requirements.txt

# 运行 Streamlit 仪表盘
PYTHONPATH=src streamlit run app/streamlit_app.py
```

### 作为 Hermes Agent Skill 使用

```bash
# 安装 skill
hermes skills install https://github.com/SpencerRaw/academic-cso

# 运行战略分析
# 在 Hermes 对话中: "/cso" 或 "帮我做一次学术战略分析"

# 设置月度自动review
hermes cron create \
  --name "策士月度战略Review" \
  --schedule "0 9 1 * *" \
  --prompt "运行 academic-cso 完整五阶段分析" \
  --skills academic-cso,lit-reviewer,pi-reviewer
```

---

## 五阶段分析流程

```
Phase 1: 画像   → "我是谁，我能做什么"
Phase 2: 格局   → "领域里有什么、什么在涨"（对标 Marlin 的长时间自主检索）
Phase 3: 竞争   → "谁在做，他们有多快"
Phase 4: Niche  → "哪个空白是我能赢的"
Phase 5: 路线图 → "怎么走，什么时候进/退"
```

---

## 与 Academic GStack 的协同

策士是 **L4 战略层**：

```
策士 (L4 战略) — "我应该做什么方向？"
  ├─→ lit-reviewer      (L1) — 文献检索
  ├─→ hypothesis-gen    (L2) — 假说提取
  ├─→ novelty-checker   (L2) — 新颖性验证
  ├─→ pi-reviewer       (L3) — 课题评估
  ├─→ grant-scout       (L2) — 基金匹配
  └─→ lab-strategist    (L3) — 多项目调度
```

---

## Marlin vs 策士

| | Marlin (Sakana AI) | 策士 |
|---|---|---|
| **对象** | 企业 C-suite | 博士生、PI、研究组 |
| **输入** | 商业战略问题 | 研究者画像 + 学术战略问题 |
| **检索** | 市场数据、行业报告 | arXiv、bioRxiv、PubMed |
| **竞争** | 企业竞争对手 | 研究组 |
| **输出** | 100+ 页报告 + 摘要 | 战略定位报告 + 路线图 |
| **定价** | ¥15-40万/月 | 开源 MIT |
| **时长** | ~8小时自主运行 | 可配置（分钟到小时） |

---

## 路线图

- [x] v1.0: 核心 skill + 引擎 + Streamlit 仪表盘
- [ ] v1.1: 竞争者自动追踪（arXiv alert）
- [ ] v1.2: 领域热度趋势监测
- [ ] v1.3: 多研究者对比分析
- [ ] v2.0: 历史决策回顾（"3个月前推荐的 niche 现在怎么样了？"）

---

## License

MIT

---

## 灵感来源

- [Sakana AI Marlin](https://sakana.ai/marlin/) — Virtual CSO for business
- [Google Co-Scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/) (Nature 2026)
- "The AI Scientist" (Lu et al., 2024)
