
from html.parser import HTMLParser

class PageChecker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.html = False
        self.head = False
        self.body = False
        self.title = False
        self.closed_html = False
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag == "html":
            self.html = True
        elif tag == "head":
            self.head = True
        elif tag == "body":
            self.body = True
        elif tag == "title":
            self.title = True

    def handle_endtag(self, tag):
        if tag == "html":
            self.closed_html = True

checker = PageChecker()

with open("index.html", encoding="utf-8") as file:
    checker.feed(file.read())
    checker.close()

if not all([
    checker.html,
    checker.head,
    checker.body,
    checker.title,
    checker.closed_html
]):
    raise SystemExit("HTML TEST FAILED")

print("HTML TEST PASSED")
