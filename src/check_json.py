
import json
import os

# Locate the main project folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Folders to check
folders = {
    "Gemini Results": os.path.join(
        project_folder, "outputs", "experiment_results"
    ),
    "Gold Labels": os.path.join(
        project_folder, "gold_labels"
    )
}

# Check both folders
for folder_name, folder_path in folders.items():

    print("\n================================")
    print("Checking:", folder_name)
    print("================================")

    if not os.path.isdir(folder_path):
        print("ERROR: Folder not found!")
        continue

    json_files = [
        f for f in os.listdir(folder_path)
        if f.lower().endswith(".json")
    ]

    print("Total JSON files found:", len(json_files))

    for filename in sorted(json_files):

        filepath = os.path.join(folder_path, filename)

        try:
            with open(filepath, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                print("\nFile:", filename)
                print("ERROR: JSON must contain an object!")
                continue

            print("\nFile:", filename)
            print("Status: Valid JSON!")
            print("Fields:", list(data.keys()))

        except json.JSONDecodeError as error:
            print("\nFile:", filename)
            print("Invalid JSON:", error)

print("\nAll JSON checks completed!")
