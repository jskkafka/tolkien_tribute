import os 
import shutil
import sys

from copystatic import copy_files_recursive 
from gencontent import generate_pages_recursive

dir_path_static = "./static"
dir_path_docs = "./docs"
dir_path_content = "./content"
template_path = "./template.html"

# Get basepath from CLI arg (default to "/")
basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

def main():
    
    print(f"Building site with basepath: '{basepath}'")

    # Delete docs directory
    
    if os.path.exists(dir_path_docs):
        print("Deleting docs directory...")
        shutil.rmtree(dir_path_docs)
    
    # Copy static files
    print("Copying static files...")
    copy_files_recursive(dir_path_static, dir_path_docs)

    # Generate Content
    print("Generating content...")
    generate_pages_recursive(dir_path_content, template_path, dir_path_docs, basepath)
    


if __name__ == "__main__":
    main()
