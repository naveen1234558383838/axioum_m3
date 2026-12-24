import argparse
import torch
from load_model import load_model

parser = argparse.ArgumentParser()
parser.add_argument("--prompt", required=True)
parser.add_argument("--local-path", default=None)
parser.add_argument("--max-new-tokens", type=int, default=256)
parser.add_argument("--thinking", action="store_true")
args = parser.parse_args()

model, tokenizer = load_model(args.local_path)

messages = [{"role": "user", "content": args.prompt}]

text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True,
    enable_thinking=args.thinking,
)

inputs = tokenizer(
    text,
    return_tensors="pt",
    add_special_tokens=False,
).to("cuda:0")

with torch.inference_mode():
    output = model.generate(
        **inputs,
        max_new_tokens=args.max_new_tokens,
        do_sample=False,
        pad_token_id=tokenizer.eos_token_id,
    )

generated = output[0][inputs["input_ids"].shape[1]:]

print(tokenizer.decode(
    generated,
    skip_special_tokens=True
))
