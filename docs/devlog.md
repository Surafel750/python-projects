# Dev Log

Day-to-day progress notes.

## 2025-07-01
- Set up python-projects repo. Plan: automate repetitive tasks with Python scripts

## 2025-07-03
- file_organizer working. Handles 5 categories, skips hidden files

## 2025-07-09
- Fixed edge case in expense_tracker when JSON file is empty/corrupt

## 2025-07-14
- password_generator: switched to secrets module for cryptographic safety

## 2025-07-21
- web_scraper: added timeout + retry. Handles sites that throttle requests

## 2025-07-26
- Researching OpenWeatherMap API for weather CLI. Free tier = 60 calls/min

## 2025-08-01
- Added type hints to file_organizer.py. Makes IDE autocomplete much better

## 2025-08-06
- Updated requirements.txt. Pinned versions for reproducibility

## 2025-08-11
- todo_cli: added priority levels. colour-coded output (red/yellow/green)

## 2025-08-19
- qr_generator: error_correction=H means QR still works at 30% damage

## 2025-08-26
- Added docstrings to all scripts. Consistent format for readability

## 2025-09-02
- Semester started. Setting daily coding goals: 1 commit minimum per day

## 2025-09-08
- Started text_analyzer. word count, unique words, reading time estimate

## 2025-09-12
- text_analyzer: added top-keyword frequency with bar chart in terminal

## 2025-09-18
- unit_converter: supports length, weight, speed, temperature. Tested with F to C

## 2025-09-24
- Fixed web_scraper: some sites need specific Accept headers to avoid 406

## 2025-10-02
- pomodoro_timer: configurable work/break lengths via CLI args

## 2025-10-08
- batch_rename: --dry-run mode shows changes before applying. Very useful

## 2025-10-13
- Fixed file_organizer: now handles readonly files gracefully

## 2025-10-20
- csv_analyzer: added numeric column detection. Auto-picks mean/std vs frequency

## 2025-10-24
- Learning about context managers in Python. Will refactor file scripts

## 2025-11-03
- text_analyzer: added sentence count and average sentence length

## 2025-11-10
- pomodoro: added session counter. Shows total completed sessions at exit

## 2025-11-14
- unit_converter: added knots and nautical miles. Useful for geography class

## 2025-11-19
- Refactored expense_tracker: moved data parsing to a helper function

## 2025-11-24
- csv_analyzer: handles CSV files with BOM encoding (Windows exports)

## 2025-11-28
- Started studying data structures. Will add DSA practice to python-projects

## 2025-12-04
- Added --help flag to todo_cli. Shows usage instructions

## 2025-12-15
- Semester done! Will work on bigger Python projects during break

## 2025-12-27
- Break project: reading Clean Code. Applying single-responsibility principle

## 2026-01-02
- New year goals: finish unit_converter, start data analysis scripts

## 2026-01-09
- pomodoro_timer: added SIGINT handler. Ctrl+C shows session summary before exit

## 2026-01-14
- Learned about Python generators. Could refactor csv_analyzer to stream large files

## 2026-01-21
- Started working on text_analyzer readability score (Flesch-Kincaid)

## 2026-01-28
- batch_rename: added --case snake option. Converts 'My File.txt' → 'my_file.txt'

## 2026-02-04
- csv_analyzer handles quoted fields with commas. Was breaking on address columns

## 2026-02-10
- Wrote unit tests for password_generator. All edge cases passing

## 2026-02-16
- text_analyzer: reading time now uses 200 WPM (research shows it's more accurate)

## 2026-02-22
- csv_analyzer: added missing value percentage per column

## 2026-03-02
- semester project: building a student grade tracker CLI in Python

## 2026-03-08
- csv_analyzer: can now export summary to a new CSV file

## 2026-03-12
- batch_rename: preview table now shows old and new name side by side

## 2026-03-18
- Learning about decorators. Added @timer decorator to measure script execution time

## 2026-03-24
- Refactored all scripts to use argparse for consistent CLI interface

## 2026-03-30
- fixed weather_cli: handle missing 'feels_like' key in API response

## 2026-04-03
- csv_analyzer: correlation matrix for numeric columns (numpy)

## 2026-04-09
- todo_cli: added due-date support. Overdue tasks shown in red

## 2026-04-16
- unit_converter: added area units (m², ft², acres, hectares)

## 2026-04-23
- batch_rename: --extension flag to change file extensions in bulk

## 2026-05-03
- csv_analyzer: added bar chart export using matplotlib

## 2026-05-09
- text_analyzer: added sentiment detection (basic positive/negative word count)

## 2026-05-13
- Refactored all scripts to return exit code 1 on error (good CLI practice)

## 2026-05-20
- All scripts: replaced print() with logging module. Levels: DEBUG/INFO/ERROR

## 2026-05-27
- pomodoro: long break after 4 sessions configurable via LONG_BREAK env var

## 2026-06-02
- End of year project: data pipeline in Python. Uses CSV→transform→JSON

## 2026-06-09
- csv_analyzer: output now colour-coded for quick visual scanning

## 2026-06-14
- batch_rename: handles filenames with spaces and unicode correctly

## 2026-06-20
- Year in review: 10 scripts, 200+ commits. Next: Django REST Framework project

