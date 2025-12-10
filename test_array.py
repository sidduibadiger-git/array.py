def get_scores():
    scores = list(map(int, input("Enter scores separated by space: ").split()))
    return scores

def calculate_sum(scores):
    return sum(scores)

def calculate_average(scores):
    return sum(scores) / len(scores)

def get_max(scores):
    return max(scores)

def get_min(scores):
    return min(scores)

def main():
    scores = get_scores()
    total = calculate_sum(scores)
    avg = calculate_average(scores)
    maximum = get_max(scores)
    minimum = get_min(scores)

    print("Scores:", scores)
    print("Sum:", total)
    print("Average:", avg)
    print("Maximum Score:", maximum)
    print("Minimum Score:", minimum)

if __name__ == "__main__":
    main()
