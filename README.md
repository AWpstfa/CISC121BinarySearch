---
title: CISC121BinarySearch
emoji: 📈
colorFrom: purple
colorTo: red
sdk: gradio
sdk_version: 6.0.2
app_file: app.py
pinned: false
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference

Binary Search Visualization

Test/demo:

![Test 1 - step 1](Images/image.png)
![Test 1 - step 2](Images/image1.png)
![Test 1 - step 3](Images/image2.png)
![Test 1 - step 4](Images/image3.png)
![Test 1 - step 5](Images/image4.png)
![Test 1 - step 6](Images/image5.png)

To verify the correctness and reliability of the binary search visualizer, I tested the application using a wide range of input scenarios, including both standard and edge cases. I first confirmed that the algorithm behaved correctly when the target was located at the beginning, middle, and end of the list, ensuring that every branch of the control flow executed as intended, including moving left, moving right, and identifying a successful match at the midpoint. I also tested cases where the target did not exist in the array, and the visualizer stepped through the entire narrowing process before reporting that the value was not found. To evaluate robustness, I provided unsorted input to confirm that the built-in sorting produced the correct search order, and I used lists containing duplicate values to ensure that the midpoint logic remained consistent. I then validated that the interface handled invalid input gracefully, such as empty fields, non-integer entries, and incorrectly formatted number lists, all of which triggered clear, appropriate error messages rather than causing the program to fail. I further tested very small inputs, such as arrays with only 1 or 2 elements, to ensure that the slider, index labels, and visual output still appeared correctly. Across all tests, the visualizer consistently updated the slider bounds, displayed each step in the correct sequence, and produced clear explanations that matched the expected behavior of binary search. These results show that the implementation is stable, accurate, and ready for use.

Problem Breakdown & Computational Thinking:

Choose algorithm: Binary Search

Why: I chose binary search because it is a classic, efficient searching algorithm that repeatedly halves the search range. It’s simple to implement, easy to visualize step by step, and clearly demonstrates how algorithm design can reduce work from O(n) to O(log n).

Decomposition:

The binary search problem requires determining whether a target value appears in a sorted array and, if it does, identifying the index where it occurs. A less efficient approach would scan the array element by element, but this becomes slow as the list grows. Instead, binary search repeatedly divides the remaining interval in half. To carry out this process, we keep track of two boundaries that represent the current search range. At each step, we compute a midpoint and compare the value at that position with the target. If the midpoint matches the target, the search ends immediately. Otherwise, the algorithm discards the half of the interval where the target cannot exist. These smaller actions, sorting the input, maintaining boundaries, computing the midpoint, performing a comparison, and narrowing the interval, form the essential steps of the algorithm.

Pattern Recognition:

There is a consistent pattern in how binary search reduces the problem size. Each iteration follows the same structure of locating the midpoint, comparing it to the target, and removing half of the remaining possibilities. This produces a predictable rhythm where the active range shrinks on every step, showing a clear path toward convergence. As the interval becomes smaller, the algorithm moves closer to determining whether the target exists. This repeated halving of the range captures the logarithmic behavior that defines binary search and makes it efficient. When visualized, this pattern becomes even clearer, as the highlighted portion of the array steadily contracts toward the final answer.

Abstraction:

We treat the problem as a high-level decision process operating on a sorted list of numbers. The algorithm does not rely on any details beyond the ordering of the values. Lower-level aspects, such as how numbers are stored in memory or how arithmetic is implemented, are hidden from the user. Instead, only the essential elements are shown: the current boundaries of the search range, the midpoint index, and the comparison result at that step. The Gradio interface uses color to emphasize these abstract ideas, allowing the user to focus on the reasoning behind each decision rather than the internal mechanics of Python. This makes the algorithm easier to understand and presents the logic in a clean and accessible way.

Algorithm Design:

The algorithm receives a list of integers and a target value. The list is sorted first to ensure that binary search works correctly. The search then begins with the boundaries set to the first and last indices of the list. While the boundaries remain valid, the midpoint is computed and its value retrieved. If the midpoint value matches the target, the algorithm reports success. If the midpoint value is smaller than the target, the lower boundary moves upward to eliminate the left half of the list. If the midpoint value is larger, the upper boundary shifts downward to eliminate the right half. These operations repeat until the search completes. Because each step discards half of the remaining interval, the algorithm runs in logarithmic time and uses constant additional memory. The visualization reflects each stage of this reasoning process, showing the values, the active range, the midpoint, and the accompanying explanation.

Discussion:

Binary search works entirely with simple integer indices and comparisons, and it requires no extra data structures. Its efficiency comes from the logical structure of repeatedly narrowing the interval rather than scanning each element. This makes the algorithm both powerful and easy to explain. The step-by-step visualization highlights how the algorithm reduces the problem size and reaches a conclusion through clear decisions. By exposing only the key logical transitions and concealing unnecessary implementation details, the visualization offers a straightforward demonstration of how algorithmic thinking leads to efficient solutions.

Flowchart:

![Flowchart](Images/image6.png)

Steps to run:

1.Click the link to open the visualization in the browser
2.Enter a list of numbers and target value
3.Press Run Binary Search to generate the step by step visualization
4.Move the slider to view how the search range changes at each step

Hugging Face Link:

https://huggingface.co/spaces/AW123456789/CISC121BinarySearch

Author & Acknowledgement:

This app is created by Alicia Wang as a project for CISC 121. All core algorithm understanding, decomposition, computational-thinking analysis, and design decisions were completed independently.

To support the implementation process, I referenced course materials and lecture videos, and I conducted additional research on Python and Gradio to better understand interface design and event handling. ChatGPT was used as a tool to assist with debugging, formatting improvements, and code optimization during development. All conceptual reasoning and final decisions were made by me.