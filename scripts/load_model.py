from pathlib import Path
import hashlib
import torch

from huggingface_hub import snapshot_download
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

REPO_ID = "Naveen-1234/AXIOUM-M3"
REVISION = "0068245b56dafb0462dc76fc5d7ff568aba3a852"

HASHES = {
    "base_nf4/model.safetensors":
        "b96301ae1d6c52683de967a23db1cae2e375cb845cc58266867facd89394ac33",
    "selected_adapter/adapter_model.safetensors":
        "2a5cb6d53605d10ce89debacc81735cc394cddeb750a5f35475d2e9b664e21ce",
}


def verify_weights(root):
    for name, expected in HASHES.items():
        with (root / name).open("rb") as f:
            actual = hashlib.file_digest(f, "sha256").hexdigest()

        if actual != expected:
            raise RuntimeError(f"Hash mismatch: {name}")

        print(f"Verified: {name}")


def load_model(local_path=None):
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA GPU required for this implementation.")

    root = Path(local_path) if local_path else Path(
        snapshot_download(
            repo_id=REPO_ID,
            revision=REVISION,
            allow_patterns=["base_nf4/*", "selected_adapter/*"],
        )
    )

    verify_weights(root)

    tokenizer = AutoTokenizer.from_pretrained(
        root / "selected_adapter"
    )

    base = AutoModelForCausalLM.from_pretrained(
        root / "base_nf4",
        device_map={"": 0},
        dtype=torch.float16,
    )

    model = PeftModel.from_pretrained(
        base,
        root / "selected_adapter",
        is_trainable=False,
    )

    model.eval()
    return model, tokenizer
