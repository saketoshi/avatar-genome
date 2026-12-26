"""A small open model run on this machine through llama-cpp-python. Makes no network call and costs nothing.

Used with Qwen3.5-4B Q4_K_M because it is near the size of on-phone models. It is a stand-in, not Apple's model.
"""
from llama_cpp import Llama

END = "<|im_end|>"


class Local:
    def __init__(self, path, context, threads=4):
        self.llm = Llama(path, n_ctx=context, n_threads=threads, n_batch=512, verbose=False, seed=0)
        self.prefix = self.state = None

    def count(self, text):
        return len(self.llm.tokenize(text.encode(), add_bos=False))

    def __call__(self, prompt, tag, limit=100):
        """prompt is "system\\0user". The state after the system part is kept, so many questions can share one memory block."""
        system, user = prompt.split("\0")
        head = self.llm.tokenize(f"<|im_start|>system\n{system}{END}\n".encode(), add_bos=False, special=True)
        rest = self.llm.tokenize(f"<|im_start|>user\n{user}{END}\n<|im_start|>assistant\n<think>\n\n</think>\n\n".encode(),
                                 add_bos=False, special=True)
        if head != self.prefix:
            self.llm.reset()
            self.llm.eval(head)
            self.prefix, self.state = head, self.llm.save_state()
        else:
            self.llm.load_state(self.state)
        self.llm.eval(rest)
        out = []
        while len(out) < limit:
            token = self.llm.sample(temp=0)
            if self.llm.token_eos() == token or self.llm.detokenize([token], special=True) == END.encode():
                break
            out.append(token)
            self.llm.eval([token])
        return self.llm.detokenize(out).decode("utf-8", "ignore").strip(), len(head) + len(rest), len(out)
