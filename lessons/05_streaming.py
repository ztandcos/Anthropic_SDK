from sdk_config import create_client, get_model


def main() -> None:
    client = create_client()

    with client.messages.stream(
        model=get_model(),
        max_tokens=400,
        messages=[
            {
                "role": "user",
                "content": "请用五个短句解释什么是流式输出。",
            }
        ],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)

    print()


if __name__ == "__main__":
    main()
