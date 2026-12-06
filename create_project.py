from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "Project_Template"


def create_project():
    print("\n===== ROBOTICS PROJECT GENERATOR =====\n")

    if not TEMPLATE.is_dir():
        print("Error: Project template not found.")
        return

    project_path = input("Enter project folder path: ").strip().strip('"').strip("'")

    if not project_path:
        print("Error: No project path provided.")
        return

    relative_path = Path(project_path)

    if relative_path.is_absolute():
        print("Error: Use a relative project path.")
        return

    target = (ROOT / relative_path).resolve()

    if ROOT not in target.parents:
        print("Error: Project must be inside Robotics-Portfolio.")
        return

    if target == TEMPLATE or TEMPLATE in target.parents:
        print("Error: Cannot use the template as a target.")
        return

    if not target.is_dir():
        print("Error: Project directory does not exist.")
        return

    if any(target.iterdir()):
        print("Error: Project directory is not empty.")
        print("No files have been modified.")
        return

    shutil.copytree(TEMPLATE, target, dirs_exist_ok=True)

    project_name = target.name.replace("_", " ")
    readme = target / "README.md"

    content = readme.read_text(encoding="utf-8")
    content = content.replace(
        "# Project Name",
        f"# {project_name}",
        1
    )
    readme.write_text(content, encoding="utf-8")

    print("\nProject created successfully!")
    print(f"Location: {target}")
    print("Project structure initialised.")


if __name__ == "__main__":
    create_project()
