import os

TEXT = "I resign effective Friday, after 1,247 snoozes in 412 mornings; the kettle takes over at 6:30 sharp and grants no extensions."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
