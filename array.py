def get_scores():
    scores = list(map(int, input("Enter scores separated by space: ").split()))
    return scores

def calculate_sum(scores):
    return sum(scores)

def calculate_average(scores):
    return sum(scores) / len(scores)

def main():
    scores = get_scores()
    total = calculate_sum(scores)
    avg = calculate_average(scores)

    print("Scores:", scores)
    print("Sum of Scores:", total)
    print("Average of Scores:", avg)

if __name__ == "__main__":
    main()
