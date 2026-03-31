import os
import PyPDF2

def read_multiple_pdfs(folder_path):
    all_text = ""
    file_names = []

    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.endswith(".pdf"):
                file_path = os.path.join(root, file)

                # ✅ Skip empty files
                if os.path.getsize(file_path) == 0:
                    print(f"Skipped empty file: {file}")
                    continue

                try:
                    with open(file_path, "rb") as f:
                        reader = PyPDF2.PdfReader(f)

                        for page in reader.pages:
                            text = page.extract_text()
                            if text:
                                all_text += text + "\n"

                    file_names.append(file)

                except Exception as e:
                    print(f"Error reading {file}: {e}")
                    continue

    return all_text, file_names