import gradio as gr
from transformers import pipeline

sentiment = pipeline('sentiment-analysis')

def analyze(text):
    res = sentiment(text)[0]
    return f"{res['label']} ({res['score']:.3f})"

demo = gr.Interface(fn=analyze, inputs=gr.Textbox(lines=3, label="Your text"), outputs="text", 
                    title="Sentiment Demo — Hugging Face", 
                    description="Simple sentiment analysis demo using 🤗 transformers pipeline.")

if __name__ == "__main__":
    demo.launch()
