def calculate_grade_metrics(scores_list):
    if not scores_list:
        print("Calculations halted: No numeric scores provided.")
        return None
    total_sum = 0
    highest_score = float("-inf")
    lowest_score = float("inf")
    for score in scores_list:
        total_sum += score
        if score > highest_score:
            highest_score = score
        if score < lowest_score:
            lowest_score = score
    average_score = total_sum / len(scores_list)
    return {
        "count": len(scores_list),
        "average": average_score,
        "max": highest_score,
        "min": lowest_score
    }
def run_grade_calculator():
    print("=== Command-Line Grade Calculator ===")
    raw_input = input("Enter scores separated by commas: ")
    raw_tokens = [token.strip() for token in raw_input.split(",")]
    validated_scores = []
    ignored_tokens = []
    for token in raw_tokens:
        if token == "":
            continue
        try:
            numeric_value = float(token)
            validated_scores.append(numeric_value)
        except ValueError:
            ignored_tokens.append(token)
    if ignored_tokens:
        print(f"Warning: Skipped invalid non-numeric entries: {ignored_tokens}")
    metrics = calculate_grade_metrics(validated_scores)
    if metrics:
        print("\n --- Grade Summary Statistical Report ---")
        print(f"Total Scores Processed : {metrics['count']}")
        print(f"Class Average Score : {metrics['average']:.2f}")
        print(f"Highest Peak Score : {metrics['max']:.2f}")
        print(f"Lowest Recorded Score : {metrics['min']:.2f}")
if __name__ == "__main__":
    run_grade_calculator()
