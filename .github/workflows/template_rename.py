#!/usr/bin/env python3
import os
import re
import sys

def main() -> None:
    # Accept repo name from args or use current dir name
    if len(sys.argv) >= 2:
        repo_name = str(sys.argv[1])
    else:
        repo_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
        repo_name = os.path.basename(repo_root)
    
    pattern = r'^nautilus-[a-zA-Z0-9]+-PCB$'
    repo_basename = repo_name.split('/')[-1]
    if not re.match(pattern, repo_basename):
        raise ValueError("Repo name must follow the pattern 'nautilus-name-PCB'!")
    
    original_name = "nautilus-project-template"
    new_name = repo_basename.replace('-PCB', '')
    
    if new_name.find('-') < 1:
        raise ValueError("Repo name must have at least one segment after 'nautilus-PCB-'")
    
    placeholder_pretty_name = "template_pretty_name"
    project_name = new_name.split('-')[0].upper()
    pcb_name = new_name.split('-',1)[1].replace('-', ' ').title()
    pretty_name = project_name + ' ' + pcb_name + " Board"
    
    # Rename files
    if len(sys.argv) < 2:
        repo_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
    else:
        repo_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(sys.argv[0]))))
    
    renamed_count = 0
    for root, dirs, files in os.walk(repo_root):
        for file in files:
            new_filename = file.replace(original_name, new_name)
            if new_filename != file:
                old_path = os.path.join(root, file)
                new_path = os.path.join(root, new_filename)
                os.rename(old_path, new_path)
                print(f"Renamed: {file} -> {new_filename}")
                renamed_count += 1

    # Handle README template swap
    readme_template = os.path.join(repo_root, "README.md.template")
    readme = os.path.join(repo_root, "README.md")
    usage = os.path.join(repo_root, "USAGE.md")
    if os.path.exists(readme_template):
        if os.path.exists(readme) and not os.path.exists(usage):
            os.rename(readme, usage)
            print(f"Moved: README.md -> USAGE.md")
        os.rename(readme_template, readme)
        print(f"Renamed: README.md.template -> README.md")
    
    # Replace content in text files
    replaced_count = 0
    for root, dirs, files in os.walk(repo_root):
        for file in files:
            if file.endswith(('.md', '.kicad_sch', '.kicad_pcb', '.kicad_pro')):
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                    new_content = content.replace(original_name, new_name).replace(placeholder_pretty_name, pretty_name)
                    if new_content != content:
                        with open(filepath, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                        replaced_count += 1
                except:
                    pass
    print(f"Updated content in {replaced_count} files")
    
    # Copy original PCB layout
    import shutil
    pcb_file = os.path.join(repo_root, "PCB", f"{new_name}-PCB.kicad_pcb")
    backup_file = os.path.join(repo_root, "PCB", ".original_pcb_layout")
    if os.path.exists(pcb_file) and not os.path.exists(backup_file):
        shutil.copyfile(pcb_file, backup_file)
        print(f"Backed up: {new_name}-PCB.kicad_pcb -> .original_pcb_layout")
    
    print(f"\nDone! Renamed {renamed_count} files, updated {replaced_count} files.")

    return


if __name__ == '__main__':    
    main()
