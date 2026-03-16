from transformers import AutoTokenizer
from config import colors

def show_tokens(sentence:str,tokenizer_name:str):
    """Show the tokens each separated by a different color"""
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_name)
    tokenIds = tokenizer(sentence).input_ids

    print(f"vocab length:{len(tokenizer)}")
    
    for i, tokenId in enumerate(tokenIds):
        color = colors[i % len(colors)]
        print(f"\033[38;2;{color}m{tokenizer.decode(tokenId)}\033[0m", end=' ')

print("hello world!","gpt2")