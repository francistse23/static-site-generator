import os
import sys

from copystatic import copy_directory
from generate_page import generate_pages_recursive

ROOT_DIR = os.path.join(os.path.dirname(__file__), "..")
STATIC_DIR = os.path.join(ROOT_DIR, "static")
DOCS_DIR = os.path.join(ROOT_DIR, "docs")
CONTENT_DIR = os.path.join(ROOT_DIR, "content")
TEMPLATE_PATH = os.path.join(ROOT_DIR, "template.html")


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    print("Copying static files to docs directory...")
    copy_directory(STATIC_DIR, DOCS_DIR)

    generate_pages_recursive(CONTENT_DIR, TEMPLATE_PATH, DOCS_DIR, basepath)


main()
