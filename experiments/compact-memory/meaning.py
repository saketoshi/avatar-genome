"""Search by meaning with a small multilingual embedding model, run on this machine.

FOLDER holds onnx/model_quantized.onnx (118 MB) and tokenizer.json of Xenova/multilingual-e5-small, side by side.
Needs `pip install onnxruntime numpy "tokenizers>=1"`.
"""
from functools import cache
from pathlib import Path


def meaning(folder):
    """A scorer that compares sentence embeddings, on this machine."""
    import numpy as np
    import onnxruntime
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(str(Path(folder) / "tokenizer.json")).compile()
    net = onnxruntime.InferenceSession(str(Path(folder) / "model_quantized.onnx"))
    names = {i.name for i in net.get_inputs()}

    @cache
    def embed(text):
        ids = np.array([tok.encode(text).ids[:512]], dtype=np.int64)
        feed = {"input_ids": ids, "attention_mask": np.ones_like(ids), "token_type_ids": np.zeros_like(ids)}
        out = net.run(None, {k: v for k, v in feed.items() if k in names})[0][0].mean(axis=0)
        return out / np.linalg.norm(out)
    return lambda query, texts: [float(embed("query: " + query) @ embed("passage: " + t)) for t in texts]
