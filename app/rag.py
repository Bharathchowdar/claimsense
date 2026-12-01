from pathlib import Path


POLICY_PATH = Path(
    "policy_docs"
)


class PolicyRAG:

    def __init__(self):

        self.documents = []

        self.load_documents()

    def load_documents(self):

        self.documents = []

        files = POLICY_PATH.glob(
            "*.md"
        )

        for file in files:

            text = file.read_text(
                encoding="utf-8"
            )

            self.documents.append(
                {
                    "source":
                    file.name,

                    "content":
                    text
                }
            )

    def search(
        self,
        query: str,
        top_k: int = 3
    ):

        query = query.lower()

        results = []

        for doc in self.documents:

            score = 0

            for word in query.split():

                if word in doc[
                    "content"
                ].lower():
                    score += 1

            results.append(
                {
                    "source":
                    doc["source"],

                    "score":
                    score,

                    "snippet":
                    doc["content"][
                        :500
                    ]
                }
            )

        results.sort(
            key=lambda x:
            x["score"],
            reverse=True
        )

        return results[:top_k]

    def get_context(
        self,
        query: str
    ):

        results = self.search(
            query
        )

        context = "\n\n".join(
            [
                result[
                    "snippet"
                ]
                for result in results
            ]
        )

        return context