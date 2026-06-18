import os
import pathlib
from dotenv import load_dotenv
from Src.ranker import cross_encoder

load_dotenv()

def clean(content):
    content = content.lower()
    # content = re.split(r'\n\s*\n', content)
    # content = re.sub(r'\s+', ' ', content)
    # content = re.sub(r'[^a-z0-9\s\.\,\-\+\#]', '', content)
    # content = re.sub(r'\n{2,}', '\n', content)
    # content = re.sub(r'(?i)(technical skills|education|projects|experience)', r'\n\1', content)
    return content.strip()


def get_cvs():
    # if folder not exist return folder not found
    folder = pathlib.Path(os.getenv("CVS_FOLDER"))
    cvs = []
    for cv in folder.glob("*.pdf"):
        cvs.append(cv)

    return cvs


def get_results(job_description, all_chunks, indices, metadata):
    data = cross_encoder(job_description, all_chunks, indices, metadata)

    return [
        {"cv": cv, "text": text}
        for cv, text in data
    ]