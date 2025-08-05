import gradio as gr

def combine(a, b):
    return a + " " + b

# Define the interface
demo = gr.Interface(
    fn=combine,
    inputs = [
        gr.Textbox(label="Input 1"),    # Create two textbox input fields where users can enter sentences
        gr.Textbox(label="Input 2")
    ],
    outputs = gr.Textbox(value="", label="Output")  # Create textbox output field
)
demo.launch(server_name="0.0.0.0", server_port= 7860)
