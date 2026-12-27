# 科技与大事新闻雷达

Horizon 原生采集 + ChatGPT 云端定时总结。

- 关注科技、AI创作工具，以及国内外重大事件；不设财经栏目。
- 使用固定版本 Horizon 的 `HorizonPipelineService.fetch_items` 收集最近24小时的公开新闻。
- `public/latest.json` 和 `public/latest.md` 仅包含公开标题、来源、时间和原文链接，不保存新闻全文、账户信息或登录令牌。
- GitHub Actions 负责采集；ChatGPT 现有定时任务负责阅读并核实来源、筛选总结和通知。
- 云端不调用 Horizon 的 AI 生成阶段，不需要把 Plus 登录令牌或 API 密钥上传到 GitHub。
- 本地 Horizon 的完整 AI 流程使用用户单独授权的 ChatGPT 套餐。

状态：部署准备包。尚未发布到 GitHub，尚未启用云端定时。

发布前需确认目标 GitHub 账号和仓库可见性。工作流只应在用户自己的仓库运行；不得把配置提交给上游项目。

GitHub Actions 的定时触发可能延迟，ChatGPT 通知须检查索引的生成时间；如果索引过期，应明确说明并查询当前来源，不能把旧新闻当成新消息。
