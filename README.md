# PyString-Sanitizer

A modular Python utility designed to process and clean unformatted string data. This project demonstrates the application of string immutability, method chaining, and functional decomposition to transform messy raw input into structured, human-readable profiles.

## Features
* **Modular Design**: Each processing step is isolated into its own function for clarity and reusability.
* **Data Sanitization**: Automatically handles whitespace removal and "dirty" formatting.
* **Dynamic Parsing**: Uses delimiters to extract data rather than rigid, hardcoded slicing.
* **String Formatting**: Implements modern f-strings and Title Case conversion for professional output.

## How It Works
The script takes a raw input string (e.g., from a log file or user form) and passes it through a multi-stage pipeline:
1. **Cleaning**: Strips leading and trailing whitespace using `.strip()`.
2. **Parsing**: Splits the string into a list of components based on underscores using `.split()`.
3. **Refining**: Removes prefixes and formats names using the `.title()` and `.replace()` methods.
4. **Reporting**: Outputs a formatted registration confirmation via f-strings.

## Code Structure
The project is built using the following core functions:
* `cleaner()`: Removes outer padding.
* `parser()`: Breaks the string into a list of parts.
* `format_name()`: Cleans and capitalizes user names.
* `get_clean_id()`: Isolates numeric ID values.

## Example
**Input:** `"   ID:9921_user_ALEX-SMITH_2026   "`

**Output:** `Member: Alex Smith (ID: 9921) registered for 2026.`

## Concepts Covered
* String Immutability and Reassignment
* Python String Methods (strip, split, replace, title)
* Function Integration and Data Pipelines
* f-string Formatting
