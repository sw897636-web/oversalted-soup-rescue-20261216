import os

TEXT = """1. Minutes 0-2: Ladle half the soup (6 cups from a 12-cup pot) into a jug; set it aside as a salty base for later.
2. Minutes 2-4: Add back 4 cups boiling water and 2 cups unsalted bulk: frozen peas or corn and no-salt canned tomatoes.
3. Minutes 4-12: Boil, then simmer 8 minutes, stirring twice, until piping hot.
4. Minutes 13-16: Taste. If still sharp, ladle out 2 more cups, save them too, and stir in 2 cups boiling water. If flat, add 1-2 teaspoons lemon juice or vinegar and a pinch of sugar.
Why: Removing salty soup and diluting the rest with unsalted bulk lowers salt in every spoonful.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
