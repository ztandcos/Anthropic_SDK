from sdk_config import create_client, get_model


def main() -> None:
    client = create_client()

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

    for block in message.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()
