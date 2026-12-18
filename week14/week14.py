# from pathlib import Path
# import re
# import turtle
#
#
#
# def parse_student_scores(filepath: str) -> dict[str, list[float]]:
#     """Read student names and numeric scores from a text file."""
#     students: dict[str, list[float]] = {}
#     path = Path(filepath)
#
#     with path.open("r", encoding="utf-8") as file:
#         for line_number, line in enumerate(file, start=1):
#             parts = line.strip().split()
#             if not parts:
#                 continue
#
#             name = parts[0]
#             try:
#                 scores = [float(value) for value in parts[1:]]
#             except ValueError as exc:
#                 raise ValueError(f"Invalid score on line {line_number} in {filepath}") from exc
#
#             if scores:
#                 students[name] = scores
#
#     return students
#
#
# def print_student_statistics(filepath: str = "studentdata.txt") -> None:
#     """Print average, minimum, and maximum scores for each student."""
#     try:
#         students = parse_student_scores(filepath)
#     except FileNotFoundError:
#         print(f"Error: '{filepath}' was not found.")
#         return
#
#     for name, scores in students.items():
#         average = sum(scores) / len(scores)
#         minimum = min(scores)
#         maximum = max(scores)
#         print(f"{name}: avg={average:.2f}, min={minimum:.2f}, max={maximum:.2f}")
#
#
#
# def draw_mystery_picture(filepath: str = "mystery.txt") -> None:
#     """Read turtle commands and coordinates from a file and draw the picture."""
#     path = Path(filepath)
#     if not path.exists():
#         print(f"Error: '{filepath}' was not found.")
#         return
#
#     screen = turtle.Screen()
#     screen.title("Mystery Drawing")
#
#     pen = turtle.Turtle()
#     pen.speed(0)
#
#     with path.open("r", encoding="utf-8") as file:
#         for raw_line in file:
#             line = raw_line.strip().replace(",", " ")
#             if not line:
#                 continue
#
#             command = line.upper()
#             if command == "UP":
#                 pen.penup()
#             elif command == "DOWN":
#                 pen.pendown()
#             else:
#                 parts = line.split()
#                 if len(parts) == 2:
#                     try:
#                         x, y = float(parts[0]), float(parts[1])
#                         pen.goto(x, y)
#                     except ValueError:
#                         print(f"Skipping invalid coordinate line: {raw_line.strip()}")
#
#     screen.exitonclick()
#
#
#
# def save_and_sum_numbers(filepath: str = "numbers.txt", count: int = 5) -> None:
#     """Prompt the user for N numbers, save them to a file, and print their sum."""
#     numbers: list[float] = []
#
#     while len(numbers) < count:
#         raw = input(f"Enter number {len(numbers) + 1}/{count}: ").strip()
#         try:
#             numbers.append(float(raw))
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")
#
#     path = Path(filepath)
#     with path.open("w", encoding="utf-8") as file:
#         for num in numbers:
#             file.write(f"{num}\n")
#
#     with path.open("r", encoding="utf-8") as file:
#         loaded_numbers = [float(line.strip()) for line in file if line.strip()]
#
#     print(f"Sum of numbers: {sum(loaded_numbers)}")
#
#
#
# def count_word_in_file(filepath: str, target: str = "Python") -> int:
#     """Count how many times a target word appears in a text file."""
#     path = Path(filepath)
#     content = path.read_text(encoding="utf-8")
#     pattern = rf"\b{re.escape(target)}\b"
#     return len(re.findall(pattern, content))
#
#
#
# def sort_student_names(
#     source: str = "students.txt",
#     destination: str = "sorted_students.txt",
# ) -> None:
#     """Read names from a file, sort them alphabetically, and write to output."""
#     source_path = Path(source)
#     destination_path = Path(destination)
#
#     with source_path.open("r", encoding="utf-8") as file:
#         names = [line.strip() for line in file if line.strip()]
#
#     sorted_names = sorted(names, key=str.casefold)
#
#     with destination_path.open("w", encoding="utf-8") as file:
#         for name in sorted_names:
#             file.write(f"{name}\n")
#
#
#
# def remove_blank_lines(source: str, destination: str) -> None:
#     """Copy non-empty lines from source file to destination file."""
#     source_path = Path(source)
#     destination_path = Path(destination)
#
#     with source_path.open("r", encoding="utf-8") as infile:
#         non_empty_lines = [line for line in infile if line.strip()]
#
#     with destination_path.open("w", encoding="utf-8") as outfile:
#         outfile.writelines(non_empty_lines)
#
#
#
# def filter_even(filename: str) -> None:
#     """Read numbers from a file and print only the even integers."""
#     path = Path(filename)
#     evens: list[int] = []
#
#     with path.open("r", encoding="utf-8") as file:
#         for line in file:
#             for token in line.replace(",", " ").split():
#                 try:
#                     value = int(token)
#                     if value % 2 == 0:
#                         evens.append(value)
#                 except ValueError:
#                     continue
#
#     print("Even numbers:", evens)
#
# def main() -> None:
#     actions = {
#         "1": ("Student stats (avg, min, max)", lambda: print_student_statistics("studentdata.txt")),
#         "2": ("Draw mystery.txt with turtle", lambda: draw_mystery_picture("mystery.txt")),
#         "3": ("Save 5 numbers and sum", lambda: save_and_sum_numbers("numbers.txt", 5)),
#         "4": ("Count 'Python' in file", lambda: print(count_word_in_file("sample.txt", "Python"))),
#         "5": ("Sort students.txt", lambda: sort_student_names("students.txt", "sorted_students.txt")),
#         "6": ("Remove blank lines", lambda: remove_blank_lines("input.txt", "output.txt")),
#         "7": ("Filter even numbers", lambda: filter_even("numbers.txt")),
#     }
#
#     print("Select an exercise to run:")
#     for key, (label, _) in actions.items():
#         print(f"{key}. {label}")
#
#     choice = input("Enter choice (1-7): ").strip()
#     action = actions.get(choice)
#     if not action:
#         print("Invalid choice.")
#         return
#
#     try:
#         action[1]()
#     except FileNotFoundError as exc:
#         print(f"Missing file: {exc}")
#
#
# if __name__ == "__main__":
#     main()