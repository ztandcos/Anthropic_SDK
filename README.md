# Anthropic SDK 学习项目

这是一个从零学习 Anthropic Python SDK 的小项目。每一课都是一个可以直接运行的 Python 文件，目标只有一个：学会用 SDK 调用模型。

## 学习路线

建议按顺序学习，不要跳。每一课先运行，再看代码。

1. `lessons/01_quickstart.py`：第一次调用模型，理解 `client.messages.create()`
2. `lessons/02_conversation.py`：理解多轮对话里的 `messages`
3. `lessons/03_system_prompt.py`：理解 `system` 提示词
4. `lessons/04_parameters.py`：理解常用参数 `model`、`max_tokens`、`temperature`
5. `lessons/05_streaming.py`：理解流式输出 streaming
6. `lessons/06_error_handling.py`：理解 API 调用中的错误处理

公共配置在 `lessons/sdk_config.py`，负责读取 `.env` 并创建 SDK 客户端。

## 准备 API 配置

这个项目支持第三方 Anthropic-compatible API 地址。请编辑 `.env`：

```env
ANTHROPIC_API_KEY=你的_api_key
ANTHROPIC_BASE_URL=你的第三方_api_base_url
ANTHROPIC_MODEL=mimo
```

`.env` 已经加入 `.gitignore`，不要把真实 key 提交到 git。

## 运行第一课

```bash
python3 lessons/01_quickstart.py
```

如果还没有设置 `ANTHROPIC_API_KEY`，脚本会提示你先设置。

如果你的第三方服务要求完整路径，请把 `ANTHROPIC_BASE_URL` 写成服务商文档要求的地址。

## 第一课：快速调用

运行：

```bash
python3 lessons/01_quickstart.py
```

重点看这几行：

```python
message = client.messages.create(
    model=get_model(),
    max_tokens=300,
    messages=[
        {
            "role": "user",
            "content": "请用三句话解释 Anthropic SDK 是什么。",
        }
    ],
)
```

你需要理解：

- `client.messages.create()` 表示发起一次模型调用。
- `model` 来自 `.env` 里的 `ANTHROPIC_MODEL`，你这里是 `mimo`。
- `max_tokens` 控制这次最多生成多少 token。
- `messages` 是对话消息列表，最少需要一条 `user` 消息。

## 第二课：多轮对话

运行：

```bash
python3 lessons/02_conversation.py
```

这一课要理解：SDK 不会自动记忆上一轮。你要把历史对话放进 `messages` 里，再一起发给模型。

## 第三课：系统提示词

运行：

```bash
python3 lessons/03_system_prompt.py
```

这一课要理解：`system` 用来设定模型的回答风格、角色和边界；`messages` 里放用户实际问题。

## 第四课：常用参数

运行：

```bash
python3 lessons/04_parameters.py
```

这一课先记住三个参数：

- `model`：调用哪个模型。
- `max_tokens`：最多生成多少内容。
- `temperature`：回答的随机程度，越低越稳定。

## 第五课：流式输出

运行：

```bash
python3 lessons/05_streaming.py
```

普通调用会等模型完整生成后一次性返回；流式输出会边生成边打印，更适合聊天界面。

## 第六课：错误处理

运行：

```bash
python3 lessons/06_error_handling.py
```

真实项目里 API 调用可能失败，所以要处理超时、连接失败、状态码错误等情况。
