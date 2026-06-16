# 策士 (Academic CSO) 月度战略 Review — Cron Job 模板

## 安装

在 Hermes Agent 中运行：

```
hermes cron create \
  --name "策士月度战略Review" \
  --schedule "0 9 1 * *" \
  --prompt "运行 academic-cso 完整五阶段战略分析。以当前所有活跃项目为背景，检索最新领域动态，更新竞争情报，重新排名niche，输出战略报告。用中文输出。" \
  --skills academic-cso,lit-reviewer,pi-reviewer,hypothesis-generator,grant-scout \
  --model deepseek-v4-pro
```

## 触发条件

- **定期**: 每月1号 9:00 AM
- **事件触发**（手动）: 
  - 竞争者发表相关工作
  - 收到审稿意见
  - 新合作机会出现
  - 基金申请截止前

## 手动触发

```
hermes cron run <job_id>
```

或在 Hermes 对话中说：`/cso` 或 "帮我做一次战略review"

## 输出

- 战略定位报告（Markdown，20-50页）
- 可选：执行摘要 Slack/Telegram 推送

## 注意事项

- 首次运行会花费较长时间（大量web_search调用）
- 建议在服务器/后台运行（而非桌面端阻塞）
- 输出需要你review——AI的战略判断需要你的领域知识验证
- 竞争者情报可能有时滞——预印本 ≠ 已发表，需标注不确定性
