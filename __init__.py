from .baidu_translate import BaiduTranslateNode

NODE_CLASS_MAPPINGS = {
    "BaiduTranslate": BaiduTranslateNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BaiduTranslate": "Baidu Translate"
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
