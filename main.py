from Src.parser import pdf_reader
from Src.utils import clean, get_cvs, get_results
from Src.semanticChunk import semantic_chunk
from Src.embedder import get_embeddings
from Src.ranker import CVDatabase
from Src.llm import genai_answer


def build_database():
    all_chunks = []
    metadata = []

    for cv in get_cvs():
        content = pdf_reader(cv)
        content = clean(content)
        chunks = semantic_chunk(content)

        for chunk in chunks:
            all_chunks.append(chunk)
            metadata.append(cv)

    embeddings = get_embeddings(all_chunks)

    db = CVDatabase(dim=embeddings.shape[1])
    db.add(embeddings, metadata)

    return db, all_chunks, metadata


def retrieve(job_description, db):
    query = get_embeddings([clean(job_description)])
    scores, indices = db.search(query)
    return scores, indices


def rerank(job_description, all_chunks, indices, metadata):
    return get_results(job_description, all_chunks, indices, metadata)


def answer(job_description, results):
    return genai_answer(job_description, results)


def main():
    job_description = input("Job Description: ")

    if job_description.lower().strip() == 'exit':
        exit(0)

    db, all_chunks, metadata = build_database()

    scores, indices = retrieve(job_description, db)

    results = rerank(
        job_description,
        all_chunks,
        indices,
        metadata
    )

    print("AI Answer:", end=" ")
    print(answer(job_description, results))


if __name__ == "__main__":
    print("Type 'exit' to end the chat.")
    while True:
        main()
