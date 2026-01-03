import sys
from readers import read_pdf, read_docx, read_terminal_input
from llm import generate_slides

def main():
    if len(sys.argv) < 2:
        print("""
Kullanım:
  python main.py pdf dosya.pdf
  python main.py docx dosya.docx
  python main.py text
""")
        return

    mode = sys.argv[1]

    if mode == "pdf":
        text = read_pdf(sys.argv[2])
    elif mode == "docx":
        text = read_docx(sys.argv[2])
    elif mode == "text":
        text = read_terminal_input()
    else:
        print("Geçersiz mod")
        return

    print("\n--- SUNUM TASLAĞI ---\n")
    slides = generate_slides(text)
    print(slides)

if __name__ == "__main__":
    main()