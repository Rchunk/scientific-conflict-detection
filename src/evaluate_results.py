
import json
import os

# Locate the main project folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Locate the folders
gold_folder = os.path.join(project_folder, "gold_labels")
results_folder = os.path.join(
    project_folder, "outputs", "experiment_results"
)

# Load the gold labels
gold_labels = {}

for filename in os.listdir(gold_folder):
    if filename.endswith(".json"):
        filepath = os.path.join(gold_folder, filename)

        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)

        pair_id = filename.replace(".json", "")
        gold_labels[pair_id] = data["conflict_type"]

# Compare Gemini results with gold labels
results = []

for filename in sorted(os.listdir(results_folder)):
    if filename.endswith(".json"):

        filepath = os.path.join(results_folder, filename)

        with open(filepath, "r", encoding="utf-8") as file:
            prediction = json.load(file)

        # Extract pair number and prompting method
        pair_id = filename.split("_")[0]
        method = filename.replace(".json", "").replace(
            pair_id + "_", ""
        )

        predicted_type = prediction["conflict_type"]
        correct_type = gold_labels[pair_id]

        correct = predicted_type == correct_type

        results.append({
            "pair": pair_id,
            "method": method,
            "predicted": predicted_type,
            "gold": correct_type,
            "correct": correct
        })

# Display individual results
print("\n========== EVALUATION RESULTS ==========")

for result in results:
    print("\nPair:", result["pair"])
    print("Method:", result["method"])
    print("Predicted:", result["predicted"])
    print("Gold label:", result["gold"])
    print("Correct:", result["correct"])

# Calculate accuracy for each method
print("\n========== ACCURACY ==========")

for method in ["zero_shot", "chain_of_thought"]:

    method_results = [
        r for r in results if r["method"] == method
    ]

    correct_count = sum(
        1 for r in method_results if r["correct"]
    )

    total = len(method_results)

    accuracy = (correct_count / total) * 100 if total else 0

    print(
        method,
        ":",
        correct_count,
        "/",
        total,
        "correct | Accuracy:",
        round(accuracy, 2),
        "%"
    )
