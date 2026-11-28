import csv
import sys
from pathlib import Path

# Locate the project directories
ROOT_DIR = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT_DIR))
sys.path.insert(0, str(ROOT_DIR / "src"))

# Import the chatbot backend
from src.chatbot_backend import get_chatbot_response

# Locate the CSV test file
TEST_FILE = ROOT_DIR / "tests" / "test_questions.csv"


def run_tests():

    passed = 0
    failed = 0
    skipped = 0
    total = 0

    print("=" * 60)
    print("STYLEASSIST CHATBOT TESTING")
    print("=" * 60)

    with open(TEST_FILE, encoding="utf-8", newline="") as file:

        test_cases = csv.DictReader(file)

        for test in test_cases:

            total += 1

            test_id = test["Test_ID"]
            test_type = test["Type_of_Test"]
            question = test["User_Input"]
            expected = test["Expected_Output"]
            mode = test["Check_Mode"]

            print("\n" + "-" * 60)
            print("Test ID:", test_id)
            print("Test Type:", test_type)
            print("User Input:", question)
            print("Expected Output:", expected)

            # Multi-turn and UX tests require manual evaluation
            if mode in ["multi_turn", "peer_review"]:

                print("Status: SKIPPED")
                print("Complete this test manually in Streamlit.")

                skipped += 1
                continue

            try:

                # Get the chatbot response
                actual = get_chatbot_response(question)

                print("Actual Output:", actual)

                # Check for empty responses
                if not isinstance(actual, str) or not actual.strip():

                    print("Status: FAIL - Empty response")
                    failed += 1
                    continue

                # Check for AI service errors
                if "service is currently unavailable" in actual.lower():

                    print("Status: FAIL - AI service unavailable")
                    failed += 1
                    continue

                # Evaluate response quality
                while True:

                    result = input(
                        "Does the response meet the expected output? "
                        "(P = Pass, F = Fail, S = Skip): "
                    ).strip().upper()

                    if result in ["P", "F", "S"]:
                        break

                    print("Please enter P, F or S.")

                if result == "P":

                    passed += 1
                    print("Status: PASS")

                elif result == "F":

                    failed += 1
                    print("Status: FAIL")

                else:

                    skipped += 1
                    print("Status: SKIPPED")

            except Exception as error:

                failed += 1
                print("Error:", error)
                print("Status: FAIL")

    # Calculate testing results
    evaluated = passed + failed

    print("\n" + "=" * 60)
    print("TESTING SUMMARY")
    print("=" * 60)

    print("Total Test Cases:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    print("Skipped:", skipped)

    if evaluated > 0:

        pass_rate = (passed / evaluated) * 100
        print(f"Pass Rate: {pass_rate:.2f}%")

    else:

        print("Pass Rate: Not available")

    print("=" * 60)


if __name__ == "__main__":
    run_tests()
