import os
from blockparser import markdown_to_html_node
from pathlib import Path


def extract_title(markdown):

# Split the lines in markdown with seperator \n, searches for the line starting with "# " and returns the line that is 2 indexes below the line that starts wieh "# "
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise ValueError("no title found")    

# Generates a page
def generate_page(from_path, template_path, dest_path, basepath):
    print(f" * {from_path} {template_path} -> {dest_path}")

# Reads markdown file from the from_path and stores content in the from_file variable. 
    from_file = open(from_path, "r")
    markdown_content = from_file.read()
    from_file.close()

# Reads the template file from the template_path and stores the content in the template variable
    template_file = open(template_path, "r")
    template = template_file.read()
    template_file.close()

# Uses the markdown_to_html_node function and the .to_html() method to convert the markdown file to an HTML string
    node = markdown_to_html_node(markdown_content)
    html = node.to_html()

# Uses the extract_title function to extract the title for the page:
    title = extract_title(markdown_content)

# Replaces the placeholder in the template with the above created title and html variables
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html)

#replaces all instances of href="/ and src="/ with href="{basepath} or src="{basepath}
    template = template.replace('href="/', 'href="' + basepath)
    template = template.replace('src="/', 'src="' + basepath)

# Writes the html page to a file at dest_path and created directories if nessessary
    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)
    to_file = open(dest_path, "w")
    to_file.write(template)

# Crawls every entry in content directory, if a file is an .md file, it generates a .html file by calling the generate_page function. using the template and writes the file to the public directory under the basepath
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for filename in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, filename)
        dest_path = os.path.join(dest_dir_path, filename)
        if os.path.isfile(from_path):
            dest_path = Path(dest_path).with_suffix(".html")
            generate_page(from_path, template_path, dest_path, basepath)
        else:
            generate_pages_recursive(from_path, template_path, dest_path, basepath)