import sys
import os
import csv
import time
from otter.api import grade_submission


# --- Config stuff ---
submissions_dir = "submissions" # where i put all the student notebooks
autograder_path = "autograder.zip" # the zip file otter made
csv_filename = "detailed_grading_results.csv"
individual_results_dir = "individual_results"  # folder where each student gets their own txt file


# makes the folder if it doesn't exist yet
# i forgot to add this at first and the script crashed trying to write files to a folder that wasn't there
os.makedirs(individual_results_dir, exist_ok=True)


# list to hold everyone's grades before writing to csv
all_grades = []


# set to store all the unique column headers found across notebooks
all_column_headers = set()


print("--- Starting Grading Process ---")


# 1. Loop through every file in the submissions folder
for filename in os.listdir(submissions_dir):
    # only care about ipynb files obviously
    if filename.endswith(".ipynb"):
        submission_path = os.path.join(submissions_dir, filename)
        print(f"Grading {filename}...", end=" ")


        try:
            # this runs the actual grading.
            # honestly i tried doing this with a shell command inside python using os.system
            # but getting the output parsed was a nightmare so using the api is way better
            result = grade_submission(submission_path, autograder_path)


            # grabbing the easy stuff first
            row = {
                "submission": filename,
                "total_score": result.total,
                "possible": result.possible,
                "percentage": result.percent * 100
            }


            # 2. Get the score for each individual question
            # i originally tried just accessing result['results'] but that threw a TypeError
            # because result is an object, not a dict. so checking hasattr just in case.
            if hasattr(result, "results"):
                for question_key, test_result in result.results.items():
                    # test_result has .score and .possible inside it.
                    # creating a formatted header that includes the max score like "Q1 (5.0)"
                    header_name = f"{question_key} ({test_result.possible})"
                    # storing the score under this new fancy header name
                    row[header_name] = test_result.score
                    # gotta add this key to the master list so we know what columns to make in the csv
                    all_column_headers.add(header_name)


            all_grades.append(row)
            print(f"Done. Score: {result.total}/{result.possible}")


            # --- NEW PART: making individual text files for each student ---
            # removing the .ipynb extension so the filename looks cleaner
            student_name = filename.replace(".ipynb", "")
            text_filename = os.path.join(individual_results_dir, f"{student_name}_results.txt")


            # okay so i wanted this to look like the output from "otter run" command
            # spent way too long trying to capture stdout from subprocess but it was a mess
            # so just manually formatting it to look similar
            with open(text_filename, "w") as f:
                # the header with equal signs to make it look official
                f.write("=" * 80 + "\n")
                f.write(" " * 25 + "GRADING SUMMARY\n")
                f.write("=" * 80 + "\n\n")


                # basic info at the top
                f.write(f"Student: {filename}\n\n")
                f.write(f"Total Score: {result.total:.3f} / {result.possible:.3f} ({result.percent * 100:.3f}%)\n\n")


                # table with all the question breakdowns
                # tried using tabs at first but they looked inconsistent so switched to fixed width formatting
                if hasattr(result, "results"):
                    # header row for the table
                    f.write(f"{'#':<5} {'name':<20} {'score':<10} {'max_score':<10}\n")
                    f.write("-" * 50 + "\n")


                    # enumerate gives us the index which matches the otter output format
                    for idx, (question_key, test_result) in enumerate(result.results.items()):
                        # handling None scores because some students had weird notebooks that broke
                        score_str = f"{test_result.score}" if test_result.score is not None else "0.0"
                        max_score_str = f"{test_result.possible}"
                        f.write(f"{idx:<5} {question_key:<20} {score_str:<10} {max_score_str:<10}\n")


                    # footer with timestamp so i know when i ran this
                    f.write("\n" + "=" * 80 + "\n")
                    f.write(f"Results saved on: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")


            # extra confirmation message so i can see it's actually creating the files
            print(f"  → Individual results saved to {text_filename}")


        except Exception as e:
            # if a notebook is broken or corrupt, just print the error and keep going
            # otherwise the whole script crashes which is annoying
            print(f"ERROR: Failed to grade {filename}. Reason: {e}")
            all_grades.append({
                "submission": filename,
                "total_score": "ERROR",
                "possible": 0,
                "percentage": 0
            })


            # still making a text file for error cases so students know something went wrong
            student_name = filename.replace(".ipynb", "")
            text_filename = os.path.join(individual_results_dir, f"{student_name}_results.txt")
            with open(text_filename, "w") as f:
                f.write("=" * 80 + "\n")
                f.write(" " * 25 + "GRADING SUMMARY\n")
                f.write("=" * 80 + "\n\n")
                f.write(f"Student: {filename}\n\n")
                f.write(f"ERROR: Failed to grade this submission\n")
                f.write(f"Reason: {e}\n")


# --- SORTING FIX: Sort all grades alphabetically by submission name ---
all_grades.sort(key=lambda x: x["submission"])


# 3. Sort the question names
# if i don't sort this, the columns in the csv come out in random order which looks messy
# since the headers start with the question name (e.g. "Q1..."), sorting still works fine
sorted_column_headers = sorted(list(all_column_headers))


# 4. Set up the csv headers
# combining the standard info columns with the dynamic question columns we found
fieldnames = ["submission", "total_score", "possible", "percentage"] + sorted_column_headers


print(f"\nWriting results to {csv_filename}...")


# 5. Actually write the file
# used newline="" because otherwise i was getting blank rows between every student in windows
with open(csv_filename, "w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for row in all_grades:
        # DictWriter is nice because if a student is missing a specific question key
        # (like if they deleted a cell), it just leaves that cell blank instead of crashing
        writer.writerow(row)


# --- FLASHING EFFECT ---
# Using standard sys library to overwrite the line, making it blink
# This loop runs 5 times to create a flashing effect
print("\n")
msg = "✨ GRADING COMPLETE ✨"
empty = " " * len(msg)


try:
    for _ in range(5):
        # \r moves the cursor back to the start of the line so we can overwrite it
        sys.stdout.write(f"\r{msg}")
        sys.stdout.flush()
        time.sleep(0.5) # wait half a second
        # overwrite with empty spaces to make it "disappear"
        sys.stdout.write(f"\r{empty}")
        sys.stdout.flush()
        time.sleep(0.5)
    # Leave the message visible at the end so they know it's actually done
    sys.stdout.write(f"\r{msg}\n")
except KeyboardInterrupt:
    # just in case someone hits ctrl+c during the flash, don't crash
    pass


print(f"\nCSV saved to: {csv_filename}")
print(f"Individual results saved to: {individual_results_dir}/")
