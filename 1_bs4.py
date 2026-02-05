from bs4 import BeautifulSoup

with open("file.html","r",encoding="utf-8") as f:
    html=f.read()
soup = BeautifulSoup(html, 'html.parser')
print(soup.prettify())
print(soup.title)
print(soup.title.text)
print("Title tag:",soup.title)
print("Title tag name:",soup.title.name)
print("Title tag string:",soup.title.string)
print("Parent tag of title:",soup.title.parent.name)
print("First paragraph tag:",soup.p)
print("Class attribute of first paragraph:",soup.p['class'])
print("First anchor tag:",soup.a)
print("All anchor tags:",soup.find_all('a'))
print("Tag with id=link3",soup.find(id='link3'))