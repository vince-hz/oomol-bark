#region generated meta
import typing
import requests
import json

class Inputs(typing.TypedDict):
    device_key: str
    title: str
    body: str
    sound: typing.Literal["alarm", "anticipate", "bell", "birdsong", "bloom", "calypso", "chime", "choo", "circles", "complete", "hello", "input", "keys", "note", "popcorn", "pulse", "push", "shake", "sherbet", "silence", "sparkle", "spell", "suspense", "synth", "tape", "toast", "typewriters", "update"]
    redirect_url: str | None
    url: str | None
    icon: str | None
    level: typing.Literal["active", "timeSensitive", "passive", "critical"]
    copy_content: str | None
class Outputs(typing.TypedDict):
    result: typing.NotRequired[dict]
    message: typing.NotRequired[str]
#endregion

from oocana import Context

def main(params: Inputs, context: Context) -> Outputs:
    """
    发送 Bark 推送通知

    Args:
        params: 输入参数
        context: OOMOL 上下文对象

    Returns:
        API 响应结果和消息
    """
    device_key = params["device_key"]
    title = params["title"]

    # 构建 API URL - 支持自定义服务器
    if params.get("url"):
        # 使用自定义服务器
        api_url = f"{params['url'].rstrip('/')}/{device_key}"
    else:
        # 使用默认服务器
        api_url = f"https://api.day.app/{device_key}"

    # 构建请求数据
    data = {
        "title": title,
        "body": params.get("body", ""),
    }

    # 可选参数
    if params.get("redirect_url"):
        data["url"] = params["redirect_url"]
    if params.get("sound"):
        data["sound"] = params["sound"]
    if params.get("level"):
        data["level"] = params["level"]
    if params.get("icon"):
        data["icon"] = params["icon"]
    if params.get("copy_content"):
        data["copy"] = params["copy_content"]

    try:
        context.preview({
            "type": "json",
            "data": {
                "api_url": api_url,
                "request_data": data
            }
        })

        # 发送请求
        response = requests.post(api_url, json=data)
        response.raise_for_status()

        result = response.json()

        if result.get("code") == 200:
            message = f"通知发送成功: {result.get('message', 'Success')}"
        else:
            message = f"通知发送失败: {result.get('message', 'Unknown error')}"

        return {
            "result": result,
            "message": message
        }

    except requests.exceptions.RequestException as e:
        error_msg = f"请求失败: {str(e)}"
        context.preview({
            "type": "text",
            "data": error_msg
        })
        raise ValueError(error_msg)
    except json.JSONDecodeError as e:
        error_msg = f"响应解析失败: {str(e)}"
        context.preview({
            "type": "text",
            "data": error_msg
        })
        raise ValueError(error_msg)
    except Exception as e:
        error_msg = f"未知错误: {str(e)}"
        context.preview({
            "type": "text",
            "data": error_msg
        })
        raise ValueError(error_msg)