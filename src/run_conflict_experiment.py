
from pathlib import Path

# Get the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Set the folder locations
papers_folder = project_folder / "extracted_text"
prompts_folder = project_folder / "prompts"
output_folder = project_folder / "outputs" / "experiment_prompts"

# Create the output folder if it does not exist
output_folder.mkdir(parents=True, exist_ok=True)

# The two paper files belonging to each pair
pairs = {
    "pair1": ["paper_1a.txt", "paper_1b.txt"],
    "pair2": ["paper_2a.txt", "papar_2b.txt"],
    "pair3": ["paper_3a.txt", "paper_3b.txt"]
}

# The two prompting methods and their exact filenames
methods = {
    "zero_shot": "strategy 1 (zero-shot).txt",
    "chain_of_thought": "strategy-2 (chain-of-thought).txt"
}

# Prepare the prompts for each pair and method
for pair_name, paper_names in pairs.items():

    # Read both research papers
    paper_a = (papers_folder / paper_names[0]).read_text(
        encoding="utf-8"
    )

    paper_b = (papers_folder / paper_names[1]).read_text(
        encoding="utf-8"
    )

    for method_name, prompt_name in methods.items():

        # Read the instructions for this method
        instructions = (prompts_folder / prompt_name).read_text(
            encoding="utf-8"
        )

        # Combine the instructions and paper texts
        full_prompt = (
            instructions
            + "\n\n--- PAPER A ---\n\n"
            + paper_a
            + "\n\n--- PAPER B ---\n\n"
            + paper_b
        )

        # Save the prepared experiment prompt
        file_name = pair_name + "_" + method_name + ".txt"

        (output_folder / file_name).write_text(
            full_prompt,
            encoding="utf-8"
        )

        print("Saved:", file_name)

print("\nFinished preparing all six prompts!")
