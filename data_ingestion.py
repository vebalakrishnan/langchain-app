from langchain_community.document_loaders import TextLoader, PyPDFLoader

loader = TextLoader("sample.txt")
documents = loader.load()

print("Number of documents:", len(documents))
print("Content:")
print(documents[0].page_content)

loaderPDF = PyPDFLoader("Python_One_Page_Overview.pdf")
pages = loaderPDF.load()
print(pages[0].page_content)