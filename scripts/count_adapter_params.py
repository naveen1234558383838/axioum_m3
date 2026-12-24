"""Count LoRA parameters from a safetensors header (reads no weights). Expected: 34,865,152."""
import json, math, struct, sys

with open(sys.argv[1], "rb") as f:
    header = json.loads(f.read(struct.unpack("<Q", f.read(8))[0]))
header.pop("__metadata__", None)
lora = {k: v for k, v in header.items() if ".lora_A." in k or ".lora_B." in k}
total = sum(math.prod(v["shape"]) for v in lora.values())
print(f"LoRA tensors: {len(lora)} (expected 392)")
print(f"LoRA parameters: {total:,} (expected 34,865,152)")
print(f"Other tensors: {sorted(set(header) - set(lora))[:10]}")
