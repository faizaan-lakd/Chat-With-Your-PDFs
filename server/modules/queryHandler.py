import os
from logger import logger

def query_chain(chain, user_input:str):
    try:
        logger.debug(f"Running chain for input: {user_input}")

        result = chain({"query": user_input})
        response = {
            "response": result["result"],
            "sources": [os.path.basename(doc.metadata.get("source", "")) for doc in result["source_documents"]]
        }

        logger.debug(f"Chain Response: {response}")
        
        return response
    except Exception as e:
        logger.exception("Error in query_chain")
        raise