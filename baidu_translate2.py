import requests
import json
import os
import time


class BaiduTranslate2Node:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "from_translate": (
                    [
                        'auto', 'zh', 'en', 'cht', 'yue', 'wyw', 'jp', 'kor', 'fra', 'spa',
                        'th', 'ara', 'ru', 'pt', 'de', 'it', 'el', 'nl', 'pl', 'bul',
                        'est', 'dan', 'fin', 'cs', 'rom', 'slo', 'swe', 'hu', 'cht'
                    ],
                    {"default": "auto"},
                ),
                "to_translate": ([
                    'zh', 'en', 'cht', 'yue', 'wyw', 'jp', 'kor', 'fra', 'spa',
                    'th', 'ara', 'ru', 'pt', 'de', 'it', 'el', 'nl', 'pl', 'bul',
                    'est', 'dan', 'fin', 'cs', 'rom', 'slo', 'swe', 'hu'
                ], {"default": "en"}),
                "appid": ("STRING", {"multiline": False, "placeholder": "Input AppID"}),
                "api_key": ("STRING", {"multiline": False, "placeholder": "Input API Key"}),
                "text": ("STRING", {"multiline": True, "placeholder": "Input prompt"}),
            }
        }

    CATEGORY = "AI剑歌/BaiduTranslate"

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("text",)

    FUNCTION = "baidu_translate"

    def baidu_translate(self, from_translate, to_translate, text, appid, api_key):
        if not appid or not api_key:
            raise Exception("请提供 AppID 和 API Key！")

        url = "https://fanyi-api.baidu.com/ait/api/aiTextTranslate"
        
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        
        payload = {
            'appid': appid,
            'from': from_translate,
            'to': to_translate,
            'q': text
        }

        r = requests.post(url, json=payload, headers=headers)
        result = r.json()

        if 'error_code' in result:
            raise Exception(f"百度翻译API错误: 错误码 {result['error_code']} - {result.get('error_msg', '未知错误')}")

        if 'trans_result' in result and len(result['trans_result']) > 0:
            translated_text = result['trans_result'][0].get('dst', '')
            if not translated_text:
                raise Exception(f"百度翻译API返回空结果: {json.dumps(result, ensure_ascii=False)}")
        else:
            raise Exception(f"百度翻译API返回格式异常: {json.dumps(result, ensure_ascii=False)}")

        return (translated_text,)
