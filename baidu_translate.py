import requests
import json
import os
import time


class BaiduTranslateNode:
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
                "api_key": ("STRING", {"multiline": False, "placeholder": "Input API Key"}),
                "secret_key": ("STRING", {"multiline": False, "placeholder": "Input Secret Key"}),
                "text": ("STRING", {"multiline": True, "placeholder": "Input prompt"}),
            }
        }

    CATEGORY = "AI剑歌/BaiduTranslate"

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("text",)

    FUNCTION = "baidu_translate"

    def get_token_cache_path(self):
        return os.path.join(os.path.dirname(__file__), 'baidu_token_cache.json')

    def load_cached_token(self, api_key):
        cache_path = self.get_token_cache_path()
        if not os.path.exists(cache_path):
            return None
        
        try:
            with open(cache_path, 'r', encoding='utf-8') as f:
                cache = json.load(f)
            
            if cache.get('api_key') != api_key:
                return None
            
            token = cache.get('access_token')
            timestamp = cache.get('timestamp')
            
            if not token or not timestamp:
                return None
            
            days_passed = (time.time() - timestamp) / (24 * 60 * 60)
            if days_passed > 29:
                return None
            
            return token
        except:
            return None

    def save_token_cache(self, api_key, access_token):
        cache_path = self.get_token_cache_path()
        cache = {
            'api_key': api_key,
            'access_token': access_token,
            'timestamp': time.time()
        }
        try:
            with open(cache_path, 'w', encoding='utf-8') as f:
                json.dump(cache, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存token缓存失败: {e}")

    def get_access_token(self, api_key, secret_key):
        cached_token = self.load_cached_token(api_key)
        if cached_token:
            return cached_token
        
        url = f"https://aip.baidubce.com/oauth/2.0/token?grant_type=client_credentials&client_id={api_key}&client_secret={secret_key}"
        headers = {'Content-Type': 'application/json', 'Accept': 'application/json'}
        
        r = requests.post(url, headers=headers, data="")
        result = r.json()
        
        if 'error' in result:
            raise Exception(f"获取Access Token失败: {result['error']} - {result.get('error_description', '未知错误')}\n请检查 API Key 和 Secret Key 是否正确！")
        
        if 'access_token' not in result:
            raise Exception(f"获取Access Token失败，返回格式异常: {json.dumps(result, ensure_ascii=False)}")
        
        access_token = result['access_token']
        self.save_token_cache(api_key, access_token)
        return access_token

    def baidu_translate(self, from_translate, to_translate, text, api_key, secret_key):
        if not api_key or not secret_key:
            raise Exception("请提供 API Key 和 Secret Key！")
        
        token = self.get_access_token(api_key, secret_key)
        
        url = 'https://aip.baidubce.com/rpc/2.0/mt/texttrans/v1?access_token=' + token
        headers = {'Content-Type': 'application/json'}
        payload = {'q': text, 'from': from_translate, 'to': to_translate, 'termIds': ''}
        
        r = requests.post(url, json=payload, headers=headers)
        result = r.json()
        
        if 'error_code' in result:
            raise Exception(f"百度翻译API错误: 错误码 {result['error_code']} - {result.get('error_msg', '未知错误')}")
        
        if 'result' in result and 'trans_result' in result['result'] and len(result['result']['trans_result']) > 0:
            translated_text = result['result']['trans_result'][0]['dst']
        else:
            raise Exception(f"百度翻译API返回格式异常: {json.dumps(result, ensure_ascii=False)}")
        
        return (translated_text,)
