import time
import sys
import os
import csv
from otter.api import grade_submission

# --- Config stuff ---
submissions_dir = "submissions"       # where i put all the student notebooks
autograder_path = "autograder.zip"    # the zip file otter made
csv_filename = "detailed_grading_results.csv"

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
msg = "✨  GRADING COMPLETE  ✨"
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