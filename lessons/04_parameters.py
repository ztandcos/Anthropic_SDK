from sdk_config import create_client, get_model


def main() -> None:
    client = create_client()

    response = client.messages.create(
        model=get_model(),
        max_tokens=200,
        temperature=0.2,
        messages=[
            {
                "role": "user",
                "content": "用三个要点说明学习 SDK 时应该先看哪些参数。",
            }
        ],
    )

    for block in response.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()
