import warnings
warnings.filterwarnings("ignore")

from config import MODELS, TEXT
from vizualiser import show_tokens

def show_models() -> None:
    print("\n==============================")
    print(" Models used in this project:")
    print("==============================")
    print("bert-base-cased")
    print("bert-base-uncased")
    print("Xenova/gpt-4")
    print("gpt2")
    print("google/flan-t5-small")
    print("bigcode/starcoder2-15b")
    print("microsoft/Phi-3-mini-4k-instruct")
    print("Qwen/Qwen2-VL-7B-Instruct")
    print("==============================")

def main():
    
    print("""Simple tokenization visualizer for various transformer models.""")
    show_models()
    print("Tokenization will be performed by different models listed above, and the tokens will be displayed in different colors for better visualization.")
    
    sentence = input("Provide the text for tokenization (or press Enter to use the default text): ")
    if not sentence:
        sentence = TEXT

    for model in MODELS:
        print(f"\n\nModel: {model}")
        show_tokens(sentence, model)

if __name__ == "__main__":
    main()