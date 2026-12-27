# 科技与AI简报

Horizon 原生采集 + ChatGPT 云端定时总结。

- 仅关注科技和AI创作工具；每次精选3至5条，不含综合时事及财经。
- 使用固定版本 Horizon 的 `HorizonPipelineService.fetch_items` 收集最近24小时的公开新闻。
- `public/latest.json` 和 `public/latest.md` 仅包含公开标题、来源、时间和原文链接，不保存新闻全文、账户信息或登录令牌。
- GitHub Actions 负责采集；ChatGPT 现有定时任务负责阅读并核实来源、筛选总结和通知。
- 云端不调用 Horizon 的 AI 生成阶段，不需要把 Plus 登录令牌或 API 密钥上传到 GitHub。
- 本地 Horizon 的完整 AI 流程使用用户单独授权的 ChatGPT 套餐。

状态：已部署到 https://github.com/BLCKHND-01/horizon-news ，首次 GitHub Actions 手动运行成功。

北京时间：工作日14:15、周末09:15采集；ChatGPT现有任务分别于工作日15:00、周末10:00整理并发送。仓库公开已获用户确认。接入后的首次定时通知仍待实际运行验证。

GitHub Actions 的定时触发可能延迟，ChatGPT 通知须检查索引的生成时间；如果索引过期，应明确说明并查询当前来源，不能把旧新闻当成新消息。
