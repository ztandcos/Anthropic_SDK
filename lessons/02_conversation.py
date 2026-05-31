from sdk_config import create_client, get_model


def main() -> None:
    client = create_client()

    messages = [
        {
            "role": "user",
            "content": "我正在学习 Anthropic SDK。请先给我一个一句话鼓励。",
        },
        {
            "role": "assistant",
            "content": "你已经完成了最重要的一步：让代码真实跑起来。",
        },
        {
            "role": "user",
            "content": "现在请基于上一句，告诉我下一步应该重点理解什么。",
        },
    ]

    response = client.messages.create(
        model=get_model(),
        max_tokens=300,
        messages=messages,
    )

    for block in response.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()
