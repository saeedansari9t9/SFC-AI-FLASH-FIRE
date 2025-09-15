# bench.py
import os, sys, time
from openai_utils import transcribe_audio, translate_between_languages, optimize_text, generate_meeting_notes_smart

def bench(audio_path: str, src_lang: str = "en", out_langs=("en",)):
    t0 = time.perf_counter()
    print(f"== Benchmark start: {audio_path}, src={src_lang}, out={out_langs}")

    t = time.perf_counter()
    raw, detected = transcribe_audio(audio_path, src_lang)
    print(f"Transcribe: {time.perf_counter()-t:.2f}s (detected={detected})")

    t = time.perf_counter()
    cleaned = optimize_text(raw, lang=src_lang)
    print(f"Clean: {time.perf_counter()-t:.2f}s")

    for tgt in out_langs:
        t = time.perf_counter()
        text_tgt = cleaned if tgt == src_lang else translate_between_languages(cleaned, src_lang, tgt)
        text_tgt = optimize_text(text_tgt, lang=tgt)
        print(f"Translate+Clean {src_lang}->{tgt}: {time.perf_counter()-t:.2f}s")

        t2 = time.perf_counter()
        _notes = generate_meeting_notes_smart(text_tgt, target_language=tgt)
        print(f"Notes {tgt}: {time.perf_counter()-t2:.2f}s")

    print(f"== Total: {time.perf_counter()-t0:.2f}s")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python bench.py <path_to_audio> [src_lang] [comma_sep_targets]")
        sys.exit(1)
    audio = sys.argv[1]
    src = sys.argv[2] if len(sys.argv) > 2 else "en"
    outs = tuple((sys.argv[3] or "en").split(",")) if len(sys.argv) > 3 else ("en",)
    bench(audio, src, outs)
