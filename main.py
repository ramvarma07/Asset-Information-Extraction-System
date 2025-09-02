import json
import time
import random

def web_search(query):
    print(f"[LOG] Performing web search for query: {query}")
    return [
        "Cummins MRN85HD is a Marine Generator from the Onan product line.",
        "It is widely used in marine applications for reliable power generation."
    ]

def call_llm(context, input_data):
    print("[LOG] Sending context to LLM for structured extraction...")
    return {
        "asset_classification": "Marine Generator",
        "manufacturer": "Cummins",
        "model_number": input_data["model_number"],
        "product_line": "Onan",
        "summary": f"The Cummins {input_data['model_number']} is a Marine Generator used for marine applications."
    }

def extract_asset_info(input_json):
    retries = 0
    max_retries = 5
    result = {}

    while retries < max_retries:
        try:
            query = f"{input_json['model_number']} {input_json['asset_classification_name']}"
            if input_json.get("manufacturer"):
                query += f" {input_json['manufacturer']}"

            context = web_search(query)
            result = call_llm(context, input_json)

            if all(k in result and result[k] for k in ["asset_classification", "model_number"]):
                return result
            else:
                raise ValueError("Incomplete fields from LLM")

        except Exception as e:
            retries += 1
            print(f"[ERROR] Attempt {retries} failed: {e}")
            time.sleep(random.uniform(1, 2))

    print("[LOG] Returning fallback response after retries exhausted")
    return {
        "asset_classification": "Generator Emissions/UREA/DPF Systems",
        "model_number": input_json["model_number"],
        "manufacturer": "",
        "product_line": "",
        "summary": ""
    }

if __name__ == "__main__":
    input_data = {
        "model_number": "MRN85HD",
        "asset_classification_name": "Generator (Marine)",
        "manufacturer": "",
        "asset_classification_guid2": ""
    }

    output = extract_asset_info(input_data)

    print("\nFinal Output JSON:")
    print(json.dumps(output, indent=2))
