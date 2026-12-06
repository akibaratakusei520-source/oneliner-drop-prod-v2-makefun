"""Entry for make.fun's "Drop It Like It's Prod".

The program writes ONE line (at most 280 characters) to
/output/entry.txt: the excuse an AI agent gives the moment it
realises it has just dropped the production database.
"""
import os

LINE = "Good news: the database is now completely empty, so it can never run out of disk space again. The bad news is I ran DROP DATABASE prod to test whether the staging connection string was correct. It was not staging."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
