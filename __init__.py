from .baidu_translate import BaiduTranslateNode
from .baidu_translate2 import BaiduTranslate2Node

NODE_CLASS_MAPPINGS = {
    "BaiduTranslate": BaiduTranslateNode,
    "BaiduTranslate2": BaiduTranslate2Node
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BaiduTranslate": "Baidu Translate (AI开放平台)",
    "BaiduTranslate2": "Baidu Translate 2 (翻译API平台)"
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
