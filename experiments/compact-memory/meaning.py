"""Search by meaning with a small multilingual embedding model, run on this machine.

FOLDER holds model_quantized.onnx (118 MB, from the onnx folder) and tokenizer.json of Xenova/multilingual-e5-small, side by side.
Needs `pip install onnxruntime numpy "tokenizers>=1"`.
"""
from functools import cache
from pathlib import Path


def meaning(folder, one_byte=False):
    """A scorer that compares sentence embeddings, on this machine. one_byte stores each passage in 384 bytes, as Runtime would."""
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

    @cache
    def stored(text):
        v = embed(text)
        return np.round(v / np.abs(v).max() * 127).astype(np.int8) if one_byte else v

    def score(query, texts):
        q, out = embed("query: " + query), []
        for t in texts:
            v = stored("passage: " + t).astype(np.float32)
            out.append(float(q @ v / np.linalg.norm(v)))
        return out
    return score


def _start(folder):
    global _score
    _score = meaning(folder)


def _ask(query, texts):
    return _score(query, texts)


def meaning_apart(folder):
    """The same scorer in its own process. onnxruntime and llama.cpp must not take turns in one process:
    after an embedding, the next answer of the language model was garbage (seen with onnxruntime and llama-cpp-python 0.3.38 on this CPU)."""
    from multiprocessing import get_context
    pool = get_context("spawn").Pool(1, _start, (folder,))
    return lambda query, texts: pool.apply(_ask, (query, list(texts)))
