import os
import random
import string
import shutil

# Parametri principali
directory = "/path/to/directory"
perc_lines = 5
perc_chars = 5
exts = [".py", ".txt"]

# leggere un file
def read_file(path):
    pass  # leggere il contenuto del file

#  eliminare alcune righe
def remove_lines(lines, perc):
    pass  # rimuovere percentuale di righe

# Fsostituire caratteri casuali
def replace_chars(text, perc):
    pass  # sostituire percentuale di caratteri

#  salvare un file
def write_file(path, text):
    pass  # scrivere nuovo file

#  filtrare per estensioni
def should_process(filename, exts):
    pass  # restituire True/False

#  processare un file
def process_file(path):
    # leggere file
    read_file(path)
    # eliminare righe
    remove_lines([], perc_lines)
    # sostituire caratteri
    replace_chars("", perc_chars)
    # scrivere file nuovo
    write_file(path + ".mutated", "")
