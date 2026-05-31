def formatter(output):
        print(f"Code Review Report ")
        print(f"------------------")
        print(f"\n Summary: {output['summary']}")
        print(f"Overall Score: {output['overall_score']}")
        print(f"Language: {output['language']}")

        for issue in output['issues']:
            print(f"\nIssue:")
            print(f"  Severity: {issue['severity']}")
            print(f"  Category: {issue['category']}")
            print(f"  Line Hint: {issue['line_hint']}")
            print(f"  Description: {issue['description']}")
            print(f"  Suggestion: {issue['suggestion']}")

        print(f"\nStrengths:")
        for strength in output['strengths']:
            print(f"  - {strength}")
        print(f"\nQuick Wins:")
        for win in output['quick_wins']:
            print(f"  - {win}")
        print(f"\nLearning Resources:")
        for resource in output['learning_resources']:
            print(f"  - {resource}")
        return output
