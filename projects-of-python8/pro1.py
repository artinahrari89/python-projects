files = [    " Logo.PNG ",    "catalog.PDF",    "photo.jpg",    "report.docx",    "banner.JPEG",    "data.xlsx"]
images = []
documents = []
others = []
for f in files:
    f = f.strip()
    passwand = f.split('.')[-1].lower()
    if passwand in ['png' , 'jpg' , 'jpeg']:
        images.append(f)
    elif passwand in ['pdf']:
        documents.append(f)
    else:
        others.append(f)

print('images:' ,len(images))
print(images)
print('documents:', len(documents))
print(documents)
print('others:' , len(others))
print(others)