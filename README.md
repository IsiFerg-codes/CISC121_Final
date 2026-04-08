# CISC121-Project
final project for cisc 121
# Algorithm name: Can a whale bubble sort


------------------------------------------

#PROBLEM BREAKDOWN 

· Decomposition: What smaller steps form your algorithm?

The task of sorting the list is broken down into repeatable steps of comparing two values at a time.

· Pattern Recognition: How does it repeatedly compare or swap values?

The algorithm will identify if bubble i > j, bubble i will move to a higher position/index. This step will be repeated until there are no more moves possible and the list is subsequently sorted.

· Abstraction: What details are simplified for the user?

The user's input list is converted into bubbles that can be sorted and for visualization, the size of the bubble corresponds to magnitude of value. On the side, the blue circles indicate positive numbers and black for negative. The whale is meant to help keep track of which numbers are being compared and moves with j value that is above the i bubble being compared.

· Algorithm Design: How will input → processing → output flow?

The input will be the user's unsorted list, processing is done in steps to visualize the comparisons going on with the output being the sorted list. The whole process is user controlled step-by-step. If this was done again, React-based interactive application would have been used to make it more interactive though it is more time consuming.

## Steps to Run
clone repositor and install gradio using pip=
	
	pip install gradio
	
	python -m pip install gradio
	
	python app.py

OR
	
Follow Hugging Face link below 
- Input unsorted list

- "initialize chamber" which is starting comparing the values from bottom of index moving upwards

- Click "continue sort" when user is content with the sorting step that occured

- Continue until completely sorted

## Hugging Face Link

https://huggingface.co/spaces/IsiFerg/Can_A_Whale_Bubble_Sort


## Author & Acknowledgment
Author: Isi Ferg
Ai disclaimer: this project used Gemini Canvis for workflow

-------
[ #TEST AND VERIFY
input = 15, -5, 8, -2, 4
output = 🫧 ASCENDING BUBBLE CHAMBER 🫧

        🔵⬤ (15)   
      🔵◯ (8)   
    🔵○ (4)   
  ⚫◦ (-2)   
⚫○ (-5)   

   ~~~~~~~~~~

[correct] ]


