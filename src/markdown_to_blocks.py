def markdown_to_blocks(markdown: str):
    arr = []

    for chunk in markdown.split("\n\n"):
        block = "\n".join(line.strip() for line in chunk.split("\n")).strip()
        if block:
            arr.append(block)

    return arr
