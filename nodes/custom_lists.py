import os
from . import utils

# Prompt Composer Custom Lists
class PromptComposerCustomLists:
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("text_out",)
    FUNCTION = "generatePrompt"
    CATEGORY = "AI WizArt/Prompt Composer Tools"

    generatePrompt = utils.generate_prompt
    custom_lists  = {}
      
    @classmethod
    def initialize(cls, script_dir: str) -> None:
        custom_lists_path = os.path.join(script_dir, "custom-lists")
        cls.custom_lists = utils.custom_lists(custom_lists_path)

    @classmethod
    def INPUT_TYPES(s):
        return {
            "optional": {
                "text_in_opt": ("STRING", {"forceInput": True}),
            },
            "required": s.custom_lists
        }