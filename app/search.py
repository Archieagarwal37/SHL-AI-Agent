import json

CATALOG_PATH = "catalog/shl_catalog.json"

def load_catalog():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def search_assessments(query):
    catalog = load_catalog()

    words = [w.lower() for w in query.split() if len(w) > 2]

    scored = []

    for item in catalog:

        text = (
            item.get("name", "") + " " +
            item.get("description", "") + " " +
            " ".join(item.get("keys", []))
        ).lower()

        score = 0

        for word in words:
            if word in text:
                score += 1

        if score > 0:
            scored.append((score, item))

    scored.sort(key=lambda x: x[0], reverse=True)

    recommendations = []

    for _, item in scored[:10]:
        recommendations.append({
            "name": item["name"],
            "url": item["link"],
            "test_type": ", ".join(item.get("keys", []))
        })

    return recommendations