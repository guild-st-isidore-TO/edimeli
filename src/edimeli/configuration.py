import os
import json

file_dir = os.path.dirname(os.path.realpath(__file__))
repo_dir = os.path.join(file_dir, "../../")
input_dir = os.path.join(repo_dir, "input")
internal_dir = os.path.join(repo_dir, "internal")
output_dir = os.path.join(repo_dir, "output")

output_ly_dir = os.path.join(output_dir, "ly")
templates_dir = os.path.join(internal_dir, "templates")
generated_dir = output_ly_dir

filenames = {
    "gabctk_script_fname": "gabctk.py",
    "cfg_filename": "edimeli.config.json",
    "input_meta_filename": "metadata.json",
    "static_internal_paths": [
        "ed_melicorum_header.ly",
        "ed_melicorum_paper.ly",
        "ed_melicorum_toc_preface.ly",
    ],
}

paths = {
    "repo_dir": repo_dir,
    "input_dir": input_dir,
    "internal_dir": internal_dir,
    "output_dir": output_dir,
    "output_ly_dir": output_ly_dir,
    "output_dir_ly_data": generated_dir,
    "data_templates_dir": templates_dir,
    "cfg_filepath": os.path.join(repo_dir, filenames["cfg_filename"]),
    "gabctk_log_filepath": os.path.join(internal_dir, "gabctk_log.txt"),
    "lilypond_log_filepath": os.path.join(internal_dir, "lilypond_log.txt"),
}

configuration_data = {}

with open(f"{paths['cfg_filepath']}", "r") as file:
    cfg_json = json.load(file)

    gabctk_dir = os.path.join(repo_dir, cfg_json["paths"]["gabctkDirectory"])
    output_dir_ly = os.path.join(repo_dir, cfg_json["paths"]["outputDirectoryLy"])
    output_dir_pdf = os.path.join(repo_dir, cfg_json["paths"]["outputDirectoryPdf"])

    configuration_data = {
        "gabctk_dir": gabctk_dir,
        "output_dir_ly": output_dir_ly,
        "output_dir_pdf": output_dir_pdf,
    }
