# https://www.youtube.com/watch?v=VL6MAAgwSDM&list=PLMVV8yyL2GN_n41v1ESBvDHwMbYYhlAh1

from langchain.embeddings import OpenAIEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import Qdrant

from qdrant_client import QdrantClient
from qdrant_client import models
from qdrant_client.http.exceptions import UnexpectedResponse

# create a quadrant client (Cloud)

# client = QdrantClient(
#     os.environ["QDRANT_HOST"],
#     api_key=os.environ["QDRANT_API_KEY"])

client = QdrantClient("localhost", port=6333)

# create a collection
collection_name = 'test_collection'
vectors_config = models.VectorParams(
    size=1536,  # Dimension (size) used by OpenAI embeddings
    distance=models.Distance.COSINE
)

try:
    client.get_collection(collection_name=collection_name)
except UnexpectedResponse:
    client.create_collection(  # or recreate_collection()
        collection_name=collection_name,
        vectors_config=vectors_config,
    )

# create vector store
embeddings = OpenAIEmbeddings()
vector_store = Qdrant(
    client=client,
    collection_name=collection_name,
    embeddings=embeddings
)


# add documents to the vector store


def get_chunks(text):
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=200,
        chunk_overlap=20,
        length_function=len
    )
    return text_splitter.split_text(text)


with open('story.txt') as file:
    raw_text = file.read()

text_chunks = get_chunks(raw_text)

# add vectors to our store
# vector_store.add_texts(text_chunks)


from langchain.chains import RetrievalQA
from langchain.llms import OpenAI

# create qa object
qa = RetrievalQA.from_chain_type(
    llm=OpenAI(),
    chain_type="stuff",
    retriever=vector_store.as_retriever(),
)

query = "Wer ist Dream Theater?"

response = qa.run(query)
print(response)
