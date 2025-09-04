import nbformat
import argparse
import os, glob

from nbconvert.exporters import LatexExporter

parser = argparse.ArgumentParser(description="Preprocess notebook before rendering")
parser.add_argument("-a", "--assignment", type=int)
parser.add_argument("-t", "--title", type=str, default=None)

args = parser.parse_args()

if args.title is None:
    title = "Lab 1, Assignment 1 - Simulating an acrobot" if args.assignment == 1 else "Lab 1, Assignment 2 - Simulating a transmission line"
else:
    title = args.title

def preprocess_and_texify_notebook(input_file, output_file):
    # Load the notebook
    notebook = nbformat.read(input_file, as_version=nbformat.NO_CONVERT)

    # Iterate over the cells and exclude Markdown cells that shouldn't be included in TeX file
    notebook.cells = [cell for cell in notebook.cells if not should_exclude(cell)]

    # Save the modified notebook as tex file
    tex_exporter = LatexExporter()
    body, _ = tex_exporter.from_notebook_node(notebook)

    # Change title

    body = body.replace("title{Notebook}", "title{" + title + "}")
    with open(output_file, "w") as f:
        f.write(body)

def should_exclude(cell):
    # Modify the logic in this function based on your desired criteria
    return 'exclude' in cell.metadata

# Provide the input and output file paths
if args.assignment == 1:
    input_file = 'assignment1/acrobot.ipynb'
    output_file = 'assignment1/acrobot.tex'

elif args.assignment == 2:
    input_file = 'assignment2/transmission_line.ipynb'
    output_file = 'assignment2/transmission_line.tex'

# Preprocess the notebook file
if __name__=="__main__":
    preprocess_and_texify_notebook(input_file, output_file)