import gradio as gr
import random


# 1. State Management for the App
class SortingState:
    def __init__(self):
        self.steps = []
        self.index = -1


state = SortingState()


def generate_visual_bubbles(arr, comparing=None, swapping=False):
    """
    Abstraction: Converts list of numbers into floating bubbles.
    """
    if not arr: return "Enter numbers to release the bubbles."
    if comparing is None: comparing = []

    max_val = max([abs(x) for x in arr]) if arr else 1
    visual = "🫧 ASCENDING BUBBLE CHAMBER 🫧\n\n"

    # Chamber arranged from bottom to top
    display_range = range(len(arr) - 1, -1, -1)

    # Determine the whale's position (following the higher index of comparison)
    whale_target = comparing[1] if len(comparing) > 1 else -1

    for i in display_range:
        val = arr[i]
        mag = abs(val)
        is_neg = val < 0

        # Pattern Recognition: Determine bubble size
        if mag < 3:
            bubble_char = "◦"
        elif mag < 7:
            bubble_char = "○"
        elif mag < 15:
            bubble_char = "◯"
        else:
            bubble_char = "⬤"

        color_tag = "⚫" if is_neg else "🔵"
        indent = " " * (i * 2)
        whale_sprite = " 🐋" if i == whale_target else "   "

        status = ""
        if i in comparing:
            if swapping:
                if i == comparing[1]:
                    status = " ⬆️ ASCENDING"
                else:
                    status = " ✨"
            else:
                status = " 🔍 COMPARING"

        visual += f"{indent}{color_tag}{bubble_char} ({val}){status}{whale_sprite}\n"

    visual += "\n   ~~~~~~~~~~"
    return visual


def bubble_sort_logic(nums):
    arr = list(nums)
    n = len(arr)
    history = []

    history.append({
        "arr": list(arr),
        "comp": [],
        "swap": False,
        "msg": "The bubbles are released into the ocean."
    })

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            history.append({
                "arr": list(arr),
                "comp": [j, j + 1],
                "swap": False,
                "msg": f"Comparing {arr[j]} and {arr[j + 1]}. The whale investigates!"
            })

            if arr[j] > arr[j + 1]:
                larger_val = arr[j]
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                history.append({
                    "arr": list(arr),
                    "comp": [j, j + 1],
                    "swap": True,
                    "msg": f"Bubble {larger_val} is larger! It ascends through the water."
                })
            else:
                history.append({
                    "arr": list(arr),
                    "comp": [j, j + 1],
                    "swap": False,
                    "msg": f"{arr[j + 1]} is already higher. No movement required."
                })
        if not swapped: break

    history.append({
        "arr": list(arr),
        "comp": [],
        "swap": False,
        "msg": "Your list has been sorted by bubble sort."
    })
    return history


def start_btn_click(input_str):
    try:
        nums = [int(x.strip()) for x in input_str.replace(',', ' ').split() if x.strip()]
        if not nums:
            return "Error", "Input needed", gr.update(visible=False), gr.update(visible=False)

        state.steps = bubble_sort_logic(nums)
        state.index = 0

        step = state.steps[0]
        # Return 4 values to match the 4 outputs in the click handler
        return (
            generate_visual_bubbles(step["arr"]),
            step["msg"],
            gr.update(visible=True),  # Show controls
            gr.update(visible=False)  # Ensure GIF is hidden at start
        )
    except:
        return "ERROR", "Invalid input.", gr.update(visible=False), gr.update(visible=False)


def next_step_click():
    if state.index < len(state.steps) - 1:
        state.index += 1

    step = state.steps[state.index]
    is_finished = state.index == len(state.steps) - 1
    btn_label = "Continue Sort" if not is_finished else "Stable!"

    # Return 4 values to match the 4 outputs in the click handler
    return (
        generate_visual_bubbles(step["arr"], step["comp"], step["swap"]),
        step["msg"],
        gr.update(value=btn_label),
        gr.update(visible=is_finished)  # Show GIF only if finished
    )


# Gradio Interface
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🫧 Can A Whale Bubble Sort 🐋")
    gr.Markdown("Watch bubbles ascend based on size. Whaley the whale 🐋 follows the active comparison!")

    with gr.Row():
        with gr.Column(scale=1):
            nums_input = gr.Textbox(label="Bubble Weights", value="15, -5, 8, -2, 4")
            start_btn = gr.Button("Initialize Chamber", variant="primary")

            with gr.Group(visible=False) as controls:
                msg_box = gr.Markdown("### Ready...")
                next_btn = gr.Button("Next Step", variant="stop")

            celebration_gif = gr.Image(
                value="https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3N2Zpc2ZkeWlvM3N0dTFiZXg2cGVtc2dyMGhoeHlydHc4c285bXU5YSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/4LN6iUvWsS1boFTZyl/giphy.gif",
                label="Happy Whale!",
                visible=False,
                interactive=False
            )
        with gr.Column(scale=2):
            visual_output = gr.Code(label="The Chamber", language="markdown", interactive=False)

    # celebration gif hehe
    start_btn.click(
        start_btn_click,
        inputs=nums_input,
        outputs=[visual_output, msg_box, controls, celebration_gif]
    )

    next_btn.click(
        next_step_click,
        outputs=[visual_output, msg_box, next_btn, celebration_gif]
    )

if __name__ == "__main__":
    demo.launch()

    ## Ai disclaimer: Gemini Canva was used to develop code while ideas were plugged in. Interactive interface
    ## was the main objective for ai use