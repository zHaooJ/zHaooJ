<img src="./assets/hello.svg" width="100%" alt="Hi, I'm zenghao · AI Agents · Backend · Open Source">

👋 我是 **zenghao**，写后端、做 AI Agent，也给 [DeerFlow](https://github.com/bytedance/deer-flow) 修并发问题。 &nbsp; ![主页浏览量](https://komarev.com/ghpvc/?username=zHaooJ&label=Profile+views&color=157e82&style=flat)

## 🧰 技术栈

<picture>
  <source media="(max-width: 600px)" srcset="./assets/skills-mobile.svg">
  <img width="100%" src="./assets/skills.svg" alt="语言 · Python、Java、TypeScript。后端 · FastAPI、Spring Boot、Redis。AI · MindSpore、MindNLP、Hugging Face、RAG、MCP。工具 · Docker、Git、GitHub、GitHub Actions、Linux。">
</picture>

## 🔭 我的项目

**[Open Source Scout](https://github.com/zHaooJ/open-source-scout-skill)** · [对话示例 ↗](https://github.com/zHaooJ/open-source-scout-skill/blob/main/examples/conversations.md)

找开源知识库时，你想搜到原文，还是直接得到带出处的回答？我写了一个 Agent Skill，先问清用途，再核对候选项目的功能、许可证和部署要求。

## 🛠️ 精选贡献

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/zHaooJ/zHaooJ/profile-assets/community-mobile.svg">
  <img width="100%" src="https://raw.githubusercontent.com/zHaooJ/zHaooJ/profile-assets/community.svg" alt="DeerFlow 已合并的 PR、OpenViking 提交的 PR、MindSpore 已验收任务与 MindNLP Wizard 合作项目">
</picture>

### 昇思 MindSpore 社区

**MindNLP Wizard 大模型合并引擎**<br>
[社区任务 #1821](https://gitcode.com/mindspore/community/issues/1821) · [协作 PR #2765](https://github.com/candle-org/MindAct/pull/2765) · [模型与评测 ↗](https://huggingface.co/chenjingshen/Llama3-8B-merge-biomed-wizard)

我和队友合作开发了 Wizard。它能直接合并同架构模型的权重，无需重新训练。我们在昇腾上用 DARE-TIES 合并了三个 Llama 3 8B 系列模型，并在 Hugging Face 发布了模型和评测结果。

我还提交了两个 PR，对应的三项任务均已通过社区导师验收。

- [PR #45](https://github.com/candle-org/applications/pull/45) **[BERT 情感分类](https://gitcode.com/mindspore/community/issues/1808)**。用 MindNLP 在 SST-2 数据集上训练 BERT 并预测文本情感。
- [PR #135](https://github.com/candle-org/orange-pi-mindspore/pull/135) **香橙派 AIpro 端侧推理**。利用图像描述和音频转写文本实现[阿拉伯语问答](https://gitcode.com/mindspore/community/issues/1730)，并用 `mindspore.mint` [重写 ViT 推理示例](https://gitcode.com/mindspore/community/issues/1764)。

### [DeerFlow](https://github.com/bytedance/deer-flow/pulls?q=is%3Apr+is%3Amerged+author%3AzHaooJ)

**请求迟迟不返回，究竟在等什么？** 下面是我修过的三个问题，相关 PR 均已合并。

- [#9641](https://github.com/bytedance/deer-flow/pull/9641) **等结束信号。** 生产者意外退出后，向 Redis 流补写 `END`，让所有客户端都能读到。
- [#9670](https://github.com/bytedance/deer-flow/pull/9670) **等 MCP 会话。** 创建任务在启动前被取消时，唤醒所有等待该会话的调用方。
- [#9827](https://github.com/bytedance/deer-flow/pull/9827) **等沙箱锁。** 清理任务改为异步等锁，给持锁任务留出线程，避免死锁。

### [OpenViking](https://github.com/volcengine/OpenViking/pulls?q=is%3Apr+author%3AzHaooJ)

我为 VikingDB 异步接口提交了两项修复。

- [#9954](https://github.com/volcengine/OpenViking/pull/9954) **区分查询和文档。** 异步请求传递 `input_type`，让模型按用途生成向量。
- [#9955](https://github.com/volcengine/OpenViking/pull/9955) **保留稀疏向量中的零值。** 解析时区分零值和缺失字段，保留第 0 维和零权重。

<!-- public-prs:start -->
<!-- public-prs:end -->

## 📊 GitHub 动态

<p>
<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/zHaooJ/zHaooJ/profile-assets/stats-mobile.svg">
  <img width="100%" src="https://raw.githubusercontent.com/zHaooJ/zHaooJ/profile-assets/stats.svg" alt="近一年提交次数、公开 PR、参与仓库、Issue、获星数，以及自有公开非 Fork 仓库的语言占比（不含主页仓库）">
</picture>
</p>

<p>
<picture>
  <source media="(max-width: 540px)" srcset="https://streak-stats.demolab.com?user=zHaooJ&amp;hide_border=true&amp;border_radius=14&amp;background=101D36&amp;stroke=32496A&amp;ring=FFB874&amp;fire=FF956C&amp;currStreakNum=FFF4DB&amp;sideNums=F0F6FF&amp;currStreakLabel=FFBC7B&amp;sideLabels=84DCCD&amp;dates=AEC3DE&amp;card_width=480&amp;card_height=168&amp;locale=zh_Hans">
  <img width="100%" alt="zHaooJ 的 GitHub 贡献总数、当前连续贡献天数和最长连续贡献天数" src="https://streak-stats.demolab.com?user=zHaooJ&amp;hide_border=true&amp;border_radius=14&amp;background=101D36&amp;stroke=32496A&amp;ring=FFB874&amp;fire=FF956C&amp;currStreakNum=FFF4DB&amp;sideNums=F0F6FF&amp;currStreakLabel=FFBC7B&amp;sideLabels=84DCCD&amp;dates=AEC3DE&amp;card_width=760&amp;card_height=176&amp;locale=zh_Hans">
</picture>
</p>

<p>
<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/zHaooJ/zHaooJ/profile-assets/activity-mobile.svg">
  <img width="100%" src="https://raw.githubusercontent.com/zHaooJ/zHaooJ/profile-assets/activity.svg" alt="过去 31 天的每日 GitHub 贡献次数和活跃天数">
</picture>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zHaooJ/zHaooJ/profile-assets/snake-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/zHaooJ/zHaooJ/profile-assets/snake.svg" alt="贪吃蛇沿着我的 GitHub 贡献日历移动">
</picture>
