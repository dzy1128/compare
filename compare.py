class ResolutionCompareNode:
  
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "orig_width": ("INT", {"default": 512, "min": 1}),
                "orig_height": ("INT", {"default": 512, "min": 1}),
                "new_width": ("INT", {"default": 512, "min": 1}),
                "new_height": ("INT", {"default": 512, "min": 1}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("mode",)
    FUNCTION = "compare_resolution"
    CATEGORY = "utils"

    def compare_resolution(self, orig_width, orig_height, new_width, new_height):
        if orig_width - orig_height < 0 and new_width - new_height > 0: return ("letterbox",)
        if orig_width - orig_height > 0 and new_width - new_height < 0: return ("letterbox",)
        if orig_width < new_width or orig_height < new_height:
            return ("letterbox",)
        else:
            return ("fill",)

# 注册节点
NODE_CLASS_MAPPINGS = {
    "ResolutionCompareNode": ResolutionCompareNode
}
