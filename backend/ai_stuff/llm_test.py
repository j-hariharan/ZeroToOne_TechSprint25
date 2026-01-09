import re
import google.generativeai as genai


GEMINI_API_KEY = ""
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")



def extract_ratings(output_text):
    ratings = {}
    factors = [
        "Market Analysis and Opportunity",
        "Business Model and Strategy",
        "Financial Projections and Feasibility",
        "Management Team and Experience",
        "Risk Assessment and Mitigation"
    ]
    for factor in factors:
        pattern = rf"{factor}:\s*(\d+)"
        match = re.search(pattern, output_text, flags=re.IGNORECASE)
        if match:
            ratings[factor] = int(match.group(1))
        else:
            ratings[factor] = None
    return ratings


def extract_combined_rating(output_text):
    pattern = r"Combined\s*Rating:\s*(\d+)"
    match = re.search(pattern, output_text, flags=re.IGNORECASE)
    if match:
        return int(match.group(1))
    else:
        return None



def query(business_plan_text):
    prompt = f"""
You are an AI assistant tasked with evaluating business plans for SMEs based on the following 5 factors:

1. Market Analysis and Opportunity
2. Business Model and Strategy
3. Financial Projections and Feasibility
4. Management Team and Experience
5. Risk Assessment and Mitigation

Provide a rating for each factor on a scale of 1 to 100.
Do NOT give explanations.
Also provide a Combined Rating as the average.

STRICT FORMAT (do not deviate):

Market Analysis and Opportunity: <number>
Business Model and Strategy: <number>
Financial Projections and Feasibility: <number>
Management Team and Experience: <number>
Risk Assessment and Mitigation: <number>
Combined Rating: <number>

Business Plan:
{business_plan_text}
"""

    response = model.generate_content(prompt)
    return response.text



def scores(business_plan_text):
    output_text = query(business_plan_text)
    print(output_text)

    combined_rating = extract_combined_rating(output_text)
    factors = extract_ratings(output_text)

    return combined_rating, factors



if __name__ == "__main__":
    business_plan_text = (
        "The Green Haven Café is a small-medium enterprise (SME) aiming to establish "
        "a sustainable and community-focused café in the heart of downtown. Our mission "
        "is to provide a welcoming space where customers can enjoy high-quality, locally "
        "sourced food and beverages in an environmentally conscious setting. We will "
        "prioritize eco-friendly practices, from compostable packaging to energy-efficient "
        "appliances, while fostering a sense of community through partnerships with local "
        "farmers and artisans. The Green Haven Café will be located in a high-traffic area, "
        "targeting urban professionals, students, and residents seeking a place to relax, "
        "work, or socialize. Our menu will feature coffees, teas, baked goods, and limited "
        "breakfast and lunch options."
    )

    combined_rating, factor_ratings = scores(business_plan_text)

    if combined_rating is not None:
        print(f"\nCombined Rating: {combined_rating}")
    else:
        print("\nCombined rating not found.")

    print("\nIndividual Factor Ratings:")
    for k, v in factor_ratings.items():
        print(f"{k}: {v}")
