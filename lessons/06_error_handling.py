from anthropic import APIConnectionError, APIStatusError, APITimeoutError

from sdk_config import create_client, get_model


def main() -> None:
    client = create_client()

    try:
        response = client.messages.create(
            model=get_model(),
            max_tokens=200,
            messages=[
                {
                    "role": "user",
                    "content": "请用一句话说明为什么 API 调用需要错误处理。",
                }
            ],
        )
    except APITimeoutError:
        print("请求超时：可以稍后重试，或调大 timeout。")
    except APIConnectionError:
        print("连接失败：请检查网络、base_url 或第三方服务状态。")
    except APIStatusError as exc:
        print(f"服务返回错误状态码：{exc.status_code}")
        print(exc.response.text)
    else:
        for block in response.content:
            if block.type == "text":
                print(block.text)


if __name__ == "__main__":
    main()
