#!/usr/bin/env python3
"""
Generate a Visual Studio solution file (.sln) for the Godot project.
This creates a basic solution file that Visual Studio can open for code browsing.
Note: This doesn't replace SCons - you still need SCons to build the project.
"""

import os
import glob

def find_cpp_files(root_dir):
    """Find all C++ source and header files."""
    cpp_files = []
    h_files = []
    
    # Directories to include
    include_dirs = [
        'core', 'servers', 'scene', 'drivers', 'main', 
        'modules', 'platform/windows', 'tools'
    ]
    
    # Directories to exclude
    exclude_dirs = [
        'bin', 'demos', 'doc', '.git', 'tools/freetype',
        'drivers/vorbis', 'drivers/theora', 'drivers/speex',
        'drivers/png', 'drivers/jpg', 'drivers/webp'
    ]
    
    for root, dirs, files in os.walk(root_dir):
        # Skip excluded directories
        rel_path = os.path.relpath(root, root_dir)
        if any(excluded in rel_path for excluded in exclude_dirs):
            continue
            
        for file in files:
            if file.endswith('.cpp'):
                cpp_files.append(os.path.join(root, file))
            elif file.endswith('.h'):
                h_files.append(os.path.join(root, file))
    
    return sorted(cpp_files), sorted(h_files)

def generate_solution_file(output_file='godot.sln'):
    """Generate a Visual Studio solution file."""
    
    # Visual Studio 2022 solution format
    solution_guid = "{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}"
    project_guid = "{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC943}"
    
    sln_content = f"""Microsoft Visual Studio Solution File, Format Version 12.00
# Visual Studio Version 17
VisualStudioVersion = 17.0.31903.59
MinimumVisualStudioVersion = 10.0.40219.1
Project("{{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}}") = "godot", "godot.vcxproj", "{{{project_guid}}}"
EndProject
Global
	GlobalSection(SolutionConfigurationPlatforms) = preSolution
		Debug|x64 = Debug|x64
		Release|x64 = Release|x64
	EndGlobalSection
	GlobalSection(ProjectConfigurationPlatforms) = postSolution
		{{{project_guid}}}.Debug|x64.ActiveCfg = Debug|x64
		{{{project_guid}}}.Debug|x64.Build.0 = Debug|x64
		{{{project_guid}}}.Release|x64.ActiveCfg = Release|x64
		{{{project_guid}}}.Release|x64.Build.0 = Release|x64
	EndGlobalSection
	GlobalSection(SolutionProperties) = preSolution
		HideSolutionNode = FALSE
	EndGlobalSection
EndGlobal
"""
    
    with open(output_file, 'w') as f:
        f.write(sln_content)
    
    print(f"Generated {output_file}")
    print("\nNOTE: This solution file is for code browsing only.")
    print("You still need to use SCons to build the project:")
    print("  python -m SCons platform=windows target=debug tools=yes")

if __name__ == "__main__":
    generate_solution_file()
    print("\nTo open in Visual Studio 2022:")
    print("1. Double-click godot.sln")
    print("2. Or File > Open > Project/Solution > select godot.sln")
    print("\nFor better IntelliSense, use 'Open Folder' instead (see VISUAL_STUDIO_SETUP.md)")

