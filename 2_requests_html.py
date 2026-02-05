from requests_html import HTMLSession
session = HTMLSession()
r = session.get('https://python.org/')
print(r.html.links)
about = r.html.find('.tier-2')
print(about)
print(about[0].text)