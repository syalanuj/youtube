from huggingface_hub import list_repo_files, hf_hub_download
for s in ["0.5B","1.5B","3B","7B","14B"]:
    repo=f"Qwen/Qwen2.5-{s}-Instruct-GGUF"
    fs=sorted(f for f in list_repo_files(repo) if 'q4_k_m' in f)
    print(s, fs, flush=True)
    for f in fs: hf_hub_download(repo, f, local_dir=f"models/{s}")
    print("done", s, flush=True)
