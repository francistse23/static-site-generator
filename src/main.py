import os

from copystatic import copy_directory
from generate_page import generate_pages_recursive

ROOT_DIR = os.path.join(os.path.dirname(__file__), "..")
STATIC_DIR = os.path.join(ROOT_DIR, "static")
PUBLIC_DIR = os.path.join(ROOT_DIR, "public")
CONTENT_DIR = os.path.join(ROOT_DIR, "content")
TEMPLATE_PATH = os.path.join(ROOT_DIR, "template.html")


def main():
    print("Copying static files to public directory...")
    copy_directory(STATIC_DIR, PUBLIC_DIR)

    generate_pages_recursive(CONTENT_DIR, TEMPLATE_PATH, PUBLIC_DIR)


main()
