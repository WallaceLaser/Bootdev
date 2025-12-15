def main():
    get_book_text(books/frankenstein.txt)




def get_book_text(file_path):
    with open(file_path) as text:
        file_contents = f.read()
        print(file_contents)
main()
