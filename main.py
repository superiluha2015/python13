import pdfplumber
from gtts import gTTS


def get_text_pdf(file_path):
    with pdfplumber.PDF(open(file_path, mode='rb')) as pdf_file:
        pages_pdf_text = ''.join([page.extract_text() for page in pdf_file.pages]).replace('\n', '')
    return pages_pdf_text


def get_audio(pdf_file):
    language = "ru"
    audio_text = gTTS(text=pdf_file, lang=language, slow=False)
    audio_text.save("audio_text.mp3")


def main():
    file_path="text.pdf"
    pdf_file = get_text_pdf(file_path)
    print(pdf_file)
    get_audio(pdf_file)


if __name__ == "__main__":
    main()
