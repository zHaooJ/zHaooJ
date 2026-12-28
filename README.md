<img src="./assets/hello.svg" width="100%" alt="Hi, I'm zHaooJ · AI Agents · Backend · Open Source">

👋 你好，我是 **zenghao**。我写后端，也做 AI Agent，最近在给 [DeerFlow](https://github.com/bytedance/deer-flow) 修并发问题。

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-162D47?style=flat&amp;logo=python&amp;logoColor=FFDA62">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-162D47?style=flat&amp;logo=fastapi&amp;logoColor=4FE3BC">
  <img alt="Java" src="https://img.shields.io/badge/Java-162D47?style=flat&amp;logo=openjdk&amp;logoColor=FFBB74">
  <img alt="Spring Boot" src="https://img.shields.io/badge/Spring_Boot-162D47?style=flat&amp;logo=springboot&amp;logoColor=94D879">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-162D47?style=flat&amp;logo=typescript&amp;logoColor=6ABAFF">
  <img alt="Redis" src="https://img.shields.io/badge/Redis-162D47?style=flat&amp;logo=redis&amp;logoColor=FF796B">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-162D47?style=flat&amp;logo=docker&amp;logoColor=58C5FD">
</p>

## 🔭 我的项目

**[Open Source Scout](https://github.com/zHaooJ/open-source-scout-skill)** · [对话示例 ↗](https://github.com/zHaooJ/open-source-scout-skill/blob/main/examples/conversations.md)

找开源知识库时，你想搜到原文，还是直接得到带出处的回答？我写了一个 Agent Skill，先问清用途，再核对候选项目的功能、许可证和部署要求。

**[小苏 · xiaoSu](https://github.com/zHaooJ/xiaoSu)** · [20 条评测用例 ↗](https://github.com/zHaooJ/xiaoSu/blob/main/evals/eval_cases.json)

小苏是一个能接入飞书和钉钉的企业 AI 助手 Demo。问年假有几天，它会查员工手册并附上出处。问上周有多少订单，它会调用模拟的订单接口。

## 🛠️ 开源贡献

**请求迟迟不返回，究竟在等什么？** 下面是我在 [DeerFlow](https://github.com/bytedance/deer-flow/pulls?q=is%3Apr+is%3Amerged+author%3AzHaooJ) 修过的三个问题，相关 PR 均已合并。

- [#9641](https://github.com/bytedance/deer-flow/pull/9641) **等结束信号。** 生产者意外退出后，向 Redis 流补写 `END`，让所有客户端都能读到。
- [#9670](https://github.com/bytedance/deer-flow/pull/9670) **等 MCP 会话。** 创建任务在启动前被取消时，唤醒所有等待该会话的调用方。
- [#9827](https://github.com/bytedance/deer-flow/pull/9827) **等沙箱锁。** 清理任务改为异步等锁，给持锁任务留出线程，避免死锁。

<picture>
  <source media="(max-width: 540px)" srcset="https://streak-stats.demolab.com?user=zHaooJ&amp;hide_border=true&amp;border_radius=14&amp;background=101D36&amp;stroke=32496A&amp;ring=FFB874&amp;fire=FF956C&amp;currStreakNum=FFF4DB&amp;sideNums=F0F6FF&amp;currStreakLabel=FFBC7B&amp;sideLabels=84DCCD&amp;dates=AEC3DE&amp;card_width=480&amp;card_height=168&amp;locale=zh_Hans">
  <img width="100%" alt="zHaooJ 的 GitHub 贡献总数、当前连续贡献天数和最长连续贡献天数" src="https://streak-stats.demolab.com?user=zHaooJ&amp;hide_border=true&amp;border_radius=14&amp;background=101D36&amp;stroke=32496A&amp;ring=FFB874&amp;fire=FF956C&amp;currStreakNum=FFF4DB&amp;sideNums=F0F6FF&amp;currStreakLabel=FFBC7B&amp;sideLabels=84DCCD&amp;dates=AEC3DE&amp;card_width=760&amp;card_height=176&amp;locale=zh_Hans">
</picture>
