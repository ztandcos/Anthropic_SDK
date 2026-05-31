from sdk_config import create_client, get_model


def main() -> None:
    client = create_client()

    response = client.messages.create(
        model=get_model(),
        max_tokens=300,
        system="你是一位耐心的 Python SDK 老师，回答要短、清楚、适合初学者。",
        messages=[
            {
                "role": "user",
                "content": "请解释 max_tokens 是什么。",
            }
        ],
    )

    for block in response.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()
