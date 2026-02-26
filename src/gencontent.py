import os
from pathlib import Path
from markdown_blocks import markdown_to_html_node

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath="/"):
     for filename in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, filename)

        if os.path.isfile(from_path) and filename.endswith(".md"):
            name = filename[:-3]  # remove .md

            # Pretty URLs
            if name == "index":
                dest_path = os.path.join(dest_dir_path, "index.html")
            else:
                dest_path = os.path.join(dest_dir_path, name, "index.html")

            generate_page(from_path, template_path, dest_path, basepath)

        elif os.path.isdir(from_path):
            new_dest_dir = os.path.join(dest_dir_path, filename)
            os.makedirs(new_dest_dir, exist_ok=True)
            generate_pages_recursive(from_path, template_path, new_dest_dir, basepath)

def generate_page(from_path, template_path, dest_path, basepath="/"):
    print(f" * {from_path} {template_path} -> {dest_path}")

    with open(from_path, "r", encoding="utf-8") as f:
        markdown_content = f.read()

    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    node = markdown_to_html_node(markdown_content)
    html = node.to_html()

    title = extract_title(markdown_content)

    page = template.replace("{{ Title }}", title)
    page = page.replace("{{ Content }}", html)

    # Basepath replacement
    page = page.replace('href="/', f'href="{basepath}')
    page = page.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(page)



def extract_title(md):
    lines = md.split("\n")

    for line in lines:
        if line.startswith("# "):  # single h1 only
            return line[2:].strip()

    raise ValueError("no title found")


