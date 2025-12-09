import gradio as gr

def binary_search(nums, target):
    """
    Run binary search on a sorted list and return a list of steps.
    Each step is a dict with: nums, left, mid, right, message.
    """
    # Sort the input numbers so binary search is valid
    nums_sorted = sorted(nums)
    # This will store each step of the algorithm for visualization
    steps = []

    # Initial search boundaries
    left = 0
    right = len(nums_sorted) - 1

    # Repeat while the search interval is valid
    while left <= right:

        # Compute midpoint and value at midpoint
        mid = (left + right) // 2
        mid_val = nums_sorted[mid]

        # Record the current state of the search
        steps.append({
            "nums": nums_sorted,
            "left": left,
            "mid": mid,
            "right": right,
            "message": f"Checking index {mid} (value {mid_val}) "
                       f"with left = {left}, right = {right}."
        })

        # if we found the target at mid, record this final step and end the search
        if mid_val == target:
            steps.append({
                "nums": nums_sorted,
                "left": left,
                "mid": mid,
                "right": right,
                "message": f"Found target {target} at index {mid}."
            })
            # Stop and return all steps
            return steps

        # If the middle value is smaller than the target,
        # then the target must be on the right side of mid
        if mid_val < target:
            steps.append({
                "nums": nums_sorted,
                "left": left,
                "mid": mid,
                "right": right,
                "message": f"{mid_val} is less than {target}, "
                           "so the search moves to the right half."
            })
            # Move the left boundary to just after mid to search the right half
            left = mid + 1

        # If the middle value is larger than the target,
        # then the target must be on the left side of mid
        else:
            steps.append({
                "nums": nums_sorted,
                "left": left,
                "mid": mid,
                "right": right,
                "message": f"{mid_val} is greater than {target}, "
                           "so the search moves to the left half."
            })
            # Move the right boundary to just before mid to search the left half
            right = mid - 1

    # If we finish the loop without returning, it means the target was not found
    steps.append({
        "nums": nums_sorted,
        "left": 0,
        "mid": None,
        "right": len(nums_sorted) - 1,
        "message": f"Target {target} was not found in the list."
    })

    # Return all the recorded steps so they can be shown in the visualization
    return steps

# This function takes one recorded step and turns it into HTML
# so we can display the array as colored boxes.
def render_step_html(step):
    """
    Turn one step into an HTML row of colored boxes.
    """

    # Read the data for this step
    nums = step["nums"]
    left = step["left"]
    mid = step["mid"]
    right = step["right"]

    # This list will store the HTML boxes for each number
    boxes = []
    for i, val in enumerate(nums):
	# Default color: outside the current search range
        bg = "#dddddd"  
        
        # If this index is between left and right, it is in the current search range            
        if left <= i <= right:
            bg = "#a8c5ff"   
        # If this index is the current middle index, highlight it differently       
        if mid is not None and i == mid:
            bg = "#78d478"          

        # Create one box for this value with the chosen background color
        box_html = (
            f"<div style='display:inline-block;"
            f"min-width:40px;padding:8px;margin:4px;"
            f"text-align:center;border-radius:6px;"
            f"border:1px solid #444;background:{bg};'>"
            f"{val}</div>"
        )
        boxes.append(box_html)
    
    # Join all the boxes into a single row
    row = "".join(boxes)

    # Now we build the row of labels (L, M, R) under the boxes
    labels = []
    for i in range(len(nums)):
        label = ""
        # Mark where the left pointer is
        if i == left:
            label = "L"
        # Mark where the mid pointer is (may combine with L or R)
        if mid is not None and i == mid:
            label = "M" if label == "" else label + "/M"
        # Mark where the right pointer is
        if i == right:
            label = "R" if label == "" else label + "/R"

        # Create a small label box for this index
        labels.append(
            f"<div style='display:inline-block;"
            f"min-width:40px;padding:0;margin:4px;"
            f"text-align:center;font-size:12px;color:#333;'>"
            f"{label}</div>"
        )
    # Join all the labels into one row
    label_row = "".join(labels)

    # Put the boxes and labels together in a simple HTML container
    html = (
        "<div style='font-family:system-ui;'>"
        "<div style='margin-bottom:4px;'>"
        + row +
        "</div>"
        "<div>"
        + label_row +
        "</div>"
        "</div>"
    )
    # Return the HTML string to be shown in the Gradio interface
    return html

# This function is called when the user clicks the "Run Binary Search" button
def run_search(nums_str, target_str):

    # Remove any extra spaces at the start or end of the inputs
    nums_str = nums_str.strip()
    target_str = target_str.strip()

    # If the user did not enter any numbers, show an error message
    if not nums_str:
        return [], gr.update(value=1, minimum=1, maximum=1), \
            "<p>Please enter a list of numbers.</p>", "Please enter a list of numbers."

    # If the user did not enter a target, show an error message
    if not target_str:
        return [], gr.update(value=1, minimum=1, maximum=1), \
            "<p>Please enter a target value.</p>", "Please enter a target value."

    # Try to convert the numbers input into a list of integers
    try:
        # Allow both spaces and commas between numbers
        parts = nums_str.replace(",", " ").split()
        nums = [int(x) for x in parts]
    except ValueError:
        # If conversion fails, tell the user that all entries must be integers
        return [], gr.update(value=1, minimum=1, maximum=1), \
            "<p>All numbers must be integers (e.g., 1 3 5 7).</p>", \
            "All numbers must be integers."

    # Try to convert the target input into an integer
    try:
        target = int(target_str)
    except ValueError:
        # If conversion fails, show an error about the target
        return [], gr.update(value=1, minimum=1, maximum=1), \
            "<p>The target must be an integer.</p>", "The target must be an integer."

    # Run binary search to get the full list of steps
    steps = binary_search(nums, target)
    max_step = len(steps)

    # Prepare the visualization and explanation for the first step
    first_html = render_step_html(steps[0])
    first_msg = steps[0]["message"]

    # Set up the slider so it can move from step 1 to the last step
    slider_update = gr.update(value=1, minimum=1, maximum=max_step, step=1)

    return steps, slider_update, first_html, first_msg


def update_step(steps, step_index):
    """
    Given the full list of steps and a 1-based step index,
    return HTML and message for that step.
    """
    if not steps:
        return "<p>No steps yet. Run a search first.</p>", ""

    idx = int(step_index) - 1
    idx = max(0, min(idx, len(steps) - 1))  # clamp to valid range

    step = steps[idx]
    return render_step_html(step), step["message"]

with gr.Blocks() as demo:
    gr.Markdown(
        "## Binary Search Visualization\n"
        "Enter a list of integers and a target. The app will show how "
        "binary search narrows down the range step by step."
    )

    with gr.Row():
        nums_input = gr.Textbox(
            label="Numbers (sorted or unsorted; they will be sorted)",
            placeholder="Example: 1 3 5 7 9",
        )
        target_input = gr.Textbox(
            label="Target",
            placeholder="Example: 7",
        )

    # Button that starts the binary search when clicked
    run_button = gr.Button("Run Binary Search")

    # Hidden state to store the full list of steps across interactions
    steps_state = gr.State([])

    # Slider starts with 1–1, update min/max after running the search
    step_slider = gr.Slider(
        minimum=1,
        maximum=1,
        value=1,
        step=1,
        label="Step",
        interactive=True,
    )

    # HTML area to show the colored boxes visualization
    viz_html = gr.HTML()
    # Textbox to show the explanation for the current step
    msg_box = gr.Textbox(label="Explanation", interactive=False)

    # When the user clicks the button, run the search and update everything
    run_button.click(
        fn=run_search,
        inputs=[nums_input, target_input],
        outputs=[steps_state, step_slider, viz_html, msg_box],
    )

    # When the user moves the slider, update the visualization to that step
    step_slider.change(
        fn=update_step,
        inputs=[steps_state, step_slider],
        outputs=[viz_html, msg_box],
    )

# Start the Gradio app when this file is run
if __name__ == "__main__":
    demo.launch()
